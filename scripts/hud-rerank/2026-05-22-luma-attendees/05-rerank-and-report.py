#!/usr/bin/env python3
"""
Layer 4: Rank scored candidates and produce human-readable reports.

Reads:
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/merged.jsonl
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/scored.jsonl

Writes:
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/ranked.csv
  ~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/surface-report.md
"""
from __future__ import annotations
import csv, json, os
from collections import Counter, defaultdict
from pathlib import Path

BASE = Path(os.path.expanduser("~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees"))
MERGED = BASE / "merged.jsonl"
SCORED = BASE / "scored.jsonl"
RANKED = BASE / "ranked.csv"
REPORT = BASE / "surface-report.md"

# v3.2 effective_yc_pass formula
def effective_yc_pass(v: dict) -> float:
    yc = float(v.get("yc_pass_score") or 0)
    mot = float(v.get("motivation_signal") or 0)
    hud_k = (v.get("hud_knowledge_signal") or "").lower()
    bonus_hud = 0.5 if hud_k == "nailed" else 0.0
    return min(5.0, yc + 0.5 * mot + bonus_hud)

# Verdict tier ordering for sorting (high to low desirability)
VERDICT_ORDER = {"t1": 0, "sg": 1, "yes": 2, "kk": 3, "borderline": 4, "mid": 5, "nah": 6, "pass": 7, "L": 8, None: 9, "": 9}

def sort_key(row):
    v = row["verdict"]
    return (
        VERDICT_ORDER.get(v.get("verdict"), 9),
        -effective_yc_pass(v),
        -float(v.get("exceptional_ability_score") or 0),
        -float(v.get("confidence") or 0),
    )

def main() -> int:
    merged = {r["candidate_id"]: r for r in (json.loads(l) for l in MERGED.open())}
    # Dedupe scored rows by candidate_id: prefer the row with the highest confidence,
    # tiebreaker = highest yc_pass_score (handles earlier double-run duplicates).
    best: dict[str, dict] = {}
    for line in SCORED.open():
        r = json.loads(line)
        if not r.get("ok"):
            continue
        cid = r["candidate_id"]
        v = r["verdict"]
        key = (float(v.get("confidence") or 0), float(v.get("yc_pass_score") or 0))
        prev = best.get(cid)
        if prev is None or key > (float(prev["verdict"].get("confidence") or 0), float(prev["verdict"].get("yc_pass_score") or 0)):
            best[cid] = r
    scored = list(best.values())

    rows = []
    for s in scored:
        cid = s["candidate_id"]
        m = merged.get(cid, {})
        rows.append({"merged": m, "verdict": s["verdict"]})

    rows.sort(key=sort_key)

    # ── CSV ──────────────────────────────────────────────────────────────
    fields = [
        "rank", "candidate_id", "name", "verdict", "confidence",
        "yc_pass", "exceptional_ability", "motivation", "hud_knowledge",
        "effective_yc_pass", "surface", "network_signal",
        "case_to_make", "rationale", "notes",
        "linkedin_url", "twitter_handle", "luma_website", "personal_website",
        "current_company", "current_title", "location", "events_attended",
        "has_sixtyfour", "has_x",
    ]
    with RANKED.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for i, row in enumerate(rows, 1):
            m = row["merged"]
            v = row["verdict"]
            luma = (m.get("luma") or {})
            struct = ((m.get("sixtyfour") or {}).get("structured") or {})
            w.writerow({
                "rank": i,
                "candidate_id": m.get("candidate_id"),
                "name": m.get("name") or struct.get("full_name") or "",
                "verdict": v.get("verdict"),
                "confidence": v.get("confidence"),
                "yc_pass": v.get("yc_pass_score"),
                "exceptional_ability": v.get("exceptional_ability_score"),
                "motivation": v.get("motivation_signal"),
                "hud_knowledge": v.get("hud_knowledge_signal"),
                "effective_yc_pass": round(effective_yc_pass(v), 2),
                "surface": v.get("surface_recommendation"),
                "network_signal": v.get("network_signal"),
                "case_to_make": (v.get("case_to_make") or "")[:500],
                "rationale": (v.get("rationale") or "")[:800],
                "notes": (v.get("notes") or "")[:500],
                "linkedin_url": luma.get("linkedin_url") or struct.get("linkedin") or "",
                "twitter_handle": luma.get("twitter_handle") or "",
                "luma_website": luma.get("luma_website") or "",
                "personal_website": struct.get("personal_website") or "",
                "current_company": struct.get("current_company") or "",
                "current_title": struct.get("current_title") or "",
                "location": struct.get("location") or luma.get("timezone") or "",
                "events_attended": ", ".join(luma.get("events_attended") or []),
                "has_sixtyfour": m.get("has_sixtyfour"),
                "has_x": m.get("has_x"),
            })

    # ── Markdown surface report ─────────────────────────────────────────
    verdict_counts = Counter((r["verdict"].get("verdict") or "?") for r in rows)
    surface_counts = Counter((r["verdict"].get("surface_recommendation") or "?") for r in rows)

    buckets: dict[str, list] = defaultdict(list)
    for r in rows:
        buckets[r["verdict"].get("surface_recommendation") or "?"].append(r)

    lines = []
    lines.append("# Luma-attendees rerank — v3.2 (2026-05-22)\n")
    lines.append(f"**Source:** `merged.jsonl` ({len(merged)} candidates) × criteria v3.2  ")
    lines.append(f"**Scored:** {len(rows)} / {len(merged)}  ")
    lines.append(f"**Model:** Claude Opus 4.5 (HUD inference)\n")
    lines.append("## Verdict distribution\n")
    for k in ["t1","sg","yes","kk","borderline","mid","nah","pass","L","?"]:
        if k in verdict_counts:
            lines.append(f"- **{k}**: {verdict_counts[k]}")
    lines.append("\n## Surface routing\n")
    for k, c in surface_counts.most_common():
        lines.append(f"- **{k}**: {c}")
    lines.append("")

    def render_bucket(label: str, items: list, max_show: int | None = None):
        if not items:
            return
        lines.append(f"\n## {label} ({len(items)})\n")
        shown = items if max_show is None else items[:max_show]
        for r in shown:
            m = r["merged"]; v = r["verdict"]
            luma = (m.get("luma") or {})
            struct = ((m.get("sixtyfour") or {}).get("structured") or {})
            name = m.get("name") or struct.get("full_name") or m.get("candidate_id")
            li = luma.get("linkedin_url") or struct.get("linkedin") or ""
            tw = luma.get("twitter_handle")
            events = ", ".join(luma.get("events_attended") or [])
            lines.append(f"### {name}  ·  {v.get('verdict')} (conf {v.get('confidence')})")
            meta = []
            if struct.get("current_title") or struct.get("current_company"):
                meta.append(f"{struct.get('current_title') or '?'} @ {struct.get('current_company') or '?'}")
            if struct.get("location"):
                meta.append(struct["location"])
            if events:
                meta.append(f"events: {events}")
            if meta:
                lines.append(" · ".join(meta))
            lines.append(f"- effective_yc_pass: **{effective_yc_pass(v):.1f}**  |  exc_ability: {v.get('exceptional_ability_score')}  |  motivation: {v.get('motivation_signal')}  |  hud_knowledge: {v.get('hud_knowledge_signal')}  |  network: {v.get('network_signal')}")
            if li:
                lines.append(f"- LI: {li}")
            if tw:
                lines.append(f"- X: https://x.com/{tw}")
            rat = (v.get("rationale") or "").replace("\n", " ")
            lines.append(f"- *Rationale:* {rat}")
            ctm = v.get("case_to_make")
            if ctm:
                lines.append(f"- *Case to make:* {ctm}")
            notes = v.get("notes")
            if notes:
                lines.append(f"- *Notes:* {notes}")
            ap = v.get("anti_pattern_notes")
            if ap:
                lines.append(f"- *Anti-patterns:* {ap}")
            lines.append("")
        if max_show is not None and len(items) > max_show:
            lines.append(f"_…{len(items) - max_show} more in `ranked.csv`._\n")

    render_bucket("🟢 Surface to Jay", buckets.get("surface_to_jay", []))
    render_bucket("🟡 Surface to Jiarui", buckets.get("surface_to_jiarui", []))
    render_bucket("🟠 Surface to Minh", buckets.get("surface_to_minh", []))
    render_bucket("ℹ️ Reach out for more info", buckets.get("reach_out_for_more_info", []))
    render_bucket("⚫ Archive (top 20 only)", buckets.get("archive", []), max_show=20)

    REPORT.write_text("\n".join(lines))

    print(f"Wrote {RANKED} ({len(rows)} rows)")
    print(f"Wrote {REPORT}")
    print()
    print("Verdict counts:", dict(verdict_counts))
    print("Surface counts:", dict(surface_counts))
    return 0

if __name__ == "__main__":
    import sys
    sys.exit(main())
