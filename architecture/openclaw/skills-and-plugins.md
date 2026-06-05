# OpenClaw Skills & Plugins Stack

*Last verified: 2026-05-24 (full audit pass, see #693 / #700)*

Single document covering both **plugins** (native runtime extensions) and **skills** (prompt + script bundles). Successor to the archived `plugins.md`.

> **[CUSTOM]** The Honcho plugin uses a custom peer-ID override file (`~/.honcho/openclaw-peers.json`) and a locally patched multi-peer fix; the Slack and Telegram channel plugins use a non-default `messages.groupChat.visibleReplies: "automatic"` override. See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry.

---

## Quick reference

- **Active plugins (Carnie):** 5 — `browser`, `exa`, `telegram`, `honcho`, `slack`
- **Workspace skills:** 21 (post-archive sweep 2026-05-24)
- **Bundled openclaw skills:** ~57 available, ~14 ready (others disabled by missing binaries)
- **ehoy `.claude/skills/`:** 11 cross-repo skills loaded via `skills.load.extraDirs`

---

## Plugins (Carnie)

Plugins extend OpenClaw's runtime with native code — registering tools, hooks, providers, event handlers. Run at the system level, not via prompts.

### Storage
- Install path: `~/.openclaw/extensions/<plugin-name>/` and `~/.openclaw/npm/node_modules/<pkg>/`
- Config: `~/.openclaw/openclaw.json` → `plugins.entries.<plugin-name>`
- Allow list: `plugins.allow` array in openclaw.json
- Slots: `plugins.slots` for exclusive categories (e.g., `memory`)

### Active Plugins

#### openclaw-honcho (Memory — Slot: memory)
- **Version:** 1.5.0 (upgraded 2026-05-20)
- **Source:** npm `@honcho-ai/openclaw-honcho`
- **What it does:** AI-native memory via Honcho. Deriver extracts observations, Dialectic answers queries, Dreamer consolidates. Injects User Memory Context into system prompt every turn.
- **Tools exposed:** `honcho_session`, `honcho_context`, `honcho_search_conclusions`, `honcho_ask`, `honcho_search_messages`, `memory_search`, `memory_get` (7 tools)
- **Hooks:** `before_prompt_build`, `agent_end`, `before_compaction`, `before_reset`, `subagent`
- **Config:** `plugins.entries.openclaw-honcho`. Requires `hooks.allowConversationAccess: true` (OpenClaw 2026.5.x gate). API key resolved from `HONCHO_API_KEY` env via 1P. Workspace ID: `openclaw`.
- **Peer ID overrides (custom):** `~/.honcho/openclaw-peers.json` maps `sender_id → peer_id`. Agent peer rename via workspace metadata `agentPeerMap` + `metadata.agentId = main`.
- **API:** Honcho v3 at api.honcho.dev. Peers (post-rename): `owner`, `agent-carnie`, `minh`, plus per-sender peers.
- **Known issues:** Occasional `TimeoutError` (~10-20/day) on Honcho API calls, non-blocking.
- **Related:** #470, #498, #554, #559, #560, #681

#### exa (Web Search — Provider: exa)
- **Source:** Bundled with OpenClaw
- **What it does:** Default web search provider (replaces Brave). Neural + keyword search with date filters and content extraction.
- **Tools exposed:** `web_search` (routed through Exa API)
- **Config:** `plugins.entries.exa.enabled: true` + `tools.web.search.provider: "exa"` + `EXA_API_KEY` env
- **Search modes:** auto, neural, fast, deep, deep-reasoning, instant
- **Limitations:** Only `/search` endpoint. No `find_similar`, `contents`, `answer`. Use mcporter for full Exa API.
- **Status:** Live on Carnie. Broken on Peter Mac Mini (#557).

#### slack (Channel)
- **Version:** 2026.5.18
- **Source:** npm `@openclaw/slack`
- **Config:** Socket mode
- **Status:** Live

#### telegram (Channel)
- **Source:** Bundled with OpenClaw
- **Config:** Bot token
- **Status:** Live

#### browser (Browser automation)
- **Source:** Bundled with OpenClaw
- **What it does:** Browser tool for tab/snapshot/screenshot/click/type/etc operations
- **Plugin-skill companion:** `~/.openclaw/plugin-skills/browser-automation/SKILL.md` — agent-side guidance
- **Status:** Live

### Disabled / Available

- **openclaw-supermemory** — Disabled. May re-enable for external source connectors (Gmail/Drive sync) per #554.
- **memory-core, memory-lancedb** — Disabled. Built-in memory backends, replaced by Honcho.
- **Tavily, Firecrawl** — Alternative search providers, not currently enabled.
- **Context7** — MCP library docs, available bundled.
- **Provider plugins** — anthropic, alibaba, arcee, azure-speech, byteplus, cerebras, chutes, cloudflare-ai-gateway, etc. (~80 disabled providers — opt-in per use case).

### MCP Bridge (mcporter, not a plugin)

- **Version:** 0.11.3 (brew tap `steipete/tap/mcporter`, switched from npm 2026-05-24)
- **What it does:** Bridges MCP servers into OpenClaw as tools.
- **Currently configured:** Exa MCP (`web_search_exa`, `web_search_advanced_exa`, `crawling_exa`, `deep_search_exa`)
- **Installed on:** Carnie + Behemoth (parity achieved 2026-05-24)

---

## Skills

### Workspace skills (Carnie) — current 21

After 2026-05-24 archive sweep. All paths relative to `~/.openclaw/workspace/skills/`.

#### Confirmed first-party / official affiliation
- **`crypto-com-app`** — Crypto.com Inc. (SKILL.md frontmatter `author: "Crypto.com"`, upstream `github.com/crypto-com/crypto-agent-trading`)
- **`sixtyfour-skill`** — Roham Mehrabi, Head of Growth at Sixtyfour (rxhxm on GitHub/ClawHub)
- **`web-search-exa`** — Ishan Goswami, Exa team (theishangoswami; Minh commissioned v2.0.0 upgrade)
- **`obsidian-cli`** v2.0.0 — Wraps *official* Obsidian CLI v1.12+ shipped Feb 2026. Installed via `openclaw skills update --all`, replaced community `yakitrak/obsidian-cli` wrapper.

#### Effectively first-party (author owns underlying tool)
- **`roadrunner`** — Author johntheyoung also owns the `rr` CLI. *Note: Beeper has since shipped an official CLI `beeper/desktop-api-cli` (binary `beeper`) — KIV swap, see "Deferred" below.*

#### Bespoke / workspace patterns (no first-party equivalent exists)
- **`home-assistant`** — by iAhmadZain (NOT Minh, despite Minh being a HA Core contributor). Thin REST wrapper. *KIV potential swaps, see "Deferred" below.*
- **`ibkr`** — by oscraters. IBKR has no official agent skill. *KIV: borrow permission-gate pattern from ClawHub `ibkr-investing`.*
- **`oura-analytics`** — 17-module custom setup (alerting, baseline, productivity correlation, Obsidian/Telegram cron). Oura ships no official CLI/SDK (zero public repos at github.com/ouraring). *Workspace remains best option.*
- **`stock-market-pro`** — Wraps `yfinance`. No first-party from Yahoo/Polygon/Alpha Vantage.
- **`us-stock-analysis`** — Analysis methodology framework (4 reference docs). Complementary to `stock-market-pro`, not redundant.
- **`pocket-ai-custom`** — Wraps Pocket AI REST API. Pocket ships official MCP server (no SKILL.md). *KIV: switch to MCP, see "Deferred" below.*
- **`ralph-mode`** — Self-contained agent autonomous-loop pattern. No vendor equivalent.
- **`deep-research-orchestration`** — Bespoke orchestration layer (Anthropic multi-agent blog + Cochrane/Heuer methods).
- **`frontend-design-3`** — *Actually identical to Anthropic's official `anthropics/skills/frontend-design` (PR #98, Nov 2025)*. The "-3" is a local revision. *KIV: switch to upstream + maintain overlay.*

#### Workspace overrides of bundled (workspace version kept for now)
- **`github`** — Workspace version has more detailed PR docs than bundled. *KIV: GitHub CLI team published official `cli/cli/skills/gh` (PR #13244, Apr 2026); also Hermes' 5 split github skills.*
- **`1password-sa`** — Service-account flow variant. Hermes' bundled `1password` assumes desktop app integration; SA is needed for headless. *Keep until Hermes' `1password` confirmed to cover SA.*

#### Auth-mode pairs
- **`reddit` + `reddit-read-only`** — Both by theglove44 (the top-downloaded ClawHub Reddit skill author). Reddit Inc. has no official agent CLI/SDK (their `devvit-mcp` is for building Reddit apps, not external automation).

#### Workspace integrations
- **`slack-custom`** — Heavier than Hermes' bundled `slack` channel: adds shell scripts for advanced ops (topic-set, search, user groups, file upload). *Keep through Hermes migration, audit after.*
- **`resend-custom`** — 30 bash scripts hitting Resend REST directly. *KIV: switch to ClawHub `resending-emails` (wraps official `resend` CLI) once we confirm the CLI is on all relevant nodes.*

### Archived workspace skills (`~/.openclaw/workspace/archive/skills/`)

Reversible via `mv`. Pulled or replaced 2026-05-24:

| Skill | Reason | Replacement |
|---|---|---|
| `apple-notes` | Bundled equivalent | Hermes bundled `apple-notes` (same `memo` CLI) |
| `bird-twitter` | Per Minh: "weird non-overlaps", official X CLI exists | Hermes bundled `xurl` (X dev team official) |
| `gifgrep` | Bundled equivalent | Hermes bundled `gif-search` |
| `gog` | Bundled equivalent | Hermes bundled `google-workspace` (gws CLI, broader) |
| `obsidian` | Wrapped community `yakitrak/obsidian-cli`, official superseded | `obsidian-cli` v2.0.0 (workspace) wrapping official Obsidian CLI v1.12+ |
| `peekaboo` | Bundled equivalent (same `peekaboo` brew tool) | Bundled `peekaboo` (OpenClaw + Hermes ship) |
| `spotify-player` | Bundled equivalent | Hermes bundled `spotify` |
| `yuyonghao-summarize` | Pure republished cruft; bundled is canonical | Bundled `summarize` (Steipete authors both CLI and SKILL.md) |
| `1password-cli` | Workspace had older variant; `1password-sa` kept for SA flow | Hermes optional `1password` (`hermes skills install official/security/1password`) |

Earlier-archive entries (pre-2026-05-24): `ashby-custom`, `attio-custom`, `brave-search`, `clawddocs`, `self-improving-agent`, `sixtyfour-custom`, `youtube-watcher`.

### Bundled openclaw skills

Located at `/opt/homebrew/lib/node_modules/openclaw/skills/`. Ship with the openclaw npm package. ~57 total, ~14 "ready" (have their required binaries installed):

Ready on Carnie: `1password`, `apple-notes`, `gifgrep`, `github`, `gog`, `mcporter`, `obsidian`, `peekaboo`, `slack`, `songsee`, `spotify-player`, `summarize`, `tmux`, `weather`, plus the openclaw-internal: `clawhub`, `coding-agent`, `model-usage`, `session-logs`, `skill-creator`, `taskflow`, `taskflow-inbox-triage`.

Disabled (binaries missing): `apple-reminders`, `bear-notes`, `blogwatcher`, `blucli`, `camsnap`, `discord`, `eightctl`, `gemini`, `gh-issues`, `goplaces`, `healthcheck`, `himalaya`, `imsg`, `meme-maker`, `nano-pdf`, `node-connect`, `node-inspect-debugger`, `notion`, `openai-whisper`, `openai-whisper-api`, `openhue`, `oracle`, `ordercli`, `python-debugpy`, `sag`, `sherpa-onnx-tts`, `sonoscli`, `spike`, `things-mac`, `trello`, `video-frames`, `voice-call`, `wacli`, `xurl`.

> ⚠️ **Bundled skills do NOT migrate to Hermes**. The `hermes claw migrate` command imports workspace skills only. Hermes ships its own bundled skill set (89 built-in skills, separate catalog). See [Hermes migration notes](#hermes-migration-implications) below.

### ehoy `.claude/skills/` — cross-repo

Loaded via `skills.load.extraDirs` config. Already portable, lives in the ehoy repo at `~/local/ehoy/.claude/skills/`:

`agent-path-navigation-reviewer`, `agent-task-workflow`, `beep-boop-call-your-human`, `carnie-peter-swap`, `expected-value-calculation`, `heartbeat`, `prompt-refactor`, `remindme-custom`, `send-to-archive`, `skill-creator-anthropic`, plus the daily-review pipeline skills.

### Plugin-skills (`~/.openclaw/plugin-skills/`)

- **`browser-automation`** — agent-side guidance for using the `browser` plugin tool. Comes with the plugin.

---

## Hermes migration implications

⚠️ **Non-exhaustive — requires verification at #693 P5.** Tracked in detail in [tasks/task-files/00000700-skills-plugins-hermes-export.md](../../tasks/task-files/00000700-skills-plugins-hermes-export.md).

### What migrates with `hermes claw migrate`

- ✅ Workspace skills (`~/.openclaw/workspace/skills/`) → `~/.hermes/memories/openclaw_skills/`
- ✅ SOUL.md, MEMORY.md, USER.md, AGENTS.md → workspace files
- ✅ Model config + custom providers
- ✅ MCP server definitions (post-migration: `mcp_servers` block in `~/.hermes/config.yaml`)
- ✅ Per-skill `skills.config` values
- ⚠️ API keys only with `--migrate-secrets` flag (opt-in)
- ❌ **Bundled openclaw skills** (Hermes has its own)
- ❌ Plugins (`~/.openclaw/extensions/`)
- ❌ Sessions, logs, cron jobs (archive-only)
- ❌ Auth tokens (need re-auth)

### Hermes-side equivalents

| OpenClaw plugin/skill | Hermes equivalent | Notes |
|---|---|---|
| `openclaw-honcho` plugin | Hermes first-class Honcho integration | `hermes memory setup → honcho`. Config + server-side data preserved across migration. Set `memory.provider: honcho` in `~/.hermes/config.yaml`. |
| `exa` plugin (web search) | Hermes built-in Exa backend | `web.backend: exa` in `~/.hermes/config.yaml`; just need `EXA_API_KEY` ported (PR #3648 Mar 2026). |
| `slack` plugin | Hermes' slack channel | Re-auth required. Workspace `slack-custom` skill still needed for advanced ops. |
| `telegram` plugin | Hermes' telegram channel | Re-pair required. |
| `browser` plugin | Hermes browser tools | Different impl, same role. |
| `mcporter` CLI bridge | Hermes native MCP support | Built-in. Config under `mcp_servers` key in `~/.hermes/config.yaml`. See "MCP in Hermes" below. |

### MCP in Hermes (native, no bridge needed)

Hermes has first-class MCP support. No `mcporter` bridge required — MCP servers are configured directly in `~/.hermes/config.yaml`:

```yaml
mcp_servers:
  # stdio transport
  filesystem:
    command: "npx"
    args: ["-y", "@modelcontextprotocol/server-filesystem", "/home/user/project"]
    env:
      SOME_API_KEY: "value"
    tools:
      include: [list_files, read_file]  # whitelist
      # OR exclude: [delete_file]       # blacklist
      resources: false  # disable resource utility tools
      prompts: false    # disable prompt utility tools

  # HTTP transport
  pocket_ai:
    url: "https://public.heypocketai.com/mcp"
    headers:
      Authorization: "Bearer pk_..."
    timeout: 180
    auth: oauth  # if server requires OAuth 2.1 with PKCE
    enabled: true
```

Reload after config changes: `/reload-mcp`. Tool names registered as `mcp_<server>_<tool>`. Per-server filtering (`tools.include`/`exclude`/`resources`/`prompts`) means we can lock down each server's tool surface independently — useful for security-sensitive servers.

References:
- [MCP guide](https://hermes-agent.nousresearch.com/docs/guides/use-mcp-with-hermes)
- [MCP config reference](https://hermes-agent.nousresearch.com/docs/reference/mcp-config-reference)
- Built-in skill: `skills/mcp/native-mcp/SKILL.md` in the Hermes repo

---

## Deferred decisions (KIV — keep in view)

Decisions parked because they require active work / verification / not strictly urgent. Revisit during or after the Hermes migration (#693).

### Pocket AI → official MCP
- **Action:** Add `https://public.heypocketai.com/mcp` to MCP config (post-Hermes: `mcp_servers.pocket_ai` in `~/.hermes/config.yaml`); archive workspace `pocket-ai-custom`.
- **Why:** Pocket ships official MCP server. Workspace REST wrapper becomes redundant.
- **Why deferred:** Not painful enough to act on tonight; cleanly handled at Hermes side.

### Roadrunner → official Beeper CLI
- **Action:** Write thin SKILL.md wrapping `beeper` (brew install `beeper/tap/cli`, binary `beeper`). The CLI emits a tool manifest via `beeper man --json`.
- **Why:** Beeper now ships an official CLI (`beeper/desktop-api-cli`, Stainless-generated). Roadrunner predates it and is community.
- **Why deferred:** Need to write the SKILL.md (no canonical one exists yet). Not urgent.

### Home Assistant → hybrid stack
- **Action:** (a) Install `homeassistant-ai/skills` from GitHub (338⭐, community-canonical best-practices) for automation authoring guidance. (b) Enable HA's official `mcp_server` integration on the HA side, configure Hermes MCP entry pointing at it for canonical control surface. (c) Keep workspace `home-assistant` as escape hatch for raw REST.
- **Why:** Workspace alone is thin REST. Official MCP gives entity-exposure ACL + OAuth. `homeassistant-ai/skills` gives authoring patterns.
- **Why deferred:** Multi-step (HA-side integration + Hermes config + skill clone). Tackle in a dedicated session.

### IBKR → borrow permission-gate pattern
- **Action:** Port the human-in-loop permission-gate pattern from ClawHub `ibkr-investing` (pending-trade file → LLM confirms before exec) into workspace `ibkr`.
- **Why:** Fat-finger protection for agent-driven trades.
- **Why deferred:** Pattern port, not a swap. Low urgency.

### Resend → ClawHub `resending-emails`
- **Action:** Switch workspace `resend-custom` to ClawHub `resending-emails` (wraps official `resend` CLI); keep `resend-custom` as REST fallback.
- **Why:** Wraps Resend's official CLI; covers inbound/webhooks/templates/topics/segments that REST scripts lack.
- **Why deferred:** Need to confirm `resend` CLI is installed on all relevant nodes first.

### frontend-design-3 → Anthropic official
- **Action:** Install `anthropics/skills/frontend-design` upstream; keep small overlay file for local tweaks.
- **Why:** Workspace skill is literally Anthropic's official with a "-3" suffix.
- **Why deferred:** Trivial to do anytime; not urgent.

### github → cli/cli or Hermes' 5
- **Action:** Decide between (a) `cli/cli/skills/gh` (GitHub CLI team official, PR #13244 Apr 2026) or (b) Hermes' 5 split github skills (`github-auth`, `github-code-review`, `github-issues`, `github-pr-workflow`, `github-repo-management`). Probably (b) post-Hermes.
- **Why deferred:** Wait for Hermes side to see what's there.

### Oura → supplement with `oura-data`
- **Action:** Install ClawHub `oura-data` (zqchris, broader endpoint coverage incl. SpO2/stress/VO2max/workouts) alongside workspace `oura-analytics`.
- **Why:** Workspace lacks those endpoints; `oura-data` fills the gap. No first-party Oura option exists.
- **Why deferred:** Low urgency.

### General: skills spring cleaning
- **Action:** Dedicated session post-Hermes-soak. Run invocation tracking (which skills did Carnie actually use in last 30/90 days), drop the dead ones.
- **Candidates for drop check:** `crypto-com-app` (one-time setup), `ibkr` (rare), `sixtyfour-skill` (rare), `pocket-ai-custom` (if MCP replaces), `frontend-design-3` (usage?).
- **Why deferred:** Needs telemetry. Better to do this after Hermes is stable.

---

## Architecture notes

- Plugins install to `~/.openclaw/extensions/` and `~/.openclaw/npm/node_modules/` which are **not** in the workspace git repo.
- Plugin config lives in `openclaw.json` which is also not in the workspace git repo.
- Workspace skills (`~/.openclaw/workspace/skills/`) ARE in the carnie-the-carnifex git repo.
- The `plugins.allow` array is a security allowlist — plugins not listed are blocked even if installed.
- For machine reproducibility: document plugin list + versions here, actual config migrates via #418 (1Password sync).

### Plugin vs Skill decision guide

Use a **plugin** when:
- You need to register new tools in the tool definition list
- You need to hook into system events (prompt build, agent end, etc.)
- You need to add a search/memory provider
- It's a system-level integration (messaging channels, auth providers)

Use a **skill** when:
- It's workflow instructions + scripts
- It can be expressed as "when X happens, do Y using existing tools"
- You want it version-controlled in the workspace git repo

### Plugin vs MCP server decision guide (post-Hermes)

Use a **plugin** when:
- It needs to hook into agent lifecycle (memory provider, prompt builder)
- It's a runtime extension that should live in the agent's own process

Use an **MCP server** when:
- It's a tool surface (CRUD on some API)
- It runs as a separate process (stdio or HTTP)
- You want per-server permission filtering (`tools.include/exclude/resources/prompts`)
- The vendor publishes an official MCP server (e.g. Pocket AI, HA `mcp_server`)
