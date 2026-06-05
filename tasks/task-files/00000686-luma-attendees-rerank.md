# 00000686 — Luma attendees rerank against v3.2 criteria

**Created:** 2026-05-22 SGT
**Status:** scoping → implementation
**Origin:** Slack #work-internal thread starting 2026-05-22 ~00:04 SGT — Minh: "pull the attendee list for build or die, kill your saas and future internet demos … extract it programmatically then save into ehoy-data under luma."
**Sister task:** [`00000687-standardise-work-file-locations`](./00000687-standardise-work-file-locations.md) — meta task on canonical paths.

---

## Goal

Take the 760 unique attendees we scraped from three SF/SG AI-event Luma pages, enrich them with Sixtyfour + X API v2, score against the HUD hiring rubric v3.2, and emit a ranked surface report Minh can filter before forwarding to HUD Slack.

## Input sources

| Source | Path | What's in it |
|---|---|---|
| **Luma raw scrape** | `~/local/ehoy-data/raw/luma/` | Per-event guest-list.json + guest-list.csv (with `event_slug`/`event_url` columns); plus combined `all-events.csv` and `all-events.json` deduped to 760 unique guests. 91% have LinkedIn, 42% have Twitter handles. |
| **HUD hiring rubric** | `ehoy/hive/hud/hiring/criteria.md` (v3.2 as of 2026-05-22) | Snapshot of the canonical `peter-bot/prompts/criteria.md`. v3.2 added motivation/curiosity, HUD-knowledge, stale-US-no-output (all soft), and a free-text `notes` field. **ehoy snapshot is ahead of canonical at the moment — sync needed before next Peter run.** |
| **Sixtyfour API** | 1Password: `Work - Safe / SixtyFour API` | `/enrich-linkedin` for LinkedIn-having candidates. Company credits. |
| **X API v2** | 1Password: `Personal - Safe / X Developer API Key` (`deau452bv43l5ctswa7g52ff3u`) | `/2/users/by?usernames=` batched up to 100 handles per call, ~$0.01/call, 24h UTC dedupe. Already wired up via `scripts/internal/twitter/`. |
| **HUD inference (Opus)** | 1Password: `Global / HUD API Key` | v3.2 scoring pass, ~$15-30 total per memory. |

## Output dirs

| Path | Contents |
|---|---|
| `ehoy/scripts/hud-rerank/2026-05-22-luma-attendees/` | The 5 pipeline scripts (01-build → 05-report) + README. |
| `ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/` | Per-candidate JSON verdicts, `ranked.csv`, `surface-report.md`, `progress.log`. |

Matching slug across `scripts/` and `processed/` → trivial crossref.

## Pipeline plan (confirmed in thread)

| Layer | Source | Cost | Cand count |
|---|---|---|---|
| 1 — Luma dedupe | `all-events.csv` → candidates.jsonl with `events_attended[]`, `events_count` | $0 | 760 |
| 2a — Sixtyfour `/enrich-linkedin` | LinkedIn-having candidates | ~$70-200 company credits | ~694 |
| 2b — X API v2 `/2/users/by` batched | Twitter-handle-having candidates | ~$0.04 | ~319 |
| 3 — v3.2 scoring | HUD inference Opus call per candidate, criteria.md in context | ~$15-30 (free via HUD gateway) | 760 |
| 4 — Rerank + report | sort by `effective_yc_pass = yc_pass + 0.5·motivation + (0.5 if hud_knowledge=='nailed' else 0)` | $0 | 760 |

**No prefilter** beyond "has Luma row." The 64 with neither LinkedIn nor Twitter still get a light-touch v3.2 pass on name+bio+event-multiplicity. Minh's stance: company credits, just run them all.

## Gates / decisions still open

- [ ] **Explicit go on Sixtyfour spend** (~$70-200). Last word in thread was implicit pre-approval but I'll ask once more before triggering.
- [ ] **Whether to also retroactively rescore the May 6-7 batches under v3.2** (cheap calibration, no new Jay-time needed). Tracked as criteria.md §11.4 open question #13.

## Decisions baked in

- v3.2 `hud_knowledge_signal` = `unknown` for all Luma cold-attendees (they didn't apply, never had the chance to express HUD-understanding). Don't penalize.
- `events_count` is a soft positive signal — the 16 who attended all 3 events are the warm core (AI Tinkerers SG cohort). Surface this in the rationale, not as a scored field.
- HUD inference Opus for scoring per Minh: "use hud for this."
- bird is the **fallback only**, X API v2 is the default (MEMORY.md updated 2026-05-22, see ehoy commit `b442e25`).

## Sister artifacts created in this thread

| Artifact | Path | Why |
|---|---|---|
| Luma scrape scripts | `ehoy/scripts/luma/` (`scrape-guests.sh`, `lookup-event.sh`, `_cdp-fetch.js`) | Reusable scraper, not date-stamped (it's a tool). |
| Raw scrape data | `ehoy-data/raw/luma/{kill-your-saas, build-or-die, future-internet-demos}/` + `all-events.{csv,json}` | The 760-guest dataset itself. |
| Criteria v3.2 | `ehoy/hive/hud/hiring/criteria.md` (snapshot) | Adds motivation, HUD-knowledge, stale-US, `notes` field. ehoy commit `241c61d`. |
| bird local archive | `ehoy-data/backups/bird/` (gitignored, local-only) | Upstream `github.com/steipete/bird` went private; archived npm package + tarball + safe wrapper. ehoy commit `b442e25`. |
| Twitter/X default flip | `MEMORY.md` + `architecture/custom-scripts-and-crons.md` (ehoy commit `b442e25`) | X API v2 is now the default; bird is fallback. |

## Predecessor runs (for crossref)

| Run | Path | What |
|---|---|---|
| 2026-05-06 cold-inbound triage | `ehoy-data/processed/hud/hiring/2026-05-06-triage/` | 77 candidates, v3.1, includes `all-results.json`, `triage-results.md`, `draft-email-to-jiarui.md`, `per-candidate/` |
| 2026-05-07 pre-Feb triage | `ehoy-data/processed/hud/hiring/2026-05-07-triage-pre-feb/` | Pre-Feb backlog, v3.1, `per-candidate/` |
| 2026-05-08 Jiarui forwards | `ehoy-data/processed/hud/hiring/2026-05-08-jiarui-forwards/` | Forward log + README |

This 2026-05-22 run is the first under v3.2 and the first sourced from external event attendance (rather than cold inbound / pre-Feb backlog).

## Slack threads where this got specified

- #work-internal thread starting `1779294116.206859` (2026-05-21 ~00:04 SGT)
- Key replies:
  - "we have the jay criteria template right?" (`1779381911.897909`) — kicks off criteria v3.2
  - "use hud for this … walk me through what the input is?" (`1779383054.769139`) — confirms HUD inference + asks for layer specs
  - "actually yeah let's do layer 1 - luma+linkedin+twitter, layer 2: sixtyfour bios" (`1779384707.968109`) — final layer spec
  - "clear for layers 1 and 2a, for 2b … X API v2" (`1779384975.973029`) — locks API choice
  - "could we standardise the location?" (`1779389131.283239`) — kicks this task file

## Next steps

1. Final go-ahead on Sixtyfour spend.
2. Cut `scripts/hud-rerank/2026-05-22-luma-attendees/01-build-candidates-from-luma.py` first (cheap, no spend) → verify candidates.jsonl shape.
3. Then `03-enrich-x-api.py` (cheap, $0.04) → validate the X data shape.
4. Then `02-enrich-sixtyfour.py` (the spendy one).
5. Then `04-score-v32.py` (HUD Opus).
6. Then `05-rerank-and-report.py`.

After: write a `notes/v3.2-vs-v3.1-delta.md` if v3.2 retrospectively rescored May 6 batch surfaces or archives anyone differently.
