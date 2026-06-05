#!/usr/bin/env python3
"""
Layer 0: Merge candidates.jsonl + sixtyfour-enriched.jsonl + x-enriched.jsonl
by candidate_id into a single merged.jsonl ready for layer 3 scoring.

Output schema per row:
{
  "candidate_id": "...",
  "name": "...",
  "luma": { ... all layer-1 luma fields ... },
  "sixtyfour": { structured: {...}, notes, confidence, references } | null,
  "x": { id, username, name, description, public_metrics, ... } | null,
  "has_sixtyfour": bool,
  "has_x": bool,
  "events": [...]  # carry through which events the candidate came from
}
"""
from __future__ import annotations
import json, os, sys
from pathlib import Path

BASE = Path(os.path.expanduser("~/local/ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees"))
CAND = BASE / "candidates.jsonl"
SIXTY = BASE / "sixtyfour-enriched.jsonl"
X = BASE / "x-enriched.jsonl"
OUT = BASE / "merged.jsonl"

def load_jsonl(p: Path) -> list[dict]:
    if not p.exists():
        return []
    return [json.loads(l) for l in p.open() if l.strip()]

def main() -> int:
    cands = load_jsonl(CAND)
    sixties = {r["candidate_id"]: r for r in load_jsonl(SIXTY)}
    xs = {r["candidate_id"]: r for r in load_jsonl(X)}

    merged: list[dict] = []
    for c in cands:
        cid = c["candidate_id"]
        sixty = sixties.get(cid)
        x_row = xs.get(cid)

        sixty_payload = None
        if sixty and sixty.get("ok"):
            sixty_payload = {
                "structured": sixty.get("structured"),
                "notes": sixty.get("notes"),
                "confidence": sixty.get("confidence"),
                "references": sixty.get("references"),
            }

        x_payload = None
        if x_row and x_row.get("x"):
            x_payload = x_row["x"]

        # luma fields are everything left over from candidates.jsonl
        luma = {k: v for k, v in c.items() if k != "candidate_id"}

        merged.append({
            "candidate_id": cid,
            "name": c.get("name"),
            "luma": luma,
            "sixtyfour": sixty_payload,
            "x": x_payload,
            "has_sixtyfour": sixty_payload is not None,
            "has_x": x_payload is not None,
        })

    with OUT.open("w") as f:
        for row in merged:
            f.write(json.dumps(row, ensure_ascii=False) + "\n")

    # summary
    total = len(merged)
    have_sixty = sum(1 for r in merged if r["has_sixtyfour"])
    have_x = sum(1 for r in merged if r["has_x"])
    have_both = sum(1 for r in merged if r["has_sixtyfour"] and r["has_x"])
    have_neither = sum(1 for r in merged if not r["has_sixtyfour"] and not r["has_x"])
    print(f"Wrote {OUT}")
    print(f"  total candidates: {total}")
    print(f"  with sixtyfour:   {have_sixty}")
    print(f"  with X:           {have_x}")
    print(f"  with both:        {have_both}")
    print(f"  with neither:     {have_neither}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
