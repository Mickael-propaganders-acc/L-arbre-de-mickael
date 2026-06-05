#!/usr/bin/env python3
"""
Layer 3: Score each merged candidate against criteria v3.2 using HUD inference
(Claude Opus 4.5). Resumable, parallel, with prompt caching on the system prompt.

Required env (resolved by `op run --env-file=~/.openclaw/.env.op`):
  HUD_API_KEY        op://Global/ttqtnr7xiwnva42ezmpckwwgei/credential
  OPENAI_BASE_URL    https://inference.hud.ai  (used as base for both anthropic/openai routes)

Reads:
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/merged.jsonl
  ~/local/ehoy/hive/hud/hiring/criteria.md

Writes:
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/scored.jsonl   (append-only)
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/04-score-progress.log

Usage:
  op run --env-file=~/.openclaw/.env.op -- python3 04-score-v32.py [--limit N] [--concurrency K]
"""
from __future__ import annotations
import argparse, json, os, sys, time, threading, queue, urllib.request, urllib.error
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from pathlib import Path

BASE = Path(os.path.expanduser("~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees"))
MERGED = BASE / "merged.jsonl"
SCORED = BASE / "scored.jsonl"
PROGRESS = BASE / "04-score-progress.log"
CRITERIA = Path(os.path.expanduser("~/local/ehoy/hive/hud/hiring/criteria.md"))

MODEL = "claude-opus-4-5"
HUD_BASE = os.environ.get("OPENAI_BASE_URL", "https://inference.hud.ai")
HUD_KEY = os.environ.get("HUD_API_KEY") or os.environ.get("OPENAI_API_KEY")

if not HUD_KEY:
    sys.stderr.write("FATAL: HUD_API_KEY not set. Run with `op run --env-file=~/.openclaw/.env.op -- ...`\n")
    sys.exit(1)

# Anthropic-native messages endpoint via HUD's proxy
ANTHROPIC_URL = f"{HUD_BASE.rstrip('/')}/v1/messages"

# ─────────────────────────────────────────────────────────────────────────────
# Prompt construction

def load_system_prompt() -> str:
    raw = CRITERIA.read_text()
    # Keep operational sections only (the agent's read-order specifies §1-§5 + §10).
    # We'll send the whole doc — it's ~30k tokens but cached, so amortized cost is tiny.
    return f"""You are a screening agent for HUD hiring, operating under criteria v3.2.

Below is the FULL canonical rubric. Read it as the read-order in §0 instructs.
Your job: emit ONE valid JSON object per candidate matching the §2 output spec.
Do NOT wrap in markdown fences. Do NOT add commentary. JSON only.

────── BEGIN CRITERIA v3.2 ──────
{raw}
────── END CRITERIA v3.2 ──────

Output a single JSON object. No prose, no markdown."""

def candidate_to_user_block(row: dict) -> str:
    """Compact, agent-friendly serialization of a merged row."""
    cid = row["candidate_id"]
    name = row.get("name") or "?"
    luma = row.get("luma") or {}
    sixty = row.get("sixtyfour") or {}
    x = row.get("x") or {}

    parts = [f"## CANDIDATE: {name}  (id: {cid})"]

    # Luma facts
    luma_facts = {
        "luma_username": luma.get("luma_username"),
        "luma_bio_short": luma.get("luma_bio_short"),
        "luma_website": luma.get("luma_website"),
        "linkedin_url": luma.get("linkedin_url"),
        "twitter_handle": luma.get("twitter_handle"),
        "github": luma.get("github"),
        "instagram_handle": luma.get("instagram_handle"),
        "youtube_handle": luma.get("youtube_handle"),
        "timezone": luma.get("timezone"),
        "events_attended": luma.get("events_attended"),
        "events_count": luma.get("events_count"),
    }
    luma_facts = {k: v for k, v in luma_facts.items() if v}
    parts.append("### Luma signals")
    parts.append(json.dumps(luma_facts, ensure_ascii=False, indent=2))

    # Sixtyfour (LinkedIn-derived) structured + notes
    if sixty:
        parts.append("### Sixtyfour-enriched (LinkedIn)")
        struct = sixty.get("structured") or {}
        parts.append(json.dumps({
            "full_name": struct.get("full_name"),
            "headline": struct.get("headline"),
            "current_company": struct.get("current_company"),
            "current_title": struct.get("current_title"),
            "current_employment_status": struct.get("current_employment_status"),
            "employment_gap_months": struct.get("employment_gap_months"),
            "seniority": struct.get("seniority"),
            "years_experience": struct.get("years_experience"),
            "location": struct.get("location"),
            "us_eligibility": struct.get("us_eligibility"),
            "is_founder": struct.get("is_founder"),
            "is_yc_alum": struct.get("is_yc_alum"),
            "has_research_publications": struct.get("has_research_publications"),
            "education": struct.get("education"),
            "experience": struct.get("experience"),
            "shipped_products_or_artifacts": struct.get("shipped_products_or_artifacts"),
            "github_url": struct.get("github_url"),
            "personal_website": struct.get("personal_website"),
            "summary": struct.get("summary"),
        }, ensure_ascii=False, indent=2))
        notes = sixty.get("notes")
        if notes:
            parts.append("### Sixtyfour notes")
            parts.append(str(notes)[:1500])
    else:
        parts.append("### Sixtyfour-enriched (LinkedIn): NOT AVAILABLE")

    # X / Twitter
    if x:
        parts.append("### X (Twitter) profile")
        parts.append(json.dumps({
            "username": x.get("username"),
            "name": x.get("name"),
            "description": x.get("description"),
            "url": x.get("url") or x.get("expanded_url"),
            "location": x.get("location"),
            "created_at": x.get("created_at"),
            "verified": x.get("verified"),
            "verified_type": x.get("verified_type"),
            "public_metrics": x.get("public_metrics"),
        }, ensure_ascii=False, indent=2))
    else:
        parts.append("### X (Twitter) profile: NOT AVAILABLE")

    parts.append("\n### Task")
    parts.append(
        "Score this candidate under v3.2. Emit exactly one JSON object matching §2 output spec. "
        "JSON only. No markdown fences. No prose. "
        "If a field doesn't apply, use null or the appropriate sentinel from the spec. "
        f"candidate_id MUST equal: {cid}"
    )
    return "\n".join(parts)

# ─────────────────────────────────────────────────────────────────────────────
# HTTP

def call_anthropic(system: str, user_block: str, *, attempt: int = 0) -> dict:
    """POST to HUD's Anthropic-route. Uses prompt caching on the system prompt."""
    body = {
        "model": MODEL,
        "max_tokens": 3000,
        "system": [
            {"type": "text", "text": system, "cache_control": {"type": "ephemeral"}}
        ],
        "messages": [
            {"role": "user", "content": user_block}
        ],
    }
    data = json.dumps(body).encode()
    req = urllib.request.Request(
        ANTHROPIC_URL,
        data=data,
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {HUD_KEY}",
            "anthropic-version": "2023-06-01",
            "anthropic-beta": "prompt-caching-2024-07-31",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=180) as resp:
            return json.loads(resp.read())
    except urllib.error.HTTPError as e:
        body_bytes = e.read()
        if attempt < 3 and e.code in (429, 500, 502, 503, 504):
            time.sleep(2 ** attempt)
            return call_anthropic(system, user_block, attempt=attempt + 1)
        raise RuntimeError(f"HTTP {e.code}: {body_bytes[:500].decode('utf-8', 'ignore')}")
    except urllib.error.URLError as e:
        if attempt < 3:
            time.sleep(2 ** attempt)
            return call_anthropic(system, user_block, attempt=attempt + 1)
        raise

def extract_text(resp: dict) -> str:
    """Pull the model's text out of the messages-API response."""
    blocks = resp.get("content") or []
    parts = []
    for b in blocks:
        if b.get("type") == "text":
            parts.append(b.get("text", ""))
    return "".join(parts).strip()

def parse_verdict_json(text: str) -> dict:
    """Forgiving JSON parse — strip markdown fences if model added them."""
    t = text.strip()
    if t.startswith("```"):
        # strip first fence line
        lines = t.split("\n")
        if lines and lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].strip() == "```":
            lines = lines[:-1]
        t = "\n".join(lines).strip()
    # find first { … last }
    if "{" in t and "}" in t:
        t = t[t.find("{") : t.rfind("}") + 1]
    return json.loads(t)

# ─────────────────────────────────────────────────────────────────────────────
# Worker

def log(msg: str) -> None:
    ts = datetime.now(timezone.utc).isoformat(timespec="seconds")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with PROGRESS.open("a") as f:
        f.write(line + "\n")

LOCK = threading.Lock()

def append_scored(row: dict) -> None:
    with LOCK:
        with SCORED.open("a") as f:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

def score_one(row: dict, system: str) -> tuple[str, str | None, int, int, int, int]:
    """Returns (candidate_id, error_msg_or_none, in_tokens, out_tokens, cache_create, cache_read)."""
    cid = row["candidate_id"]
    user_block = candidate_to_user_block(row)
    try:
        resp = call_anthropic(system, user_block)
    except Exception as e:
        return (cid, f"call_failed: {e}", 0, 0, 0, 0)

    usage = resp.get("usage", {}) or {}
    in_tok = usage.get("input_tokens", 0)
    out_tok = usage.get("output_tokens", 0)
    cc = usage.get("cache_creation_input_tokens", 0) or 0
    cr = usage.get("cache_read_input_tokens", 0) or 0

    text = extract_text(resp)
    try:
        verdict = parse_verdict_json(text)
    except Exception as e:
        # save raw text so we can re-parse later
        append_scored({
            "candidate_id": cid,
            "ok": False,
            "error": f"parse_failed: {e}",
            "raw_text": text[:5000],
            "usage": usage,
        })
        return (cid, f"parse_failed: {e}", in_tok, out_tok, cc, cr)

    # Ensure candidate_id is correct (some models drift)
    verdict["candidate_id"] = cid
    append_scored({
        "candidate_id": cid,
        "ok": True,
        "verdict": verdict,
        "usage": usage,
    })
    return (cid, None, in_tok, out_tok, cc, cr)

# ─────────────────────────────────────────────────────────────────────────────
# Main

def load_already_done() -> set[str]:
    done: set[str] = set()
    if SCORED.exists():
        for line in SCORED.open():
            try:
                r = json.loads(line)
                if r.get("ok"):
                    done.add(r["candidate_id"])
            except Exception:
                continue
    return done

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="cap number of candidates scored this run (0=all)")
    ap.add_argument("--concurrency", type=int, default=6)
    ap.add_argument("--reset", action="store_true", help="delete scored.jsonl before run")
    args = ap.parse_args()

    if args.reset and SCORED.exists():
        SCORED.unlink()
        log("scored.jsonl deleted (--reset)")

    system = load_system_prompt()
    log(f"System prompt length: {len(system)} chars")

    rows = [json.loads(l) for l in MERGED.open()]
    done = load_already_done()
    todo = [r for r in rows if r["candidate_id"] not in done]
    if args.limit:
        todo = todo[: args.limit]
    log(f"Loaded {len(rows)} candidates; {len(done)} already done; {len(todo)} to score this run.")
    if not todo:
        log("Nothing to do.")
        return 0

    tot_in = tot_out = tot_cc = tot_cr = 0
    errors = 0
    start = time.time()

    with ThreadPoolExecutor(max_workers=args.concurrency) as ex:
        futs = {ex.submit(score_one, r, system): r["candidate_id"] for r in todo}
        for i, fut in enumerate(as_completed(futs), 1):
            cid, err, in_t, out_t, cc, cr = fut.result()
            tot_in += in_t; tot_out += out_t; tot_cc += cc; tot_cr += cr
            if err:
                errors += 1
                log(f"[{i}/{len(todo)}] ✗ {cid}: {err}")
            else:
                if i % 10 == 0 or i == 1:
                    elapsed = time.time() - start
                    rate = i / max(elapsed, 1e-9)
                    eta = (len(todo) - i) / max(rate, 1e-9)
                    log(
                        f"[{i}/{len(todo)}] ✓ {cid}  "
                        f"toks in/out={in_t}/{out_t} cache c/r={cc}/{cr}  "
                        f"rate={rate:.2f}/s  ETA={eta:.0f}s"
                    )

    elapsed = time.time() - start
    log(
        f"Done. scored={len(todo)-errors}, errors={errors}, elapsed={elapsed:.0f}s "
        f"totals: in={tot_in} out={tot_out} cache_create={tot_cc} cache_read={tot_cr}"
    )
    # Rough cost estimate (Claude Opus 4.5 list price; HUD pass-through varies):
    # input $5/M, output $25/M, cache write $6.25/M, cache read $0.50/M
    est_cost = (tot_in - tot_cc - tot_cr) * 5e-6 + tot_out * 25e-6 + tot_cc * 6.25e-6 + tot_cr * 0.5e-6
    log(f"Approx cost (Opus 4.5 list): ${est_cost:.2f}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
