# OpenClaw Plugins

*Last verified: 2026-05-20*

Plugins extend OpenClaw's runtime with native code — registering tools, hooks, providers, and event handlers. Unlike skills (prompt instructions + scripts), plugins run at the system level.

> **[CUSTOM]** The Honcho plugin uses a custom peer-ID override file (`~/.honcho/openclaw-peers.json`) and a locally patched multi-peer fix; the Slack and Telegram channel plugins use a non-default `messages.groupChat.visibleReplies: "automatic"` override. See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Storage

- **Install path:** `~/.openclaw/extensions/<plugin-name>/`
- **Config:** `~/.openclaw/openclaw.json` → `plugins.entries.<plugin-name>`
- **Allow list:** `plugins.allow` array in openclaw.json
- **Slots:** `plugins.slots` for exclusive categories (e.g., `memory`)

## Active Plugins (Carnie)

### openclaw-honcho (Memory — Slot: memory)
- **Version:** 1.5.0 (upgraded 2026-05-20 — was 1.4.1, before that 1.2.1)
- **Source:** npm `@honcho-ai/openclaw-honcho`
- **What it does:** AI-native memory via Honcho. Deriver extracts observations from conversations, Dialectic answers queries, Dreamer consolidates. Injects User Memory Context into system prompt every turn (peer card + observations).
- **Tools exposed:** `honcho_session`, `honcho_context`, `honcho_search_conclusions`, `honcho_ask`, `honcho_search_messages`, `memory_search`, `memory_get` (7 tools per plugin manifest contracts.tools, 1.5.0).
- **Hooks:** `before_prompt_build` (injects context), `agent_end` (captures messages), `before_compaction` + `before_reset` (flush unsaved messages), `subagent` (parent peer tracking).
- **Config:** `~/.openclaw/openclaw.json` → `plugins.entries.openclaw-honcho`. Must include `hooks.allowConversationAccess: true` (added 2026-05-19 — OpenClaw 2026.5.x gate). API key resolved from `HONCHO_API_KEY` env via 1P. Workspace ID: `openclaw`.
- **Peer ID overrides (custom):** `~/.honcho/openclaw-peers.json` maps `sender_id → peer_id` for participant peers. `defaultUnknownPolicy: "per-sender"`. See `architecture/honcho.md → Peer Naming` for the mapping table. Agent peer rename (e.g. `agent-main` → `agent-carnie`) handled via workspace metadata `agentPeerMap` + setting `metadata.agentId = main` on the chosen peer; plugin's `getAgentPeer()` discovers it on next turn.
- **API:** Honcho v3 at api.honcho.dev. Workspace: `openclaw`. Peers (canonical, post-rename): `owner`, `agent-carnie`, `minh`, plus per-sender peers for group-chat participants.
- **Status:** Live. Three major bugs resolved 2026-05-20 (see `architecture/honcho.md → Known Bugs`): `buildSessionKey()` overflow, `contracts.tools` missing, `agent_end` blocked. Historical backfill in flight via task 681 (`scripts/honcho-ingest-v3.py`) to close the late-March → May-19 ingestion gap.
- **SDK compatibility:** plugin-sdk `routing` imports (uses `isCronSessionKey`, `isSubagentSessionKey`). Compatible with OpenClaw 2026.5.x.
- **Known issues:** Long-tail Honcho API latency — occasional `TimeoutError: Request timed out after 30000ms` on `before_prompt_build` / `agent_end`. ~10-20 per day; non-blocking but worth watching.
- **Related tasks:** #470, #498, #554, #559, #560, #681

### exa (Web Search — Provider: exa)
- **Version:** Bundled with OpenClaw (not separately versioned)
- **Source:** Bundled with OpenClaw (at the global npm install path, e.g. `/opt/homebrew/lib/node_modules/openclaw/dist/exa-*.js`)
- **What it does:** Replaces Brave as default web search provider. Neural + keyword search with date filters and content extraction.
- **Tools exposed:** `web_search` (routed through Exa API)
- **Config:** `plugins.entries.exa.enabled: true` + `tools.web.search.provider: "exa"` + `EXA_API_KEY` env var
- **Search modes:** auto, neural, fast, deep, deep-reasoning, instant
- **Limitations:** Only exposes `/search` endpoint. No `find_similar`, `contents`, or `answer`. Use mcporter for full Exa API.
- **Status:** Live on Carnie VPS. Broken on Peter Mac Mini (launchd env resolution issue — see #557).

### mcporter (MCP Bridge — not a plugin, CLI tool)
- **Version:** 0.7.3
- **What it does:** Bridges MCP servers into OpenClaw. Currently configured with Exa MCP.
- **Exa MCP tools:** `web_search_exa`, `web_search_advanced_exa`, `crawling_exa`, `deep_search_exa` (with deep-reasoning mode)
- **Only on:** Carnie VPS. Not yet installed on Mac Mini primary host or MacBook.

### Slack & Telegram (Channel plugins)
- **Source:** Bundled with OpenClaw
- **Config:** Socket mode for Slack, bot token for Telegram
- **Status:** Live on both Carnie and Peter

## Disabled/Inactive Plugins

### openclaw-supermemory
- **Status:** Disabled (`enabled: false`). Config present with API key and custom containers (work/personal/projects).
- **Why disabled:** Replaced by Honcho for memory slot. May re-enable for external source connectors (Gmail/Drive sync) per #554 architecture.

### memory-core, memory-lancedb
- **Status:** Disabled. Built-in OpenClaw memory backends, replaced by Honcho.

## Plugin vs Skill Decision Guide

Use a **plugin** when:
- You need to register new tools in the tool definition list
- You need to hook into system events (prompt build, agent end, etc.)
- You need to add a search/memory provider
- It's a system-level integration (messaging channels, auth providers)

Use a **skill** when:
- It's workflow instructions + scripts
- It can be expressed as "when X happens, do Y using existing tools"
- You want it version-controlled in the workspace git repo

## Available Bundled Plugins (post-3.22)

Not yet enabled but available:
- **Tavily** — `tavily_search` + `tavily_extract` (alternative search provider)
- **Firecrawl** — `firecrawl_search` + `firecrawl_scrape` (full-page scraping)
- **Context7** — MCP library docs (up-to-date API reference)
- **Claude marketplace plugins** — can now install via `plugin@marketplace` syntax
- **Codex/Cursor bundles** — can import skills from other AI coding tool ecosystems

## Architecture Notes

- Plugins install to `~/.openclaw/extensions/` which is **not** in the workspace git repo
- Plugin config lives in `openclaw.json` which is also not in the workspace git repo
- For machine reproducibility: document plugin list + versions here, actual config migrates via #418 (1Password sync)
- The `plugins.allow` array is a security allowlist — plugins not listed are blocked even if installed
