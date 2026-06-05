#!/usr/bin/env python3
"""
Layer 2a: Enrich candidates that have a LinkedIn URL via Sixtyfour /enrich-lead.

Endpoint:  POST https://api.sixtyfour.ai/enrich-lead
Auth:      x-api-key: $SIXTYFOUR_API_KEY  (from op://Work - Safe/...)
Async var: /enrich-lead-async + GET /job-status/{job_id} for high-volume use
Timeouts:  P95 ~5min, max ~10min per candidate. For 694 candidates async with
           bounded concurrency is the only sane path.

This script runs async with concurrency limit, writes one row per candidate
to a single JSONL as they complete (resumable — re-running skips already-done).

Reads:   ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/candidates.jsonl
Writes:  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/sixtyfour-enriched.jsonl

Output row schema (one per LinkedIn-having candidate):
{
  "candidate_id":  "luma-<api_id>",
  "linkedin_url":  "https://www.linkedin.com/in/...",
  "ok":            true | false,
  "structured":    {...},          # the requested struct fields
  "notes":         "...",          # sixtyfour research narrative
  "references":    {url: "label"},
  "confidence":    0-10,
  "raw_status":    "completed | failed | ...",
  "error":         "..."           # only if !ok
}
"""
import asyncio, json, os, sys, pathlib, time

try:
    import httpx
except ImportError:
    print("Run with: uv pip install httpx, then re-run.", file=sys.stderr)
    sys.exit(2)

BASE   = pathlib.Path.home() / "local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees"
IN_FILE  = BASE / "candidates.jsonl"
OUT_FILE = BASE / "sixtyfour-enriched.jsonl"
LOG_FILE = BASE / "02-sixtyfour-progress.log"

API_KEY = os.environ.get("SIXTYFOUR_API_KEY")
if not API_KEY:
    sys.exit("Missing SIXTYFOUR_API_KEY. Run via: op run --env-file=~/.openclaw/.env.op -- python3 ...")

API = "https://api.sixtyfour.ai"
CONCURRENCY  = int(os.environ.get("SIXTYFOUR_CONCURRENCY", "10"))
POLL_SEC     = float(os.environ.get("SIXTYFOUR_POLL_SEC", "10"))
MAX_WAIT_SEC = int(os.environ.get("SIXTYFOUR_MAX_WAIT_SEC", "900"))  # 15min/candidate

# What we want back from each candidate. Tailored to v3.2 criteria fields.
STRUCT = {
    "full_name":     "Full name",
    "headline":      "LinkedIn headline / current tagline",
    "summary":       "LinkedIn About / Summary text",
    "current_title": "Current job title",
    "current_company":"Current company name",
    "current_company_url": "Current company website domain",
    "seniority":     "Seniority level: founder, C-suite, VP, Director, Senior IC, Mid IC, Junior, Student, Unknown",
    "years_experience": {"description": "Total years of professional experience (full-time only)", "type": "int"},
    "experience":    {"description": "List of past + current roles in reverse-chronological order. Each: '<title> @ <company> (<start>-<end>)'.", "type": "list[str]"},
    "education":     {"description": "List of degree+institution+year.", "type": "list[str]"},
    "location":      "Current city/country",
    "github_url":    "GitHub profile URL if any (full URL)",
    "twitter_url":   "Twitter/X URL if any (full URL)",
    "personal_website":"Personal website or blog URL if any",
    "is_yc_alum":    {"description": "True if currently or previously employed at a YC-backed company (any batch). Mention YC company in `notes`.", "type": "bool"},
    "is_founder":    {"description": "True if currently or previously a founder of any company.", "type": "bool"},
    "has_research_publications":{"description":"True if they have research papers / preprints / publications listed.", "type":"bool"},
    "current_employment_status": "One of: employed-full-time, employed-part-time, founder, freelancer, student, unemployed, sabbatical, unclear",
    "employment_gap_months": {"description": "Continuous months between last full-time role end date and now. 0 if currently employed full-time.", "type": "int"},
    "us_eligibility": "One of: us-citizen, us-permanent-resident, us-visa-holder, eligible-via-relocation, non-us-no-relocation-stated, unclear",
    "shipped_products_or_artifacts": {"description": "Concrete products/papers/OSS they've shipped that you can name. Each: '<name> — <one-line description>'.", "type": "list[str]"},
}
RESEARCH_PLAN = (
    "Check the LinkedIn profile fully (work history, education, About section), "
    "GitHub if linked, personal website if linked, Twitter/X if linked, "
    "and any visible portfolio/blog. Focus on signals relevant to hiring for an "
    "AI agent infrastructure startup: founder/YC experience, shipped products, "
    "research output, employment gaps, US eligibility."
)


def log(msg):
    line = f"[{time.strftime('%Y-%m-%dT%H:%M:%S')}] {msg}\n"
    sys.stdout.write(line); sys.stdout.flush()
    with open(LOG_FILE, "a") as f: f.write(line)


def load_done():
    done = set()
    if OUT_FILE.exists():
        with OUT_FILE.open() as f:
            for line in f:
                try:
                    r = json.loads(line)
                    done.add(r["candidate_id"])
                except Exception:
                    pass
    return done


async def submit_async(client, candidate):
    body = {
        "lead_info": {
            "name": candidate.get("name") or "",
            "linkedin": candidate["linkedin_url"],
        },
        "struct": STRUCT,
        "research_plan": RESEARCH_PLAN,
    }
    r = await client.post(f"{API}/enrich-lead-async", json=body, headers={"x-api-key": API_KEY}, timeout=60)
    if r.status_code != 200:
        return None, f"submit_failed_{r.status_code}: {r.text[:300]}"
    j = r.json()
    return j.get("task_id") or j.get("job_id") or j.get("id"), None


async def poll_until_done(client, task_id):
    """Returns (result_dict, error_str). Result may be None on terminal failure."""
    started = time.time()
    while True:
        if time.time() - started > MAX_WAIT_SEC:
            return None, f"timeout_after_{MAX_WAIT_SEC}s"
        r = await client.get(f"{API}/job-status/{task_id}", headers={"x-api-key": API_KEY}, timeout=30)
        if r.status_code != 200:
            await asyncio.sleep(POLL_SEC)
            continue
        j = r.json()
        status = (j.get("status") or "").lower()
        if status in ("completed", "succeeded", "done", "success"):
            return j, None
        if status in ("failed", "error", "errored", "canceled", "cancelled"):
            return j, f"status={status}: {j.get('error') or j.get('message') or ''}"[:400]
        await asyncio.sleep(POLL_SEC)


async def process_one(sem, client, candidate, fp):
    async with sem:
        cid = candidate["candidate_id"]
        task_id, err = await submit_async(client, candidate)
        if err:
            row = {"candidate_id": cid, "linkedin_url": candidate["linkedin_url"], "ok": False, "error": err}
            fp.write(json.dumps(row, ensure_ascii=False) + "\n"); fp.flush()
            log(f"❌ {cid}: {err}")
            return
        j, err = await poll_until_done(client, task_id)
        if err and not j:
            row = {"candidate_id": cid, "linkedin_url": candidate["linkedin_url"], "ok": False, "error": err}
            fp.write(json.dumps(row, ensure_ascii=False) + "\n"); fp.flush()
            log(f"❌ {cid}: {err}")
            return
        # The sixtyfour async result envelope tends to put the lead-enrich response under "result"
        result = j.get("result") or j.get("data") or j  # be permissive
        row = {
            "candidate_id":  cid,
            "linkedin_url":  candidate["linkedin_url"],
            "ok":            err is None,
            "structured":    result.get("structured_data") or result.get("structured") or {},
            "notes":         result.get("notes") or result.get("research_notes") or "",
            "references":    result.get("references") or {},
            "confidence":    result.get("confidence_score") or result.get("confidence") or None,
            "raw_status":    j.get("status"),
        }
        if err: row["error"] = err
        fp.write(json.dumps(row, ensure_ascii=False) + "\n"); fp.flush()
        log(f"✓ {cid} (conf={row['confidence']})")


async def main():
    BASE.mkdir(parents=True, exist_ok=True)
    if not LOG_FILE.exists(): LOG_FILE.write_text("")

    candidates = []
    with IN_FILE.open() as f:
        for line in f:
            c = json.loads(line)
            if c.get("linkedin_url"): candidates.append(c)

    done = load_done()
    todo = [c for c in candidates if c["candidate_id"] not in done]
    log(f"Loaded {len(candidates)} LinkedIn-having candidates. Already done: {len(done)}. To process: {len(todo)}.")
    log(f"Concurrency={CONCURRENCY}, poll={POLL_SEC}s, max_wait={MAX_WAIT_SEC}s per candidate.")

    sem = asyncio.Semaphore(CONCURRENCY)
    timeout = httpx.Timeout(60.0, read=120.0)
    async with httpx.AsyncClient(timeout=timeout) as client:
        with OUT_FILE.open("a") as fp:
            tasks = [process_one(sem, client, c, fp) for c in todo]
            done_n = 0
            for t in asyncio.as_completed(tasks):
                await t
                done_n += 1
                if done_n % 25 == 0:
                    log(f"...{done_n}/{len(todo)} completed")
    log(f"All done. Wrote {OUT_FILE}.")


if __name__ == "__main__":
    asyncio.run(main())
