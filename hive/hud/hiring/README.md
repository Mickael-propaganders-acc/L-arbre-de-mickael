# HUD Hiring — v4 Architecture Pointer

*Last updated: 2026-05-22 (v3.2 criteria + 2026-05-22 luma-attendees run added). Canonical workflow lives in `hud-evals/peter-bot`.*

## What lives where

| What | Where (canonical) | Why there |
|------|---|---|
| Scoring rubric | `peter-bot/prompts/criteria.md` | Peter loads it directly; single source of truth |
| Sourcing workflow | `peter-bot/skills/lead-sourcing/` | Triggered when Jay queries / researches a candidate |
| Outreach workflow | `peter-bot/skills/lead-outreach/` | Triggered when Jay says "email them" |
| Sourcing data (CSV) | `peter-bot/data/` | exemplars, find_similar results, candidates_seen, backfill batches |
| Ashby integration scripts | `peter-bot/skills/ashby-custom/scripts/` | thin shell wrappers around Ashby REST |
| Investigation reports | `ehoy/tasks/task-files/00000656-investigation-{A,B,C}.md` | one-off discovery outputs from 2026-05-09 |
| Research synthesis | `ehoy-data/processed/research-reports/exa/2026-05-09-recruiting-best-practices-synthesis.md` | Exa research-pro output, $3.41 / 8.4min |

## What lives in ehoy (this repo) going forward

- `criteria.md` — *snapshot only*. Edits land on `peter-bot/prompts/criteria.md` first. **As of 2026-05-22 the ehoy snapshot is ahead of canonical (v3.2 vs v3.1).** Sync needed before next Peter run.
- `criteria-v1-archive.md` / `criteria-v2-archive.md` — historical versions, preserved.
- `README.md` (this file) — the pointer.
- Anything else in this folder is investigation/scratch.

## Past runs / candidate batches (the "where did that go" index)

All outbound-derived hiring artifacts live under `~/local/ehoy-data/processed/hud/hiring/YYYY-MM-DD-<slug>/`. The accompanying pipeline code (when it exists) lives under `ehoy/scripts/hud-rerank/YYYY-MM-DD-<slug>/` with a matching slug.

| Date | Slug | Source | Criteria version | Data dir | Scripts dir | Task file |
|---|---|---|---|---|---|---|
| 2026-05-06 | `triage` | Cold inbound emails | v3.1 | `ehoy-data/processed/hud/hiring/2026-05-06-triage/` (77 candidates: per-candidate/, all-results.json, triage-results.md, draft-email-to-jiarui.md) | n/a | `00000656-hud-hiring-autonomous-recruiter.md` |
| 2026-05-07 | `triage-pre-feb` | Pre-Feb cold inbound backlog | v3.1 | `ehoy-data/processed/hud/hiring/2026-05-07-triage-pre-feb/` | n/a | `00000656-*.md` |
| 2026-05-08 | `jiarui-forwards` | Forward log to Jiarui | v3.1 | `ehoy-data/processed/hud/hiring/2026-05-08-jiarui-forwards/` (forward-log.txt + README) | n/a | `00000656-*.md` |
| 2026-05-22 | `luma-attendees` | Luma scrapes (Kill your SaaS / Build or Die / Future Internet Demos, 760 unique) | **v3.2** | `ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/` | `ehoy/scripts/hud-rerank/2026-05-22-luma-attendees/` | `00000686-luma-attendees-rerank.md` |

*Raw data sources used as input:*
- Cold inbound: Gmail HUD inbox via gog
- Luma: `ehoy-data/raw/luma/{kill-your-saas, build-or-die, future-internet-demos}/` + combined `all-events.{csv,json}` (760 unique guests). Scraped 2026-05-22 via `ehoy/scripts/luma/scrape-guests.sh`.

## Luma scraping method (used for the 2026-05-22 batch)

Canonical docs live in [`architecture/luma.md`](../../../architecture/luma.md) (full architecture, gotchas, troubleshooting) and `scripts/luma/README.md` (in-tree quick start). The 2026-05-22 batch followed that flow: undocumented `api.luma.com/event/get-guest-list` driven via CDP from a logged-in openclaw browser tab → per-event JSON in `ehoy-data/raw/luma/<slug>/guest-list.json` → stitched + deduped by `scripts/hud-rerank/2026-05-22-luma-attendees/01-build-candidates-from-luma.py` into `candidates.jsonl` (760 unique guests across 366 / 415 / 118 profiled attendees on the three events).

## v4 architecture summary

1. **Sourcing** — Two paths in `peter-bot/skills/lead-sourcing/`:
   - *Standard sixtyfour flow* — Jay's existing ad-hoc lookups. Sixtyfour `/enrich-linkedin` (or `/people-intelligence` if no LinkedIn URL) → score against criteria.md → present in #peter-chat.
   - *Experimental find_similar loop* — Exa `/findSimilar` from canonical exemplars (criteria.md §6 + Sumanth + Daksh) → dedupe vs `candidates_seen.csv` → Sixtyfour `/enrich-linkedin` on survivors → score → rank → present 12-24 to Jay in #peter-chat for emoji-tier vote.
2. **Outreach** (`peter-bot/skills/lead-outreach/`) — when Jay okays a candidate: Sixtyfour `/find-email` (personal first, work secondary) → Resend send → Ashby `application.changeStage` to "Reached Out".
3. **Pipeline tracking** — Ashby is the source of truth. Two stages relevant: `New Lead` (queried/sourced but not contacted) and `Reached Out` (Jay explicitly sent). Both stages exist on every job's interview plan; the candidate-pipeline view aggregates them under "Leads" but they're distinct.
4. **Calibration loop** — Jay/Jiarui verdicts captured back in `peter-bot/data/` as exemplar tier updates (explicit-yes → canonical, explicit-no with reason → anti-pattern, no-comment → implicit). Single sourcing CSV with `category` column tags rows.

## Round-1 plan (in progress as of 2026-05-09)

- ✅ peter-bot lead-sourcing SKILL.md refreshed with live job IDs (`4b9e761`)
- ✅ criteria.md v3.1 imported to peter-bot/prompts/ (`7122daf`)
- ⏳ #peter-chat backfill (March + April-May partitions) → `peter-bot/data/backfill-{date}.csv` for Jay-queried→New-Lead and Jay-reached-out→Reached-Out classification
- ⏳ first find_similar round on Research Engineer (=MLE) seed exemplars

## Current decisions baked into v4

- *MLE = Research Engineer* (jobId `fc6204a5-5fb1-4b3e-9a04-c9b8b8144123`). Default for `lead-add.sh --job-id`.
- *Jay-facing card style:* italics-only mrkdwn, no bold, lowercase conversational tone, tier-emoji headers for batches, ~25-80 words for T1 single profile. Matt LeMay reply in #peter-chat thread `1776268291` is the canonical T1 template.
- *Email priority:* personal > work (highest response probability for outreach).
- *Custom fields in Ashby:* skipped for now. Score and source-attribution data goes in candidate notes, not formal custom fields.
- *Slack reactions → Ashby stages:* skipped — Jay's reactions aren't standardized enough.
- *qa-agent (Sixtyfour second-pass):* skipped — our criteria.md is more tailored to Jay than any vendor-blind score.
- *Sixtyfour tier:* `high` when `/people-intelligence` is invoked; `/enrich-linkedin` (the default path) doesn't take a tier param.

## Open items / known stale

- *email-templates/* in peter-bot still has files for closed roles (devops, FE, design, chief-of-staff, BDR, ops-lead). Needs separate refresh pass.
- *hud-ai-agents[bot] GitHub App token:* expired. Carnie commits as `carnie@menhguin.dev` under Minh's PAT. Refresh later when convenient.
- *pipeline view stage breakdown:* both "New Lead" and "Reached Out" exist on every job's interview plan, but Ashby's pipeline view aggregates them under "Leads" column. To see the breakdown, filter by stage or click into the column.

## How to update going forward

1. Edits to the rubric → push to `peter-bot/prompts/criteria.md`. Sync the snapshot here when meaningful.
2. Edits to sourcing/outreach skills → push to `peter-bot/skills/`.
3. New investigation/research → land in `ehoy/tasks/task-files/` or `ehoy-data/processed/research-reports/`.
4. Track decisions and milestones → `tasks/task-files/00000656-hud-hiring-autonomous-recruiter.md`.
