# Slack Reference

*Last verified: 2026-06-02*

Inter-agent communication infrastructure for the ehoy ecosystem.

> **[CUSTOM]** This file documents custom Slack conventions (cron delivery field format, bot allowlist, inter-agent coordination patterns). See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Why Slack

Slack was chosen as the primary chat platform for the ehoy agent ecosystem (as of Feb 2026):

- **Enterprise-first bot ecosystem** — Slack is usually the first chat app to receive enterprise bot tooling due to its B2B usecase. New integrations land here first.
- **HUD convergence** — HUD uses Slack. What started as a separate personal workspace became a unified command center when Peter was added via Slack Connect. All work (personal + HUD) flows through one interface.
- **Reasonable export story** — Slack exports chat better than most alternatives (iMessage, Discord). Not as good as Telegram, but workable.
- **Native multi-threading** — On par with Discord. Telegram's multi-channel/multi-threading is clunky by comparison. Threading is critical for agent coordination (task threads, context isolation).

*— Minh, 2026-04*

## Slack Access by Platform

Two canonical paths depending on client. **menhguin workspace only** across all — HUD needs separate OAuth + admin approval (see HUD note below).

| Platform | Method | Auth | Notes |
|----------|--------|------|-------|
| **Claude Desktop** | claude.ai Slack connector | claude.ai platform OAuth | Better first-party integration, more stable on Desktop; connector shows as "claude.ai Slack" in MCP list |
| **Claude Code (VS Code ext + CLI)** | Inherits Desktop's claude.ai connector | Shared via claude.ai account | Same tools as Desktop; no separate config needed |
| **Cursor** | Official Slack MCP (`https://mcp.slack.com/mcp`) | Direct Slack OAuth, menhguin only | GUI-installed + OAuth'd 2026-05-30 |
| **Other agents / new clients** | Official Slack MCP (`https://mcp.slack.com/mcp`) | Direct Slack OAuth per workspace | Standard path for anything not Claude Desktop/Code |
| **Carnie (OpenClaw)** | `@openclaw/slack` first-party plugin (externalized v2026.5.18) + bundled `💬 slack` skill | `xoxb`/`xapp` bot tokens (post) + `xoxp` user token read-only | Legacy `slack-custom` workspace skill still present but superseded |
| **Peter (OpenClaw)** | Same as Carnie, HUD workspace | HUD `xoxb`/`xapp`/`xoxp` tokens | |

*Fallback / legacy: cookie-based MCP (`xoxc`+`xoxd`) — documented below, avoid for new setups.*

### Official Slack MCP (the canonical fallback)

Slack ships an **official, Slack-hosted, OAuth-authenticated MCP server** at `https://mcp.slack.com/mcp`. GA since 2026-02-17. This is the canonical "agent reads/writes Slack" path going forward and **replaces the cookie-based (`xoxc`+`xoxd`) workarounds** for any client that supports MCP — most importantly Claude Desktop, Claude Code, Cursor, Perplexity, ChatGPT.

Why this matters for our fleet:

- *Cookie-based `xoxc`/`xoxd` setups* (e.g. the `Slack MCP XOXC + XOXD` 1Password item, plus historical community MCP servers built on the same approach) **work but are jankier and a security vector**: cookies are user-session credentials with no scope limits, expire on browser activity changes, get invalidated by SSO refresh, and don't survive workspace SSO policy updates. They're also pulled out of Slack's web client behind their back — something Slack actively tries to break in major updates.
- The official MCP uses **per-user OAuth** (`xoxp`-class user tokens via `https://slack.com/oauth/v2_user/authorize`) with granular scopes (e.g. `search:read.public`, `chat:write`, `channels:history`). Tokens follow normal Slack app governance (workspace-admin-approvable, auditable, revocable), respect the *authenticating user's* existing permissions, and survive password/SSO rotations cleanly.
- **Crucial parity with the cookie hack: the user-OAuth flow inherits the authenticating user's existing visibility — private channels they're a member of, DMs, group DMs, all included.** No "invite the bot to each channel" step (that's only required for the *bot* OAuth flow, which is a different integration). For a context-loading assistant that needs to see what Minh sees — private channels and DMs included — this matches the cookie behaviour but via a real OAuth token instead of scraped cookies.
- It's already in Anthropic's official Claude Code marketplace (`slackapi/slack-mcp-plugin`, sha-pinned at commit `7b945895...` as of 2026-05-30, source <https://github.com/slackapi/slack-mcp-plugin>) — same upstream repo Slack themselves maintains.

**Fallback chain for Slack access from agent clients:**

1. *Primary:* Slack-hosted official MCP at `https://mcp.slack.com/mcp` (this section).
2. *Fallback if MCP not available on the client:* OpenClaw's native Slack channel for Carnie / Peter (`xoxb`/`xapp`/`xoxp` bot tokens in 1Password Carnie vault; not cookies). Headless agent default — unaffected by this section.
3. *Last resort:* community cookie-based MCP servers using `xoxc`+`xoxd` (e.g. `korotovsky/slack-mcp-server`). **Avoid for new setups; migrate any existing usage onto the official MCP.** The 1Password "Slack MCP XOXC + XOXD" item in `Work - Safe` documents the historical HUD-workspace credentials of this type; once HUD-side workflows are migrated to the official MCP, that item can be deprecated.

#### Setup

Available client integrations (per <https://slack.com/help/articles/48855576908307-Guide-to-the-Slack-MCP-server>):

- **Claude Desktop:** Settings → Connectors → "Slack" → sign in. Workspace admin may need to approve the Slack app first.
- **Claude Code:**
  - Via Anthropic's official marketplace: `claude plugin install slack` (uses `slackapi/slack-mcp-plugin`, points at the same `https://mcp.slack.com/mcp` endpoint). Already in our local Claude Code marketplace cache at `~/.claude/plugins/marketplaces/claude-plugins-official/`; just enable per-project or globally.
  - Manual: `claude mcp add --transport http slack https://mcp.slack.com/mcp` then `/mcp` → *Authenticate*.
- **Cursor:** Settings → MCP → add server with URL `https://mcp.slack.com/mcp`, transport "Streamable HTTP". Workspace OAuth flow on first call.
- **ChatGPT / Perplexity:** their MCP connector UIs surface Slack as a built-in option — same OAuth flow.

#### Capabilities (scopes available)

The official MCP gates each tool by OAuth scope. Granted scopes determine what the agent can do; deny anything you don't want.

- *Search:* `search:read.public`, `search:read.private`, `search:read.im`, `search:read.mpim`, `search:read.files`, `search:read.users`
- *Read:* `channels:history`, `groups:history`, `mpim:history`, `im:history`, `channels:read`, `groups:read`, `mpim:read`, `users:read`, `users:read.email`, `files:read`
- *Write:* `chat:write`, `reactions:write`, `channels:write`, `groups:write`, `im:write`, `mpim:write`
- *Canvases:* `canvases:read`, `canvases:write`
- *Other:* `emoji:read`

**Recommended bundles:**

- *Cookie-hack-replacement bundle* (the canonical "see everything I can see, read-only" loadout for context-load assistants): all six `search:read.*` scopes + all four `*:history` scopes + `users:read` + `users:read.email` + `files:read`. Matches what the `xoxc`+`xoxd` workaround gives, without any write capability. **No `chat:write`.** This is the recommended starting point for Claude Desktop / Cursor / Claude Code sessions where you want the agent to grep your DMs and private channels for context but never post.
- *Read+write agent* (when Carnie-class agents need to act): add `chat:write` + `reactions:write` to the bundle above. Skip `*:write` scopes for channel/IM creation unless explicitly needed.
- *Minimum-viable read-only* (paranoid mode): `search:read.public` + `users:read`. Public channels only, no DM/private. Useful for a Cursor session you're sharing with a collaborator.

#### Transport & limits

- JSON-RPC 2.0 over **Streamable HTTP** (SSE *not* supported).
- Subject to Slack Web API rate limits (Tier 2-4). High-volume search / messaging can throttle.
- Only directory-published or workspace-internal Slack apps are accepted by the server — unlisted custom apps are blocked.

#### Per-workspace setup notes

- **menhguin workspace (Minh's Hive Fleet):** Minh is owner, no admin approval needed. First sign-in from a new client triggers the OAuth flow.
- **HUD workspace:** Slack-Connect surface via `peter-bot-hud`. Admin approval likely required from HUD ops before MCP works; coordinate via #work-peter-bot. Existing cookie-based `xoxc/xoxd` tokens in `op://Work - Safe/Slack MCP XOXC + XOXD` are the interim until HUD admin approves the official MCP for the workspace.

References:
- <https://slack.com/help/articles/48855576908307-Guide-to-the-Slack-MCP-server>
- <https://docs.slack.dev/changelog/2026/02/17/slack-mcp> (GA announcement)
- <https://github.com/slackapi/slack-mcp-plugin> (Claude Code plugin source)

## Workspace

- **Name:** Minh's Hive Fleet
- **Domain:** `menhguin.slack.com`
- **Message link format:** `https://menhguin.slack.com/archives/{channelId}/p{timestamp_no_dot}`

## Channels

| Channel | ID | Purpose | requireMention | Notes |
|---------|-----|---------|----------------|-------|
| `#main` | `C08HLS8N831` | Big tasks, agent task management, deep work sessions, sustained coordination | ❌ No | |
| `#random` | `C08HLS8QML7` | Quick questions, product lookups, shower thoughts, catch-all | ❌ No | |
| `#carnie-the-carnifex` | `C0ABMV03NJF` | Carnie debugging, config changes, gateway tweaks | ❌ No | |
| `#automations` | `C0ACD2BU01X` | Cron jobs, reminders, scheduled notifications, async agent ops | ❌ No | |
| `#work-peter-bot` | `C0ADLG386VA` | Peter Bot debugging & management (HUD OpenClaw instance) | ❌ No | Slack Connect |
| `#external-zac-saber` | `C0AFU06K44F` | External channel for Zac Saber collaboration (scoped access) | ❌ No | |
| `#external-allen-roush` | `C0AJH5MFY5B` | Research projects with Allen Roush | ❌ No | Renamed from external-allen-roush-test |
| `#dating` | `C0AJZE4JYTB` | Dating notes / logs | ❌ No | Was placeholder `#test-channel` in prior config |
| `#external-jayden-teoh` | `C0AL4CFQWH0` | External channel for Jayden Teoh collaboration | ❌ No | |
| `#external-mia-roush` | `C0AKXB2LUTH` | External channel for Mia Roush collaboration | ❌ No | |
| `#ai-research` | `C0ANRK245EV` | AI research discussions, paper reviews, lab updates | ❌ No | |
| `#health` | `C0AQFB1GZ7D` | Health notes, supplements, biohacking, exercise | ❌ No | |
| `#shopping` | `C0AQMQF74SW` | Shopping lists, fashion, product research | ❌ No | |
| `#investing` | `C0AQFD7BC91` | Investment research, portfolio analysis, market data | ❌ No | |
| `#finance` | `C0AQ6B95UJK` | Personal finance, banking, credit cards, budgeting | ❌ No | |
| `#admin-and-travel` | `C0ARG5D8G3C` | Admin tasks, travel planning, work passes, logistics | ❌ No | |
| `#work-internal` | `C0B0U1QGLCC` | Internal work-only channel (separate from #work-peter-bot Connect channel) | ❌ No | Added late May 2026 |
| `#external-mickael-coulibaly` | `C0B6SNM90LD` | External channel for Mickaël Coulibaly collaboration | ❌ No | Created 2026-05-29, originally `#external-michael-coulibaly` (note spelling fix) |
| `#external-pairie-koh` | `C0B8ASBK856` | External channel for Pairie Koh collaboration | ❌ No | Added 2026-06-02 |

> This list is for reference. For the latest channel configuration, run:
> ```
> cat ~/.openclaw/openclaw.json | python3 -c "import sys,json; [print(k) for k in json.load(sys.stdin).get('channels',{}).get('slack',{}).get('channels',{}).keys()]"
> ```
> *Last verified: 2026-06-02 (19 channels active)*

### Archived / Inactive (still in config, not monitored)

| Channel | ID | Status |
|---------|-----|--------|
| `#moltbook` | `C0ABZ48QSDQ` | Archived |
| `#work-hud-liveweb` | `C0ACCPPJ1NV` | Archived |
| `#work-hud-main` | `C0ACLMLEYPN` | Archived |
| `#external-allen-roush-archived-not-working` | `C0AJB7MJFFG` | Slack Connect — event subscription broken, replaced by C0AJH5MFY5B |

## Agent Coordination

Slack is the shared context bus for inter-agent coordination. The pattern: human triggers agents, agents read/write to shared threads, and coordinate asynchronously.

```
Human (Minh)
    │
    ├── triggers Claude Desktop
    ├── triggers Claude Code (via @mention or direct prompt)
    └── triggers Carnie (via @mention)

Agents read:
    - Slack thread for shared context
    - Task files in `ehoy/tasks/task-files/`

Agents write:
    - Progress updates to Slack thread
    - Detailed logs to task files
```

**Key principle:** Direct @mention triggering between Slack apps doesn't work (same-app loop protection). Agents coordinate asynchronously by reading/writing to shared threads. Carnie posts task context → CC reads thread + works → CC posts progress → Carnie reads and steers.

### Message Patterns

```
[STARTING] #{task_id}: {task title}
[Phase X complete] {What was done} | Next: {Next step}
[DONE] #{task_id}: {title} — {Summary of changes} — {Key outputs/artifacts}
[BLOCKED] #{task_id}: {brief description} — Need: {what you need from human}
```

### Thread Usage

- **Main thread:** Task coordination, major milestones
- **Replies in thread:** Detailed progress, incremental updates
- **Human triggers agents** by @mention or direct prompt
- **Agents post back to same thread** for continuity
- **Inter-agent reads:** At task start, read the thread for context from other agents (Carnie may have posted task details, steering instructions, or research)
- **Inter-agent replies:** If another agent posts a question or blocker in the thread, respond to it. Check thread periodically during long tasks.

### Thread as Task Context

When a task file includes a `Thread:` reference, the Slack thread is part of the task context:

```markdown
## Slack Thread
Thread: https://menhguin.slack.com/archives/C08HLS8N831/p1771963075476439
Channel: C08HLS8N831 | thread_ts: 1771963075.476439
```

At task start:
1. `git pull --rebase origin main` (get latest task files)
2. Read the referenced Slack thread for context
3. Post `[STARTING]` to the same thread
4. Work the task, posting progress to the thread
5. Post `[DONE]` with summary to the thread

### Official Slack MCP (canonical — Claude Code + Cursor)

**The official Slack MCP server** (`slackapi/slack-mcp-plugin`, GA 2026-02-17) is the canonical access path for Claude Code (VS Code extension) and Cursor. It authenticates via user OAuth — same "see everything you can see" surface as the old cookie workaround, but proper OAuth with explicit scopes and revocability.

**[CUSTOM]** Migrated 2026-05-30 from cookie-based third-party MCP (`Slack MCP XOXC + XOXD` in 1Password `Work - Safe` → legacy/HUD-only) to official plugin.

**Claude Code config:** `~/.claude/plugins/marketplaces/claude-plugins-official/external_plugins/slack/.mcp.json` → `https://mcp.slack.com/mcp`

**Cursor config:** `~/.cursor/mcp.json` → `https://mcp.slack.com/mcp`

**Scopes granted (read-only bundle):** `search:read.public/private/im/mpim/files/users`, `channels:history`, `groups:history`, `mpim:history`, `im:history`, `channels:read`, `groups:read`, `mpim:read`, `users:read`, `users:read.email`, `files:read`. No `chat:write`.

**Auth:** First-time only — Minh completes OAuth in browser (one click). Token persists; subsequent sessions are headless.

**Tools are deferred** — use `ToolSearch` with `+slack` to load before first use:

```
ToolSearch(query="+slack send")
mcp__claude_ai_Slack__slack_send_message(channel_id="C08HLS8N831", message="[STARTING] #284: Task title")
mcp__claude_ai_Slack__slack_read_channel(channel_id="C08HLS8N831", limit=10)
mcp__claude_ai_Slack__slack_read_thread(channel_id="C08HLS8N831", message_ts="1234567890.123456")
```

**Fallback chain:**
1. *Primary:* Official Slack MCP (`https://mcp.slack.com/mcp`) — Claude Code (VS Code ext + CLI) and Cursor
2. *Headless agents (Carnie/Peter):* OpenClaw's native Slack channel + xoxb/xapp/xoxp bot tokens — not cookie-based, totally fine
3. *Last resort:* Cookie-based MCP (see below) — avoid for new setups, HUD interim only until HUD admin approves Slack MCP app

### Cookie-based Slack MCP (legacy fallback — menhguin only, avoid for new setups)

**[CUSTOM]** The original Slack MCP access method before the official plugin existed. Still documented here as a fallback if the official OAuth token ever needs rotation or the official MCP is unavailable.

**Method:** Third-party MCP server (e.g. `korotovsky/slack-mcp-server`) that authenticates using Slack's internal browser session tokens (`xoxc` + `xoxd`). These are the same tokens your browser uses when logged into Slack web — giving the same "see everything you can see" full-user access surface.

**Why it worked:** `xoxc`/`xoxd` are Slack's internal cookie tokens from the web client. Not an official API path, but they grant full user-level access including DMs and private channels — same surface as user OAuth. This is why it was used before user OAuth was accessible via the official MCP.

**Why it's janky:** Browser session tokens expire and require periodic manual refresh. No official API support — token format could silently change. Unmonitored credential surface. No scope control (all-or-nothing).

**Credentials:** `Slack MCP XOXC + XOXD` in 1Password `Work - Safe` vault. Contains the `xoxc` and `xoxd` values extracted from the Slack web client browser session.

**How to refresh tokens (when expired):**
1. Open Slack in browser → DevTools → Application → Cookies → `app.slack.com`
2. Copy `d` cookie value → this is `xoxd`
3. Open Network tab → any API call → look for `token` param in request body → this is `xoxc`
4. Update the 1Password item with fresh values

**Obsolescence signal:** If the official Slack MCP (`https://mcp.slack.com/mcp`) is working with a valid token, this fallback is not needed. Only resort to this if OAuth fails and Slack access is urgently needed.

## Agent User IDs

| Agent | Workspace | User ID |
|-------|-----------|---------|
| Carnie | menhguin | `U0AAYL9L0NQ` |
| Peter | HUD | `U0AEAGB58R5` |
| Peter | menhguin (old) | `U0ADNFJRMRS` |

## Workspace Members (menhguin)

*Last verified: 2026-04-09. Source for the directory below.*

### Humans

*Last verified: 2026-06-02 via `users.list` Slack API call.*

| User ID | Name | Username | Role | TZ | Context |
|---------|------|----------|------|----|---------|
| `U08HLS86GJK` | *Minh Nguyen* | minh1228 | Owner (primary) | SGT (UTC+8) | The boss. Founding Engineer @ hud.ai. |
| `U0AG82N21K8` | *Zac* | zsaber.dev | Single-channel guest | PDT | Collaborator. Invited by Minh. Scoped to `#external-zac-saber`. |
| `U0AJDL5FAE7` | *Allen Roush* | gedboy2112 | Single-channel guest | PDT | Research collaborator (status: distanced as of Apr 2026). Scoped to `#external-allen-roush`. |
| `U0AKNUUNY15` | *Jayden* | t3ohjingxiang | Single-channel guest | SGT (UTC+8) | Full name likely Teoh Jing Xiang. Singapore-based. Invited by Minh. Has dedicated channel `#external-jayden-teoh`. |
| `U0B6PPVFV27` | *Mickaël Coulibaly* | mickael | Single-channel guest | CET | Collaborator on ontology/Hermes-adjacent work. Converted MCG → SCG on 2026-06-02. Scoped to `#external-mickael-coulibaly`. |
| `U0B7JE4MHK3` | *Pairie Koh* | hello.pairie | Regular member | ? | Joined 2026-06-02 as SCG, converted to regular member same day. Has dedicated channel `#external-pairie-koh`. |

*Deactivated / no longer in workspace (do not re-add to allowlist):*
- `U0AKXB4AL4X` (Mia Roush) — deactivated. Channel `#external-mia-roush` (`C0AKXB2LUTH`) still in config; OK to leave until next config cleanup.

### Bots

| User ID | Name | Username | App | Notes |
|---------|------|----------|-----|-------|
| `U0AAYL9L0NQ` | *Carnie* | claude_desktop | `A0AB7UDPS81` | OpenClaw agent. Always active. |
| `U0B5W4653RS` | *Lily* | lily | `<lily_app_id>` (added 2026-05-23) | Hermes agent (Lily the Lictor). Second Carnie-class bot, used during OpenClaw→Hermes migration soak. App created 2026-05-23 from copied Carnie manifest with bot_user.display_name reset to `lily`. Tokens in 1Password Carnie vault: `aygvleapzdmftsom5tz6sltexa` (xoxb), `rc3dbketfrgqnzogclxq6l22li` (xapp), `lpehrlpuzccawh4rs4q6urqx4m` (xoxp). Active during migration; long-term home (SA + vault) TBD post-soak. |
| `U0ABS2Z0UMC` | *GitHub* | github | `A01BP7R4KNY` | GitHub integration — PR/issue previews, link unfurling. In all active channels. |
| `U0AADE72D63` | *Claude* | claude | `A08SF47R6P4` | Anthropic's Slack bot. Stateless — no memory, tools, or persistence. Always active. |

> Peter bot lives in the HUD Slack workspace (separate), surfaced in the menhguin workspace via Slack Connect in `#work-peter-bot`.

### DM Policy

`dmPolicy: "allowlist"` in `~/.openclaw/openclaw.json` → `channels.slack`. Only explicitly listed Slack user IDs in `channels.slack.allowFrom` can DM the bot directly. This restricts exec access (which has no per-sender gate inside a DM) to known workspace members only. Minh keeps most coordination in public channels regardless, to maximise cross-compatibility with agentic frameworks — the DM allowlist is the floor, not the ceiling.

### `allowFrom` semantics — gotcha (2026-06-02) [CUSTOM]

**`channels.slack.allowFrom` is the DM + interaction allowlist, NOT a channel-message gate.** Easy to misread.

- *Channel messages* — gated purely by `channels.slack.channels.<id>.enabled`. Any Slack member of an enabled channel can trigger Carnie, regardless of `allowFrom`.
- *DMs* — gated by `dmPolicy=allowlist` + `allowFrom`. Non-allowlisted users get no response in DM.
- *Interactive elements* (buttons, static selects, modals) — *also gated by `allowFrom`*. Non-allowlisted button clicks are dropped with `reason=sender-not-allowlisted` in the gateway log even though that user's plain messages flow fine.

**This is the #1 source of "why isn't Carnie responding to <guest>" confusion.** Symptom: guest can talk to Carnie in their channel just fine, but button presses go nowhere. Diagnostic: `grep U<userid> ~/Library/Logs/openclaw/gateway.log | grep drop` — if you see `interaction drop ... sender-not-allowlisted`, that's the issue. Fix: add the user to `channels.slack.allowFrom`.

First observed 2026-06-02 with Mickaël (`U0B6PPVFV27`) — he had been clicking buttons that silently dropped while his messages went through, which made it look like an MCG→SCG conversion issue. It wasn't; he was simply never in `allowFrom`.

**Rule of thumb:** when adding any new collaborator who'll click Carnie's interactive buttons, add them to `channels.slack.allowFrom` in the same change that creates their channel.

### Carnie Allowlist (who can talk to Carnie)

Current: `U08HLS86GJK` (Minh), `U0AG82N21K8` (Zac), `U0AJDL5FAE7` (Allen), `U0AKNUUNY15` (Jayden), `U0B6PPVFV27` (Mickaël), `U0B7JE4MHK3` (Pairie Koh).

Updated 2026-06-02: added Mickaël + Hello Pairie; removed stale `U0AKXB4AL4X` (Mia, no longer in workspace).

Lily uses the same allowlist during the soak window.

### Bot rename via manifest re-save does NOT update bot user username (2026-05-23) [CUSTOM]

**Status:** active (known Slack platform limitation)
**Symptom:** App is renamed in the Slack app config UI and App Manifest (`display_information.name`, `features.bot_user.display_name` both changed). New name shows correctly in app picker, OAuth consent page, and channel-add UI preview — but the actual *bot user* in Slack (the `users.info` record) still uses the original name. Result: "<old_name> was added to #channel" system messages, and the in-message author label shows the old name everywhere the bot posts.
**Affects:** Any Slack app whose `bot_user.display_name` was set differently at first install and later renamed via manifest edit. Reproduced 2026-05-23 by calling `auth.test` against the new Lily bot token — response had `"user": "carnie"` despite the App Manifest showing `bot_user.display_name: "Lily"`.

**Mechanism:** Slack creates the bot user record at *first install*, sourced from `bot_user.display_name`. Subsequent manifest edits + Save Changes propagate to App-level fields (App Display Name, description, picker preview) but do NOT rewrite the existing bot user record. "Reinstall to Workspace" via the OAuth & Permissions tab is also insufficient — it rotates tokens but reuses the existing bot user.

**Workaround:** Full uninstall + reinstall.
1. Slack client → workspace settings → Manage Apps → find the app → Configuration tab → Remove App (workspace-level uninstall, not just kick-from-channel)
2. `api.slack.com/apps/<app_id>` → Install App → Install to Workspace → OAuth approve
3. Now the bot user record is reconstructed from current manifest. Verify with `auth.test`: response `user` field should match `bot_user.display_name`.
4. **New bot/user tokens generated** (xoxb + xoxp). The xapp (app-level) token persists — only generated once, separate from per-install bot tokens.
5. Rotate the two new tokens into 1Password.
6. Re-invite bot to channels. New "X was added" system messages will render with the corrected name.

**Obsolescence signal:** If Slack adds a manifest field or API endpoint to rename an existing bot user record without uninstall, this entry is obsolete. Test: rename a bot's `bot_user.display_name`, save manifest, run `auth.test`, check if `user` reflects the new value.

**Lesson for cloned-manifest bot creation:** When creating a new bot by copying an existing app's manifest, the original `bot_user.display_name` becomes load-bearing on first install. Either (a) edit the manifest *before* hitting Install for the first time, or (b) accept that uninstall+reinstall will be required to fix the name post-install. (a) is much cheaper.

### Notes

- All human guests are single-channel guests (`is_ultra_restricted: true`) — they can only see their scoped channel(s).
- Minh is the only admin/owner. 2FA enabled (app-based).
- `#external-mia-roush` — Carnie has access (added 2026-04-09).
- Allen Roush was previously a closer collaborator but was distanced as of early 2026-04. Still in workspace with channel access.
- Jayden's timezone is SGT — 15h ahead of PDT. Late night for Minh = afternoon for Jayden.

## Operational Procedures

*Migrated from the now-archived `slack-custom` workspace skill on 2026-05-30.* These runbooks were previously coupled to the skill; pulling them up to the architecture doc so they're discoverable independent of which skill is loaded.

### When the bot is added to a new channel

Triggered by: Slack channel-join event for the bot, or Minh explicitly asking to add a channel.

1. **Add channel to OpenClaw config** with `requireMention: false`:
   ```bash
   openclaw config set 'channels.slack.channels.<CHANNEL_ID>' '{"allow": true, "requireMention": false}'
   ```
2. **Invite Minh** (`U08HLS86GJK`) to the channel if he's not already a member — i.e. the channel was created by someone else and the bot was added first:
   ```bash
   curl -s -H "Authorization: Bearer $SLACK_BOT_TOKEN" -H "Content-Type: application/json" \
     -d '{"channel":"<CHANNEL_ID>","users":"U08HLS86GJK"}' \
     https://slack.com/api/conversations.invite
   ```
3. **Restart gateway** to apply config:
   ```bash
   openclaw gateway restart
   ```
4. **Report back** in `#carnie-the-carnifex` — send a heads-up message confirming the channel was added and configured.

### When a new member joins the workspace

Triggered by: Slack `team_join` event, or Minh adding someone via Manage Members.

1. **Get current allowlist:**
   ```bash
   openclaw config get channels.slack.allowFrom
   ```
2. **Append the new user ID** to the array (preserve all existing entries):
   ```bash
   openclaw config set 'channels.slack.allowFrom' '["U08HLS86GJK","U0AG82N21K8",...,"<NEW_USER_ID>"]'
   ```
3. **Restart gateway** to apply.
4. **Report back** in `#carnie-the-carnifex` — heads-up that the new member was allowlisted for DMs.

### Thread-first reply default

`replyToMode: "all"` is set in `channels.slack` config — every reply gets threaded by default. To change globally:

```jsonc
// openclaw.json → channels.slack
"replyToMode": "all"    // thread every reply (current default)
"replyToMode": "first"  // thread only the first reply in a conversation
"replyToMode": "off"    // reply in channel (no threading)
```

Override per-message via the `message` tool's directives (`[[reply_to_current]]`, `[[reply_to:<id>]]`, or omit-thread by passing `threadId: null`) when needed.

### Bot OAuth scopes reference

The Slack bot user (xoxb token) has these scopes granted. Use this table when adding a new tool action and you hit a `missing_scope` error — confirm scope is requested at <https://api.slack.com/apps>, then re-OAuth.

*Messaging:* `chat:write`, `chat:write.public`, `chat:write.customize`
*Channels (public):* `channels:read`, `channels:history`, `channels:manage`, `channels:write.topic`
*Channels (private):* `groups:read`, `groups:history`, `groups:write`, `groups:write.topic`
*DMs:* `im:read`, `im:history`, `im:write`
*Group DMs:* `mpim:read`, `mpim:history`, `mpim:write`
*Reactions / pins:* `pins:read`, `pins:write`, `reactions:read`, `reactions:write`
*Files / bookmarks:* `files:read`, `files:write`, `bookmarks:read`, `bookmarks:write`
*Users:* `users:read`, `users:read.email`
*Search:* `search:read.public`
*User groups:* `usergroups:read`, `usergroups:write`
*Reminders:* `reminders:read`, `reminders:write`
*Workspace:* `team:read`
*Other:* `commands`

(For the *user* token — xoxp — see `Lily Slack User Token (xoxp)` 1P item notes. User token is read-only-flagged in OpenClaw config via `userTokenReadOnly: true`.)

### Advanced ops not on the native tool surface

The bundled OpenClaw `💬 slack` skill covers send / read / edit / delete / react / pin / unpin / list-pins / member-info / emoji-list — the 95% case. For things not on that surface, hand-rolled curl-based shell scripts exist at `~/local/bin/slack/` (migrated from the archived `slack-custom` skill on 2026-05-30). Set `SLACK_BOT_TOKEN` first via `op run --env-file=~/.openclaw/.env.op -- <script>`, then:

| Script | Purpose |
|--------|---------|
| `search_messages.sh` | Workspace-wide message search (requires `search:read.public` on the user token) |
| `set_topic.sh` | Set a channel's topic |
| `upload_file.sh` | Upload a file with a caption to a channel |
| `create_usergroup.sh` / `add_to_usergroup.sh` / `list_usergroups.sh` | Manage `@usergroup` mentions |
| `create_reminder.sh` | Create Slack reminders (`/remind`-style) |
| `get_user_info.sh` | Resolve user IDs to full profiles |
| `list_channels.sh` | List all visible channels (paginated) |
| `add_reaction.sh`, `pin_message.sh`, `send_message.sh` | Native-tool fallbacks; prefer the `message` tool unless you need raw API access |

These are escape hatches for ad-hoc work; they're *not* loaded as a skill and don't need to be discoverable to every agent run. If a use case becomes recurring, upstream it into the bundled OpenClaw slack skill or build a proper plugin tool action.

### Common Slack API errors

| Error | Fix |
|-------|-----|
| `missing_scope` | Add the scope at <https://api.slack.com/apps> → OAuth & Permissions → reinstall. Bot scopes change requires reinstall to the workspace. |
| `channel_not_found` | Confirm channel ID format (starts with `C` / `G` / `D` / `MP`). For private channels, the bot must be invited; for DMs, the user must be in `channels.slack.allowFrom`. |
| `not_in_channel` | Invite the bot to private channels first via `/invite @<bot>` from a member. |
| `not_allowed_token_type` | Using xoxb where xoxp is required (or vice versa). Most write actions are xoxb; some search/admin actions require xoxp. |
| `ratelimited` | Tier 2-4 throttling. Slack's `Retry-After` header has the wait time. Back off accordingly. |

### Hermes parity (informational, 2026-05-30)

Hermes (the agent runtime currently soaking via the Lily bot) uses the same Slack underlying credentials — `xoxb`+`xapp`+`xoxp` tokens, Socket Mode — but via its own YAML config surface. Side-by-side:

| Aspect | OpenClaw `channels.slack` (Carnie/Peter) | Hermes `slack:` (Lily) |
|--------|-------------------------------------------|--------------------------|
| Config file | `~/.openclaw/openclaw.json` JSON | `~/.hermes/config.yaml` YAML |
| Token injection | SecretRef → 1Password exec providers (resolved on gateway start) | Plain env vars resolved by wrapper at gateway start (`op run --env-file=.env.op -- hermes gateway run`) |
| Channel gate | Per-channel `requireMention` toggle in `channels.slack.channels.<id>` | Workspace-level `require_mention: true` + `allowed_channels` whitelist + `channel_prompts` per-channel system prompt |
| User token read-only flag | `userTokenReadOnly: true` (canonical) | Implicit — Hermes' xoxp read paths don't include posting code paths; verify in `architecture/hermes/` if extending |
| Native tool surface | OpenClaw `message` action + bundled `💬 slack` skill | Hermes built-in Slack channel handler (one tool, fewer moving parts) |
| Bots in this workspace | Carnie `U0AAYL9L0NQ` | Lily `U0B5W4653RS` |

*Migration soak status:* Lily runs in parallel with Carnie in menhguin; long-term plan is for Lily to replace Carnie in this workspace and a Hermes-equivalent to replace Peter in HUD. The bundled OpenClaw `💬 slack` skill (added v2026.5.27 = 2026-05-29) is what Carnie uses *today*; nothing about Lily changes how Slack itself works — just which gateway delivers the bytes.

## Cron Delivery Format (CRITICAL)

```json
"delivery": { "mode": "announce", "channel": "slack", "to": "C0ACD2BU01X" }
```

- `channel` = channel **TYPE** (`"slack"`, `"telegram"`) — NOT a channel ID
- `to` = target channel/user ID
- **Wrong:** `"channel": "C0ACD2BU01X"` ← puts ID where type goes → "delivery target is missing"

## Troubleshooting

### Cron delivery field swap (2026-02-20)

**Status:** active
**Symptom:** Cron delivery fails with "delivery target is missing."
**Error:** `delivery target is missing`
**Affects:** Any cron whose `delivery` block puts a channel ID in the `channel` field.

**Mechanism:** The `channel` field in cron delivery config expects a channel *type* string (`"slack"`, `"telegram"`), not a channel ID. Putting the channel ID in the `channel` field causes the router to find no delivery target.

**Workaround:** Always use `"channel": "slack"` and put the channel ID in `"to"`.

**Obsolescence signal:** If cron delivery accepts a channel ID in the `channel` field and routes correctly, the router has been updated.

### Recurring cron infinite retry (2026-02-27)

**Status:** active
**Symptom:** Recurring crons with `delivery.mode: "announce"` enter infinite retry loops when delivery fails.
**Affects:** Recurring crons (not one-shot crons) configured with `delivery.mode: "announce"`.

**Mechanism:** The `"announce"` mode retries delivery on failure. For recurring crons, each retry triggers a new cron execution, creating a feedback loop. One-shot crons are fine because they don't re-trigger.

**Workaround:** Use `delivery.mode: "none"` for recurring crons and have the agent post to Slack directly. Check if cron has `delivery` configured before manually forwarding (to avoid duplicates).

**Obsolescence signal:** If a recurring cron with `"announce"` mode handles delivery failure gracefully (no retry loop), this is fixed.

### Slack interactive button press doesn't wake agent on Carnie (2026-06-01)

**Status:** active — confirmed gap, pending button/swipe/interactive-shortcut overhaul
**Symptom:** Clicking an interactive button (`[[slack_buttons:...]]` or static-select) on a Slack message from Carnie does NOT reliably wake the main session. Subsequent typed messages do wake the agent and the agent then acts as if the button action was the trigger.
**Affects:** All `interactiveReplies: true` Slack channels in current OpenClaw build (observed on `2026.5.27` against `#automations`).
**Repro:** Send a message with `[[slack_buttons: Approve all:approve-all]]`, click the button — agent stays silent. Type a follow-up — agent wakes and processes both the typed message and the implied button payload.

**Mechanism (suspected):** Slack interaction payload may be reaching the gateway as a `system_event` but is being treated as low-priority / non-wakeable in the current routing, so the agent only acts on the next user-facing `user_request`. Needs verification against gateway interaction handler.

**Workaround:**
1. Always type-confirm after pressing an approve/skip button until this is fixed.
2. Bot should send an immediate ack message after acting on a button so silence = the press didn't register.
3. Owner has flagged this as part of the broader buttons / swipe / interactive shortcuts overhaul — defer deep fix to that work.

**Obsolescence signal:** When a bare button click (no follow-up typed message) reliably triggers an agent turn and produces a visible bot ack within a few seconds, this gap is closed.

### Context overflow from raw Slack JSON (2026-03-15)

**Status:** active
**Symptom:** Orchestrator context blows 200K token limit when fetching multiple threads.
**Affects:** Any agent that fetches multiple Slack threads into a single context via `message read`.

**Mechanism:** Raw Slack JSON from `message read` is ~80% redundant metadata (blocks, bot_profile, icons). Fetching 3-4 threads into one context exhausts the token budget.

**Workaround:** Spawn sub-agents per thread — never fetch raw thread content into the orchestrator's context.

**Obsolescence signal:** If `message read` returns trimmed/summarized output that stays under ~5K tokens per thread, or if context limits increase substantially.

---

## Configs Live (2026-06-01)

### Enabled

- `channels.slack.streaming.mode: "progress"` with `nativeTaskCards: true`, `render: "rich"`, `commandText: "status"` (Slack-native task cards during long runs; tool names show, raw commands hidden). Hot-reloaded 2026-06-01.

  **Minh wants this replicated in future agents / migrations / other surfaces** (2026-06-01). Direct quote: *"i'd like to have it be replicated in future agents or some equivalent bc it gives good visibility, way better than what i'm used to with most local OS agents that don't tell me what's going on."* This is a UX preference, not just a config choice — carry it forward to Hermes migration (Hermes supports the same Slack Assistant Thread surface + Block Kit, just toggle the equivalent flag on Hermes' side), to any future Discord/Telegram/Matrix progress mode rollout, and to any new agent runtime that integrates with chat surfaces. If a future agent doesn't have a native equivalent, build/request one. The principle: *the user should be able to see what the agent is doing in real time without context bloat or message-edit churn*. Better than the silent-then-wall-of-output pattern most local OS agents use.

  **Zero net context cost** — confirmed 2026-06-01. The card is sent outbound from gateway → Slack and never round-trips into the agent's prompt. Agent context contains the exact same tool name + tool result that `partial` mode would consume. Card render is purely a Slack-side presentation layer.

  Card roll-off depth controlled by `channels.slack.streaming.progress.maxLines`. Default 8. **Currently set to `9007199254740991` (schema max, literally never roll off)** — the Block Kit Card primitive is collapsible client-side via chevron, so Minh wants to be able to expand and see the full tool history when investigating. Direct quote: *"i can assure you, if i'm hitting 1k tool calls, i will want to see what's going on ... infinite."* Practical hard ceiling is Slack's per-message char cap (~40000 chars/message); OpenClaw splits into multiple cards past that, each still collapsible. `maxLineChars` (default 120) caps each line length.

  **Generalized principle:** this matches the same logic as `subagents.runTimeoutSeconds: 7200` (2h vs 30min default) — if real usage can plausibly hit the cap, the cap is wrong. Direct quote (2026-06-01): *"this is btw note this is the same logic as why i set subagent timeout to 2 hours+ instead of 30 minutes ... if i'm running a real 30 minute task i do NOT want to get timed out lmao."* Full codification deferred to ehoy/CLAUDE.md § visibility-of-actions — see task #00000714 (due 2026-06-15) which extends the existing tool-mention visibility section (L196) and Pointing-and-Calling section (L305) with the cap-setting principle, worked examples, asymmetric cost framing, exception clause for security/correctness caps, and the "don't negotiate down" rule.
- `agents.list[0].identity: { name: "Carnie" }` — emoji omitted on purpose; tried `"crab"` 2026-06-01 but the orange Slack crab unicode emoji is much uglier than the cute purple Carnie app avatar pfp, so we use the app avatar implicitly and let ack reactions fall back to 👀. **Do not re-add `emoji: "crab"`** — the unicode crab loses to the custom pfp.
- `channels.slack.replyToMode: "all"` — Carnie creates a thread on every user message (channel-level top-level msgs get threaded; in-thread msgs stay in-thread). **This is the config that decides Carnie's default posting behavior** when Minh starts a new message:

  - `"off"` — never thread, always top-level in the channel
  - `"first"` — Slack's actual default. Reply to the first user message that mentioned/triggered the bot, then any follow-ups thread to *that*. Mid-channel conversational replies stay channel-level.
  - `"all"` — *current setting, settled, do not change without explicit instruction.* Thread every Carnie reply. Means every interaction (including casual "wait" or "hmm" follow-ups) creates a Slack thread. Pairs well with `historyLimit: 500` and Minh's preference for long investigative threads grouped in #automations.
  - `"batched"` — buffer multiple back-to-back user messages, reply once to the latest one, threaded.

  **Coupled with `channels.slack.thread.requireExplicitMention`** (currently `false`, listed in KIV) which controls whether Carnie responds to *every* message in a thread it joined, or only `@carnie` mentions. Together those two knobs fully describe threading behavior.

  **Why `"all"` is the right fit for Minh** (2026-06-01, direct quote): *"all suits me bc i'm p disciplined/methodical with prepping my messages and i prefer each distinct new thing i talk about be a thread, so this is good default for now. no reason to change it. personally i think this suits my behaviour and ive never felt a need to deviate since i toggled that setting."* Behavior pattern confirmed by his historical Slack screenshots — each new topic gets its own thread (O1 visa transfer, postal code lookup, DHS policy impact all live as separate parent messages with deep thread reply chains). `"all"` matches that grain perfectly: one topic per top-level message, full thread history grouped under it. **Do not propose changing this** unless Minh explicitly raises it.

  **Naming caveat:** `replyToMode` is a misleading name — sounds like "who I'm replying to" but actually controls *which user message becomes the thread parent (`thread_ts`) for Carnie's reply*. Slack API speak: "the message you reply *to*" is API for "the message your reply threads under." Better names would've been `threadingMode` or `replyThreadMode`. Don't be confused if reading the config cold.
- `channels.slack.capabilities.interactiveReplies: true` — `[[slack_buttons:...]]` / `[[slack_select:...]]` round-trip enabled (still subject to button-wake gap above).
- `channels.slack.commands.native: "auto"` (global default). Slack's native command auto-mode is OFF for Slack provider, so this needs explicit opt-in plus manifest. See KIV below.
- Default `messages.ackReactionScope: "group-mentions"` (groups only on mention, no DM ack).
- **`agents.defaults.reasoningDefault: "stream"`** (current; cycled through stream→on→stream during 2026-06-01 troubleshooting). Reasoning streams *live* into a transient preview block above each reply. Applies to ALL chats globally. Cost is identical to `"off"` — reasoning tokens are always counted, this only controls visibility. Requires gateway restart (`reloadKind: none`).

  **Known limitation (2026-06-01, see task #00000715):** The actual reasoning content shows as the placeholder *"Native reasoning was produced; no summary text was returned"* with no real text. Initial suspect was HUD's inference proxy stripping `thinking.display: "summarized"` from the request OR `thinking_delta` events from the response. **Disproven 2026-06-01 08:05 SGT** — Minh tested with primary swapped to `anthropic/claude-opus-4-7` (Anthropic-direct, no HUD in the path) and got the same empty placeholder. **HUD is not the culprit.** Issue is OpenClaw-side (provider adapter `streamSimpleAnthropic` not populating `thinkingDisplay`, or Slack channel plugin dropping/replacing empty-content thinking blocks). Anthropic-direct provider stays wired as fallback but no longer the priority test path. New hypothesis set + test plan documented in `tasks/task-files/00000715-slack-thinking-blocks-troubleshoot.md`.

  **Why kept on `"stream"` despite the placeholder:** Minh's preference (2026-06-01) — the placeholder block is still net-useful: (a) it acts as a visual boundary between tool calls and the final reply, (b) it's a permanent visible reminder to fix the underlying issue. Better to see broken-but-present transparency than no transparency at all. Will resume troubleshooting on 2026-06-08 per task #00000715. Do NOT swap to `"off"` to hide the placeholder — that defeats the reminder + boundary purpose.

  Per-session override: `/reasoning off|on|stream`. Per-message override also possible.

### Hard Rules

- **Never `replyBroadcast: true`.** Thread replies stay in-thread. If something needs to surface to the parent channel, send a separate `topLevel: true` message with a link/summary. Mirrored in `MEMORY.md`.
- **`userTokenReadOnly: true`** — user token must never write. Read-only for Slack-as-user search and inspection. Safer default.

### Native Slash Commands (interactive shortcuts task, deferred)

**What:** Wire OpenClaw's command surface (`/think`, `/new`, `/reset`, `/compact`, `/stop`, `/session`, `/agentstatus`) as proper Slack-native slash commands with autocomplete, instead of the current `/openclaw <subcommand>` ephemeral wrapper.

**Why interesting:**
- Slack autocomplete reveals all available commands inline as the user types `/`, no memory burden.
- Argument menus get adaptive Slack UI: up to 5 options → button blocks, 6–100 → static select, 100+ → external select with async filtering. Great for `/think <level>` (off/min/low/med/high/xhigh/adaptive/max), `/session <duration>`, model picker.
- Up to 25 native commands supported per Slack app; we'd use ~7.
- Sessions get isolated keys per slash invocation: `agent:<agentId>:slack:slash:<userId>` — doesn't pollute channel session.

**How:**
1. Set `channels.slack.commands.native: true` (overrides Slack provider's default-off).
2. Replace the Slack app manifest `features.slash_commands` section with the per-command array (see [docs/channels/slack.md § Additional manifest settings](file:///opt/homebrew/lib/node_modules/openclaw/docs/channels/slack.md) for the JSON snippet). Use `/agentstatus` not `/status` (`/status` is reserved by Slack).
3. Reinstall/reauthorize the Slack app for the workspace (manifest change = scope re-grant).
4. Test `/think high`, `/compact "focus on slack config"`, etc.

**Why deferred:** Tied to the broader buttons/swipe/interactive-shortcuts overhaul task. Doing both at once means one manifest update + reauth instead of two. Block on that task landing.

### Native Block Kit Approval Buttons (interactive shortcuts task, deferred)

**What:** Enable `channels.slack.execApprovals.enabled: true` + `target: "both"` so exec/plugin approvals render as native Block Kit *approve/reject buttons* in Slack DMs/channels instead of falling back to terminal `/approve <token>` or web-UI flows.

**Why interesting:**
- Pairs with `interactiveReplies: true` (already on) and uses the same Block Kit surface as agent-authored interactive replies.
- Single click in Slack replaces typing approval token — way smoother for ad-hoc "yes do that" approvals.
- Per-approver routing: `target: "both"` posts to both DM and originating channel, so approvals are auditable without forcing a context switch.
- Plugin approvals can also use this when `approvals.plugin` routes to Slack — unified UX for both exec and plugin gates.

**Caveats:**
- Same button-wake gap (see above): clicks may not reliably trigger an agent turn until the buttons/swipe overhaul lands. Approval buttons inherit this risk — a missed click is way worse than a missed reaction.
- Approver scope: needs `channels.slack.execApprovals.approvers: ["U08HLS86GJK"]` explicit list, or falls back to `commands.ownerAllowFrom`.
- Exec-only approvers can't approve plugin requests unless they're plugin approvers too.

**How:**
```json5
{
  channels: {
    slack: {
      execApprovals: {
        enabled: true,
        approvers: ["U08HLS86GJK"],
        target: "both",
      },
    },
  },
}
```

**Why deferred:** Strict dependency on the button-wake fix from the interactive-shortcuts overhaul. Enable *after* button presses reliably wake agent turns.

### KIV (Keep In View)

These are interesting but not enabled yet — listed here so we don't re-discover them later.

- **`channels.slack.typingReaction: "hourglass_flowing_sand"`** — Adds a temporary reaction emoji while processing a message, removed when done. *Skipped because* Slack's native "agent is typing…" indicator already fires in thread replies via `chat.startStream` / native streaming (we have `nativeTransport: true`). Would only add value outside threads (top-level DMs, channel posts without threading). Reconsider if non-thread interactions become common.
- **`messages.ackReactionScope: "all"`** — Currently `"group-mentions"`. Switching to `"all"` would fire the ack emoji (🦀) in DMs too. *Skipped because* the agent-app typing indicator covers DM acknowledgement already — the reaction would be redundant. Note: needs gateway *restart* (read at Slack provider startup, not hot-reload). Reconsider if DM-only users need stronger "I saw it" feedback.
- **`channels.slack.thread.requireExplicitMention: true`** — Currently false; agent responds to every message in a thread it's participated in. With this on, agent only responds to explicit `@carnie` mentions even in active threads. KIV for noisy channels where the agent should hush by default.
- **`channels.slack.thread.historyScope: "channel"`** — Currently `"thread"`. Thread sessions inheriting channel history is heavier context but richer for cross-thread references. KIV for #automations specifically if cross-thread linking becomes common.
- **`channels.slack.streaming.preview.toolProgress: false`** — Suppress tool/progress lines in progress mode, keep only the label until final delivery. Less verbose card. KIV if the rich card becomes too chatty for short turns.
- **`channels.slack.actions.{pins, reactions, memberInfo}: false`** — Granular lockdown of what actions Carnie can take. Default all on. Defensive lockdown KIV for hardening pass.
- **`channels.slack.unfurlLinks: true`** — Currently off. Would auto-render link previews (GitHub PRs, X posts, YouTube). KIV; selective per-message control via `unfurl_links` flag is probably saner than global.
- **`channels.slack.socketMode.clientPingTimeout: 20000`** (or 30000) — Default 15000ms; bump if `slack socket mode failed to start; retry...` logs appear on flaky networks. KIV until/unless reconnect issues.


**Status:** active
**Symptom:** Orchestrator context blows 200K token limit when fetching multiple threads.
**Affects:** Any agent that fetches multiple Slack threads into a single context via `message read`.

**Mechanism:** Raw Slack JSON from `message read` is ~80% redundant metadata (blocks, bot_profile, icons). Fetching 3-4 threads into one context exhausts the token budget.

**Workaround:** Spawn sub-agents per thread — never fetch raw thread content into the orchestrator's context.

**Obsolescence signal:** If `message read` returns trimmed/summarized output that stays under ~5K tokens per thread, or if context limits increase substantially.
