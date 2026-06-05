#!/usr/bin/env python3
"""
Layer 1: Stitch the three Luma per-event JSONs into one candidates.jsonl
deduplicated by api_id, with events_attended[] + events_count baked in.

Input:  ~/local/ehoy-data/raw/luma/{slug}/guest-list.json
Output: ~/local/ehoy-data/processed/hud/hiring/2026-05-26-luma-events/candidates.jsonl

Schema per row (one per unique guest):
{
  "candidate_id": "luma-<api_id>",
  "source": "luma",
  "name": "...",
  "first_name": "...", "last_name": "...",
  "luma_bio_short": "...",            # may be null
  "luma_website": "...",              # may be null
  "luma_username": "...",             # luma profile slug
  "linkedin_handle": "/in/...",       # raw from luma, may be null
  "linkedin_url": "https://linkedin.com/in/...",  # constructed, null if no handle
  "twitter_handle": "...",            # may be null
  "instagram_handle": "...",
  "tiktok_handle": "...",
  "youtube_handle": "...",
  "timezone": "...",
  "last_online_at": "...",
  "avatar_url": "...",
  "events_attended": ["kill-your-saas", "build-or-die", ...],
  "events_count": 1|2|3,
  "luma_api_id": "usr-..."
}
"""
import json, sys, pathlib

ROOT = pathlib.Path.home() / "local/ehoy-data"
EVENT_FILES = {
    "cowork-fridays-sqco-2026-05-22":    ROOT/"raw/luma/cowork-fridays-sqco-2026-05-22/guest-list.json",
    "tgb-founder-spotlight-sg-2026-05-26":ROOT/"raw/luma/tgb-founder-spotlight-sg-2026-05-26/guest-list.json",
}
EXCLUDE_API_IDS = {"usr-WTwIuP34B9pJEmh"}  # Minh himself
OUT_DIR  = ROOT/"processed/hud/hiring/2026-05-26-luma-events"
OUT_FILE = OUT_DIR/"candidates.jsonl"


def linkedin_url(handle):
    if not handle: return None
    h = handle.lstrip("/")
    if not h.startswith("in/"): h = "in/" + h
    return f"https://www.linkedin.com/{h}"


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    candidates = {}  # api_id -> candidate dict
    for slug, path in EVENT_FILES.items():
        payload = json.loads(path.read_text())
        for entry in payload["entries"]:
            u = entry["user"]
            aid = u["api_id"]
            if aid in EXCLUDE_API_IDS:
                continue
            if aid not in candidates:
                candidates[aid] = {
                    "candidate_id": f"luma-{aid}",
                    "source": "luma",
                    "name":           u.get("name"),
                    "first_name":     u.get("first_name"),
                    "last_name":      u.get("last_name"),
                    "luma_bio_short": u.get("bio_short") or None,
                    "luma_website":   u.get("website") or None,
                    "luma_username":  u.get("username") or None,
                    "linkedin_handle":u.get("linkedin_handle") or None,
                    "linkedin_url":   linkedin_url(u.get("linkedin_handle")),
                    "twitter_handle": u.get("twitter_handle") or None,
                    "instagram_handle":u.get("instagram_handle") or None,
                    "tiktok_handle":  u.get("tiktok_handle") or None,
                    "youtube_handle": u.get("youtube_handle") or None,
                    "timezone":       u.get("timezone"),
                    "last_online_at": u.get("last_online_at"),
                    "avatar_url":     u.get("avatar_url"),
                    "events_attended":[],
                    "events_count":   0,
                    "luma_api_id":    aid,
                }
            candidates[aid]["events_attended"].append(slug)
    for c in candidates.values():
        c["events_attended"] = sorted(c["events_attended"])
        c["events_count"]    = len(c["events_attended"])

    # Sort by events_count desc, then name. Multi-event = warm signal at top.
    rows = sorted(candidates.values(),
                  key=lambda c: (-c["events_count"], (c["name"] or "").lower()))
    with OUT_FILE.open("w") as f:
        for r in rows:
            f.write(json.dumps(r, ensure_ascii=False) + "\n")

    # Summary
    with_li = sum(1 for r in rows if r["linkedin_url"])
    with_tw = sum(1 for r in rows if r["twitter_handle"])
    with_both = sum(1 for r in rows if r["linkedin_url"] and r["twitter_handle"])
    with_either = sum(1 for r in rows if r["linkedin_url"] or r["twitter_handle"])
    with_neither = len(rows) - with_either
    by_count = {}
    for r in rows: by_count[r["events_count"]] = by_count.get(r["events_count"], 0) + 1

    print(f"Wrote {OUT_FILE}")
    print(f"  total: {len(rows)} unique candidates")
    print(f"  events_count breakdown: {dict(sorted(by_count.items()))}")
    print(f"  has LinkedIn:  {with_li} ({100*with_li/len(rows):.1f}%)")
    print(f"  has Twitter:   {with_tw} ({100*with_tw/len(rows):.1f}%)")
    print(f"  has BOTH:      {with_both} ({100*with_both/len(rows):.1f}%)")
    print(f"  has EITHER:    {with_either} ({100*with_either/len(rows):.1f}%)")
    print(f"  has NEITHER:   {with_neither} ({100*with_neither/len(rows):.1f}%)")


if __name__ == "__main__":
    main()
