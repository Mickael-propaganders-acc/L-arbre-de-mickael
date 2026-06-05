# MEMORY.md — Memory & Data Retrieval

## Memory Architecture

The default OpenClaw pattern is local memory files (`memory/YYYY-MM-DD.md` + `MEMORY.md`). As of 2026-04-03, we've started relying on **Honcho** for cross-session memory and user modeling instead. Honcho auto-injects a `## User Memory Context` block into every session's system prompt with key facts and observations.

**Daily notes** (`memory/YYYY-MM-DD.md`) are still used by OpenClaw agents for raw session logs within each workspace. These get ingested into Honcho automatically. Use local files for session-specific scratchpad notes; Honcho handles the cross-session intelligence.

## Recent Path Migrations (2026-05-24)

**Important for sessions that resume with stale context:** ehoy moved from `~/.openclaw/workspace/ehoy/` to `~/local/ehoy/` on 2026-05-24 (task #696, OpenClaw → Hermes migration prep). The legacy symlink at `~/.openclaw/workspace/ehoy → ~/local/ehoy` was deliberately removed to surface stale references.

- *Old (now invalid):* `~/.openclaw/workspace/ehoy/`, `/Users/minh/.openclaw/workspace/ehoy/`
- *New canonical:* `~/local/ehoy/`, `/Users/minh/local/ehoy/`
- *Unchanged:* `~/local/ehoy-data/` (always lived in `~/local/`, agent-agnostic by absolute path)
- *carnie-the-carnifex repo* (`~/.openclaw/workspace/`) no longer embeds ehoy as a gitlink; references it via absolute-path symlinks for `SOUL.md`/`USER.md`/`MEMORY.md`/`TOOLS.md`.

If a script, cron, doc, or session context references the old path: update to `~/local/ehoy/`. The path is intentionally shared between OpenClaw-Carnie and (incoming) Hermes-Lily so the agent stays unprivileged over the shared brain.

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

**Twitter / X** — view tweets, threads, profiles, and notifications. **Default: X API v2 (Pay Per Use) via `xurl`** — OAuth client is already wired up at `op://Personal - Safe/X Developer API Key` (item `deau452bv43l5ctswa7g52ff3u`), `xurl` v1.1.1 is installed on Carnie (the active workhorse) and Behemoth, and `~/.xurl` holds a live refresh-token chain (auto-rotates on each call, no browser, no cookies). Canonical single-tweet wrapper: `~/local/ehoy/scripts/internal/twitter/archive-tweet.sh <id-or-url>` (idempotent, writes to `ehoy-data/raw/x/saved-tweets/<id>.json`). Raw v2 endpoint: `xurl /2/...`. Single tweet ~$0.005, user profile ~$0.001, refetch within 24h UTC is free. For bulk user metadata, `/2/users/by?usernames=` batches up to 100 handles per call at ~$0.01/call with 24h UTC dedupe — cheap enough that a 1k-handle scrape is sub-$1. Full setup, cost model, and failure modes in `architecture/x-api.md`. Skill ref: `/opt/homebrew/lib/node_modules/openclaw/skills/xurl/SKILL.md`.

*Do NOT fall back to the `browser` tool to load `x.com` / `twitter.com` / `fxtwitter.com` URLs.* `xurl read <id>` (or `archive-tweet.sh <url>`) handles single tweets at ~$0.005 — vastly cheaper than a browser session, and won't get rate-limited or trip Cloudflare. Browser is only acceptable if (a) `xurl` returns 401 and the reauth path in `architecture/x-api.md` is mid-recovery, or (b) Minh explicitly tells you to use the browser. `bird` (the deprecated birdclaw cookie-CLI) is also a no-go for autonomous use — it risks getting `@menhguin` banned. Local snapshot lives in `ehoy-data/backups/bird/` for archival only; the workspace `archive/skills/bird-twitter/` skill is deprecated. If you're tempted to reach for the browser, stop and grep `architecture/x-api.md` first.

**Exa** — semantic web search + page extraction. Basic search (`web_search`, `web_fetch`), advanced filtered search, deep research agents (async reports), company/people intel, code search. Use after checking local/Honcho context first. Instructions: `web-search-exa` skill (tool reference) + `deep-research-orchestration` skill (orchestration / when to fan out / subagent contract — load this *before* any research-flavored subagent spawn).

*"Deep research" defaults to Exa.* Whenever a task calls for **qualitative breadth + depth**, **research before a big automated run** (e.g., scouring the web to build out a large/complex rubric or prompt that agents will then execute), or **explicit "deep research" intent** — use Exa. Two endpoints available:

- **Exa Research (`exa-research-pro`)** — `POST https://api.exa.ai/research/v1` with `x-api-key: $EXA_API_KEY`, or `deep_researcher_start` via MCP. Older endpoint, text+citations output, ~15-25min runs.
- **Exa Agent (beta, since 2026-05-21)** — `POST https://api.exa.ai/agent/runs` with `Exa-Beta: agent-2026-05-07` header. Newer endpoint: schema-validated JSON output (`output.structured` + per-field grounding), `input.data` for row-wise enrichment, `input.exclusion` for dedup, `previousRunId` for iterative refinement, explicit `effort` cost cap (`low|medium|high|xhigh|auto`). Observed pricing: xhigh ~$2/run, ~3 min. Prefer this when output structure matters or follow-up runs likely.

**Default workflow for any non-trivial research task: Exa is the workhorse; the local agent framework audits, synthesises, and back-fills.**

*Note on "the local agent framework":* below referred to as "Claude" because that's what we currently run (`hud/claude-opus-4-7`), but the role belongs to whichever model the framework is using — if we swap to GPT-N / Hermes / a future model, the same role applies. Read "Claude" as a placeholder for the local agent.

1. **Exa Agent xhigh runs the actual research.** POST to `https://api.exa.ai/agent/runs`, kick off with the full scope brief, spawn a polling subagent that writes the report to `ehoy-data/processed/research-reports/exa/YYYY-MM-DD-{slug}.md` when `status=completed`. **The scope brief should explicitly instruct Exa to flag inaccessible or partially-blocked sources** (Twitter/X is the canonical blocker — Exa no longer indexes X for TOS reasons), so the local-agent back-fill pass knows where to dig.
2. **The local agent audits, synthesises, and back-fills.** Once the Exa report lands: read it, sanity-check whether it adhered to the spec, surface what's actionable, flag gaps or contested claims, propose follow-ups. Then *back-fill* the gaps Exa flagged using whatever the local fleet has direct access to that Exa doesn't — X via our integrated X API, local files in `~/local/ehoy/`, ehoy-data archives, MCP servers (Beeper messages, Notion, Slack, etc), live commands on behemoth/Carnie/Peter. Aim for high info density and err toward more breadth/depth on report-class deliverables — the merge artifact should be visibly more comprehensive than the Exa output alone.
3. **State which tool was used** when surfacing a research report ("Exa Agent xhigh, $X, Ymin + local-agent back-fill pass" / "Local-agent OpenClaw subagent only — Exa unavailable" / etc.). Mandatory. Prevents provenance ambiguity and helps with ablation comparisons.

Manual orchestration via local-agent subagents with ad-hoc `web_search` loops is the *fallback*, used only when (a) Exa Agent / Exa Research can't do the decomposition you need, (b) you need multi-track research with different source policies per track, or (c) Exa is unavailable. Ablation comparison run 2026-05-30 ([Slack thread](https://menhguin.slack.com/archives/C0ABMV03NJF/p1780088162663429)) showed Exa Agent xhigh was decisively better on source rigor (12 anthropic.com primaries vs 7, 5 arxiv vs 0), more actionable (sketched concrete folder layouts), cheaper ($2 vs ~$1-2 token cost), faster (3.45min single call vs 11min + 2 failed runs), and lower-failure-rate (no announcement-trap). Reports both on disk for reference: `research-reports/claude/2026-05-30-architecture-docs-agent-ops-at-scale.md` (local-agent version) + `research-reports/exa/2026-05-30-architecture-docs-agent-ops-at-scale-EXA.md` (Exa version).

The endpoints (for invocation):

- **Exa Research (`exa-research-pro`)** — `POST https://api.exa.ai/research/v1` with `x-api-key: $EXA_API_KEY`, or `deep_researcher_start` via MCP. Older endpoint, text+citations output, ~15-25min runs.
- **Exa Agent (beta, since 2026-05-21)** — `POST https://api.exa.ai/agent/runs` with `Exa-Beta: agent-2026-05-07` header. Schema-validated JSON output (`output.structured` + per-field grounding), `input.data` for row-wise enrichment, `input.exclusion` for dedup, `previousRunId` for iterative refinement, explicit `effort` cost cap (`low|medium|high|xhigh|auto`). Pricing: xhigh ~$2/run, ~3 min. **Preferred for most synthesis-class tasks** — use this unless you have a specific reason to use `exa-research-pro` (deeper bibliography, longer wall-clock acceptable).

Query shape (Exa Agent): `query` at top level, NOT under `input` (e.g. `{"query":"...","effort":"xhigh"}` — NOT `{"input":{"query":"..."}}`).

**Before launching any deep research run, load the `deep-research-orchestration` skill.** It defines the pre-launch clarification protocol (with defaults so you only ask on axes that materially change the design), orchestration heuristics (when to single-call vs orchestrated fanout), effort scaling tiers, subagent task contract (7 fields + file-output gate §5a), handoff format (§6.0 persist-before-announce), citation/audit pass, disagreement resolution, and source-tier policy. Provider-agnostic; works for Exa Agent / Exa Research / Claude DR / Gemini DR / manual orchestration / Hermes-style harnesses.

Generic `web_search` / `web_fetch` is for quick single-fact lookups, link grabs, freshness checks — not for synthesis. **A loop of `web_search` calls inside a subagent is not "deep research" — it's the fallback path.** If you find yourself writing a subagent brief that says "use web_search to research X", stop and route through Exa Agent + `deep-research-orchestration` instead.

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

---

## Slack Reply Conventions

**Never use `replyBroadcast: true` on Slack messages.** When replying inside a thread, stay in the thread. Don't broadcast thread replies to the parent channel — Minh finds the duplicate (thread + channel) annoying.

- Default for any `message` action=send inside a thread: omit `replyBroadcast` entirely (or set `false` explicitly if you want to be defensive about it)
- The `chat.postMessage` `reply_broadcast` flag stays off, period
- If a thread reply needs to surface to the channel, do it as a *separate* top-level message (`topLevel: true`) with a link or summary — never the auto-broadcast toggle
- Exception: only if Minh explicitly asks for broadcast ("also send this to channel")

## Slack Progress Mode (2026-06-01)

Slack streaming config switched from `partial` → `progress` with `nativeTaskCards: true`, `render: "rich"`, `commandText: "status"`. Renders a Slack-native plan/task card during long runs instead of editing draft text repeatedly. Tool/command names show but raw command bodies are hidden (`commandText: status`). Hot-reloaded, no restart needed. If it gets annoying for short chat-style answers, revert via `channels.slack.streaming.mode: "partial"`.
