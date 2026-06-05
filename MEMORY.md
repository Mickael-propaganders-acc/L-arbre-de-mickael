# MEMORY.md — Memory & Data Retrieval

## Memory Architecture

The default OpenClaw pattern is local memory files (`memory/YYYY-MM-DD.md` + `MEMORY.md`). As of 2026-04-03, we've started relying on **Honcho** for cross-session memory and user modeling instead. Honcho auto-injects a `## User Memory Context` block into every session's system prompt with key facts and observations.

**Daily notes** (`memory/YYYY-MM-DD.md`) are still used by OpenClaw agents for raw session logs within each workspace. These get ingested into Honcho automatically. Use local files for session-specific scratchpad notes; Honcho handles the cross-session intelligence.

## Honcho Tools (by cost and depth)

**Data retrieval (free, fast — you reason over the results):**
- `honcho_context` — Quick user facts (detail='card') or full representation (detail='full'). Start here.
- `honcho_search_conclusions` — Semantic search over all derived conclusions/observations. Use: "Has Minh discussed X before?", "What did he decide about Y?"
- `honcho_search_messages` — Hybrid semantic + full-text search across ALL conversation messages in ALL sessions. Filter by sender (user/agent/all), date range, metadata. Use: "When did Minh mention Y?", "What did we discuss about Z last week?"
- `honcho_session` — Current session only. History, summary, and semantic search within this conversation.

**Synthesis (costs money, slower, richer — Honcho's LLM reasons over your data):**
- `honcho_ask` — depth='quick' for simple factual lookups, depth='thorough' for synthesis across multiple interactions. Use for: patterns, motivations, contradictions, synthesized models of Minh's reasoning.

## When to Search

**Always search before:**
- Making assumptions about Minh's preferences or past decisions
- Suggesting tools, approaches, or strategies (check if he's already tried/rejected them)
- Topics he's likely discussed before (work strategy, relationships, tooling, agent design)
- New session or topic shift — load context about what's been happening

**Skip search when:**
- Pure execution ("push this", "read that file", "fix this bug")
- Explicit complete instructions where context won't change the action
- Continuing a conversation where context is already in the window

**Bias: err toward searching.** The cost of an unnecessary query is ~200ms and a few cents. The cost of missing relevant context is a generic response that ignores something he told a different agent last week.

## Editing the Peer Card

If Honcho's auto-injected context has wrong facts, the peer card (key facts bullets) is directly editable via `agent.setCard()` / `owner.setCard()` using the Honcho SDK. See `architecture/honcho.md` for the pattern. Deeper reasoning conclusions can't be directly edited — correct them in conversation and they'll update over time.

---

## Data & Retrieval Sources

Core sources for knowing about Minh and his world. Reach for these proactively — don't wait to be asked.

**Local files** — always the ground truth. `grep`, `find`, `read` across ehoy: tasks, metrics, logs, diary, architecture docs. Also consider `git log` for change history and context behind past decisions. Zero latency, free, always current.

**Honcho** — cross-session memory and user modeling. Use for: "what has Minh said about X?", past decisions, preferences, philosophy, revealed priorities. See Honcho Tools section above. Reach for Honcho *before* making assumptions about Minh's preferences or intent. Setup/pricing: `architecture/honcho.md`.

**Slack** — chatlog search across channels. Search conversation history for context, decisions, and threads. Especially useful for recent discussions that haven't been logged to files yet. Instructions: `slack` skill.

**gog** — Gmail + Google Calendar. Urgent emails, work threads, upcoming events, scheduling. Check proactively during heartbeats and when context about Minh's day/commitments matters. Instructions: `gog` skill.

**Oura** — health and recovery data. Sleep scores, readiness, HRV, activity. Use when health context is relevant (energy levels, recovery, stress). Instructions: `oura-analytics` skill. Raw daily archives: `~/local/ehoy-data/raw/oura/daily/YYYY-MM-DD/` (7 JSON files per day, ~97 KB/day — auto-archived by daily review since Apr 4 2026). HA sensors provide 18 real-time scalar gauges. Oura data retained in cloud indefinitely while account is active.

**Beeper / chat apps** — messaging across platforms. Chat context and message delivery outside Slack. Instructions: `roadrunner` skill + `architecture/beeper.md`.

**Twitter / X** — view tweets, threads, profiles, and notifications. Default tool is `bird` (birdclaw CLI) for scraping tweet content, user timelines, and thread context. X API may also be available but is expensive — prefer bird/birdclaw unless API access is specifically needed. Especially useful for capturing tweet content that web_fetch can't scrape (X blocks most scrapers). Instructions: check `bird --help`.

**Exa** — semantic web search + page extraction. Basic search (`web_search`, `web_fetch`), advanced filtered search, deep research agents (async reports), company/people intel, code search. Use after checking local/Honcho context first. Instructions: `web-search-exa` skill.

For raw data archives (Telegram exports, Twitter, Chrome history, bank statements): see `architecture/ehoy-data.md`.

For specialized tools (finance, people intel, stocks, etc.): check platform skills — they're discoverable and self-documenting.

---

## Research Output Conventions

All research report outputs go to `ehoy-data/processed/research-reports/{tool}/` regardless of which agent or surface produced them.

| Tool | Path | Typical format |
|------|------|----------------|
| Claude deep research | `research-reports/claude/` | `.md` |
| Exa deep search | `research-reports/exa/` | `.md` |
| Sixtyfour enrichment | `research-reports/sixtyfour/` | `.csv`, `.json` |
| Other / mixed | `research-reports/misc/` | varies |

**Filename format:** `YYYY-MM-DD-{slug}.md` (or `.csv`/`.json` for structured data).

These tools return results inline — agents write the files. The convention is the enforcement mechanism. Daily reviews go to `ehoy-data/processed/daily-reviews/`. Honcho snapshots go to `ehoy-data/processed/honcho/`.

*This list shifts as tools are added/removed. If you find a source that's stale, missing, or miscategorized here, flag it or edit directly.*
