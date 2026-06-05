# Task #597 — Iterate on Data Flows: Catalog All Data Sources

**Status:** todo
**Due:** 2026-04-06 (Sunday)
**Assigned:** human+agent (Minh + Carnie)
**Category:** ehoy/infrastructure

## Context

On 2026-04-03, we added several data sources in a single session:
- **Home Assistant** — Docker container on Mac Mini, tracking:
  - iPhone location (GPS + zone transitions)
  - Oura ring biometrics (18 sensors via REST API)
  - Phone sensors (battery, connection, SSID)
- **Pocket AI** — IRL voice recording device (setup in progress)
- **Location webhook** — HA zone transitions → ehoy-data/raw/home-assistant/location-logs/
- **Oura historical export** — one-time backfill at ehoy-data/raw/oura/historical/

These join existing sources: Slack, Gmail/Calendar (gog), Oura API (oura-analytics skill), Beeper, Twitter/X (bird), Exa, ehoy-data archives.

## Problem

Data sources are documented in scattered places:
- `MEMORY.md` — partial list under "Data & Retrieval Sources" (stale, missing HA)
- `architecture/home-assistant.md` — HA-specific (just created)
- `architecture/ehoy-data.md` — archive structure
- Individual skill SKILL.md files — per-tool docs

No single place answers: "What data do we have, where does it live, and how does it flow into the daily review?"

## Done When

1. Single authoritative data source catalog exists (decide: expand MEMORY.md or new `architecture/data-sources.md`)
2. Each source documented: what it provides, where it lives, refresh cadence, how it feeds daily review
3. Oura duplication resolved or clear plan documented (HA sensors vs oura-analytics — cron reminder set May 8)
4. No undocumented data paths

## Decisions Needed

- **Where to put the catalog:** MEMORY.md (already has a partial list) vs dedicated `architecture/data-sources.md` (cleaner separation)
- **Oura consolidation:** Keep both paths (HA for real-time, oura-analytics for daily review) or unify?
- **Pocket integration plan:** How will recordings flow into the review pipeline?

## Notes

- The daily-review skill (Phase 3) was updated to query HA location data — this is the first cross-source inference in the physical narrative
- Layer 3 (biometric overlay) is marked experimental — track whether it adds signal in the first few daily reviews

## Weekend Iteration Scope (added Apr 4)

Beyond the catalog, iterate on:
- **Deductive reasoning quality** in daily review physical narrative — first run (Apr 3) missed obvious cross-references (HA gap = HA installed today). Added worked example + generalisable 3-question heuristic to skill.
- **Honcho integration with headless agents** — Honcho has been helpful but needs workarounds for headless (cron) sessions. Explore how to make cross-session memory more accessible to the daily review cron.
- **Generalisable reasoning over hardcoded heuristics** — the physical narrative should use the 3-question heuristic ("what do I know? simplest explanation? what contradicts?") not domain-specific rules. This scales to new data sources without skill edits.

## Honcho Integration Ideas (added Apr 4)

Beyond the daily review, explore Honcho in:
- **Heartbeat checks** — quick `honcho_ask('anything urgent Minh mentioned recently?')` before deciding to reach out
- **Task triage** — `honcho_search_conclusions('what does Minh find interesting right now')` to pick tasks that match his energy
- **New session bootstrap** — more aggressive searching for relevant prior conversations beyond auto-injected context

### Open Questions
- Are the Phase 3 Honcho queries the right ones? First run will tell.
- `honcho_search_conclusions` queries feel generic — iterate on query specificity after seeing results
- How much does `honcho_context(full)` add over the auto-injected card for a headless cron agent?

## Design Constraint (Minh, Apr 4 02:02)

> "usually i want the query heuristics to both be simpler and more generalisable and also more in-depth"

Thread: https://menhguin.slack.com/archives/C0ABMV03NJF/p1775266800618179

The tension: simple enough to fit in one principle, general enough to apply to any data source or anomaly, yet deep enough to produce genuinely insightful inference. The 3-question heuristic (what do I know / simplest explanation / what contradicts) is a v1 attempt. Iterate toward something that satisfies all three axes simultaneously.
