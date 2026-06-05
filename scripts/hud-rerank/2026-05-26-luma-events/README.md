# 2026-05-26 Luma events rerank

**Run date:** 2026-05-26 SGT
**Criteria version:** v3.2
**Source:** Two Luma events Minh registered for —
- `cowork-fridays-sqco-2026-05-22` — Co-work Fridays @ SQCo (The Stage), 75 guests, evt-5FpBQI34CXnx2ce
- `tgb-founder-spotlight-sg-2026-05-26` — TGB AI Founder Spotlight | Singapore, 197 guests, evt-DWeeb9GX9x3Yxzi

Raw at `~/local/ehoy-data/raw/luma/{slug}/guest-list.json` (committed in ehoy-data `d8a10f71`).

**Dedupe:** Minh's own profile (`usr-WTwIuP34B9pJEmh`) excluded → 261 unique candidates.

**Pipeline scripts:** `ehoy/scripts/hud-rerank/2026-05-26-luma-events/`

## Phase order

1. `01-build-candidates-from-luma.py` — stitch event JSONs → `candidates.jsonl` (261 unique).
2. `02-enrich-sixtyfour.py` — async LinkedIn enrichment via Sixtyfour `/enrich-lead-async`.
3. `03-enrich-x-api.ts` — X v2 `/users/by` via local `xurl` (canonical X-API workhorse; refresh chain owned by xurl in `~/.xurl`, not the 1Password mirror).
4. `00-merge.py` — merge candidates + sixtyfour + x → `merged.jsonl`.
5. `04-score-v32.py` — Claude Opus 4.5 verdicts via HUD inference.
6. `05-rerank-and-report.py` — `ranked.csv` + `surface-report.md`.
7. Upload `ranked.csv` to Drive folder `1DfIQzK7YM78tuJv2jyz02p91I081aQyg` as a real Google Sheet.

## Files

| File | What |
|---|---|
| `candidates.jsonl` | 261 unique candidates from Luma scrapes |
| `sixtyfour-enriched.jsonl` | LinkedIn enrichment (1 row per LI-having candidate) |
| `x-enriched.jsonl` | X/Twitter v2 profile data (1 row per twitter-having candidate) |
| `merged.jsonl` | All sources joined |
| `scored.jsonl` | v3.2 verdicts (Opus 4.5 via HUD) |
| `ranked.csv` | Sorted by effective_yc_pass desc |
| `surface-report.md` | Grouped surface_to_* report |
| `02-sixtyfour-progress.log`, `03-x-progress.log`, `04-score-progress.log` | Run logs |

## Provenance vs sister run

Modeled exactly on `../2026-05-22-luma-attendees/`. Diffs:
- X enrichment uses `xurl` directly (CLI on Carnie owns the live OAuth2 refresh chain) instead of re-running the OAuth2 refresh from 1Password — the 1Password copy of the refresh_token is stale and rotates silently on xurl use. See `architecture/x-api.md`.
- Dropped Minh's own `usr-WTwIuP34B9pJEmh` at candidate-build time (he was a guest in both events).
