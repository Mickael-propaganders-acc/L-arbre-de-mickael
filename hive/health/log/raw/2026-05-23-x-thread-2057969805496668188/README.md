# Raw X-thread snapshot — 2026-05-23 energy-from-arguing

*Source:* `bird` CLI scrape (cookie auth), 2026-05-23.
*Tweet:* https://x.com/menhguin/status/2057969805496668188 — Minh's reply to @ashtonteng.

## Canonical archive

The canonical machine-readable archive lives at:

- `ehoy-data/raw/x/saved-tweets/2057969805496668188.json` — root tweet (xurl-fetched, normalized schema)
- `ehoy-data/raw/x/saved-tweets/2057969805496668188-replies.json` — 955 replies in the broader Ashton conversation (xurl + `/2/tweets/search/recent?query=conversation_id:...`)
- `ehoy-data/raw/x/saved-tweets/2057969805496668188.raw.json` — full xurl API response, in case schema gaps matter later

## Why these files still exist

`thread.txt` and `replies.txt` here are the *bird*-scraped versions captured at the time of the original event (2026-05-23 ~03:30 SGT). Bird uses Minh's live X cookies, risking account flags; we have since switched to the official `xurl` flow (see `architecture/x-api.md`).

These files are kept because:
- They were the source-of-truth for the original energy-mapping task analysis
- Bird output format (text-narrative) differs from xurl's normalized JSON — useful for cross-checking schema gaps
- 130-comment threads can drift in available metadata over time (replies deleted, metrics revised), so a 2026-05-23 snapshot is its own datum

If you only need machine-readable thread data, use the canonical files above. If you need exact text-formatted output from the night-of, this directory.
