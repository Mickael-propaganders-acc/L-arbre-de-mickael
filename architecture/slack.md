# Slack Reference

*Last verified: 2026-04-09*

Inter-agent communication infrastructure for the ehoy ecosystem.

---

## Why Slack

Slack was chosen as the primary chat platform for the ehoy agent ecosystem (as of Feb 2026):

- **Enterprise-first bot ecosystem** — Slack is usually the first chat app to receive enterprise bot tooling due to its B2B usecase. New integrations land here first.
- **HUD convergence** — HUD uses Slack. What started as a separate personal workspace became a unified command center when Peter was added via Slack Connect. All work (personal + HUD) flows through one interface.
- **Reasonable export story** — Slack exports chat better than most alternatives (iMessage, Discord). Not as good as Telegram, but workable.
- **Native multi-threading** — On par with Discord. Telegram's multi-channel/multi-threading is clunky by comparison. Threading is critical for agent coordination (task threads, context isolation).

*— Minh, Apr 2026*

---

## Posting to Slack by Platform

| Platform | Method |
|----------|--------|
| **Claude Code (MacBook)** | Use the Slack MCP tool directly — it's configured in the local environment. Do NOT fetch tokens from 1Password or make raw API calls. |
| **Carnie / remote agents** | Use OpenClaw's built-in Slack channel or `openclaw message send`. |

---

## Workspace

- **Name:** Minh's Hive Fleet
- **Domain:** `menhguin.slack.com`
- **Message link format:** `https://menhguin.slack.com/archives/{channelId}/p{timestamp_no_dot}`

---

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
| `#test-channel` | `C0AJZE4JYTB` | Test channel | ❌ No | |
| `#external-jayden-teoh` | `C0AL4CFQWH0` | External channel for Jayden Teoh collaboration | ❌ No | |
| `#external-mia-roush` | `C0AKXB2LUTH` | External channel for Mia Roush collaboration | ❌ No | |
| `#ai-research` | `C0ANRK245EV` | AI research discussions, paper reviews, lab updates | ❌ No | |
| `#health` | `C0AQFB1GZ7D` | Health notes, supplements, biohacking, exercise | ❌ No | |
| `#shopping` | `C0AQMQF74SW` | Shopping lists, fashion, product research | ❌ No | |
| `#investing` | `C0AQFD7BC91` | Investment research, portfolio analysis, market data | ❌ No | |
| `#finance` | `C0AQ6B95UJK` | Personal finance, banking, credit cards, budgeting | ❌ No | |
| `#admin-and-travel` | `C0ARG5D8G3C` | Admin tasks, travel planning, work passes, logistics | ❌ No | |

> This list is for reference. For the latest channel configuration, run:
> ```
> cat ~/.openclaw/openclaw.json | python3 -c "import sys,json; [print(k) for k in json.load(sys.stdin).get('channels',{}).get('slack',{}).get('channels',{}).keys()]"
> ```
> *Last verified: 2026-04-14 (16 channels active)*

### Archived / Inactive (still in config, not monitored)

| Channel | ID | Status |
|---------|-----|--------|
| `#moltbook` | `C0ABZ48QSDQ` | Archived |
| `#work-hud-liveweb` | `C0ACCPPJ1NV` | Archived |
| `#work-hud-main` | `C0ACLMLEYPN` | Archived |
| `#external-allen-roush-archived-not-working` | `C0AJB7MJFFG` | Slack Connect — event subscription broken, replaced by C0AJH5MFY5B |

---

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

### Claude Code Slack MCP

Claude Code has native Slack MCP access via `~/.claude/plugins/marketplaces/claude-plugins-official/external_plugins/slack/`. Tools are deferred — use `ToolSearch` with `+slack` to load before first use.

```
ToolSearch(query="+slack send")
mcp__claude_ai_Slack__slack_send_message(channel_id="C08HLS8N831", message="[STARTING] #284: Task title")
mcp__claude_ai_Slack__slack_read_channel(channel_id="C08HLS8N831", limit=10)
mcp__claude_ai_Slack__slack_read_thread(channel_id="C08HLS8N831", message_ts="1234567890.123456")
```

---

## Agent User IDs

| Agent | Workspace | User ID |
|-------|-----------|---------|
| Carnie | menhguin | `U0AAYL9L0NQ` |
| Peter | HUD | `U0AEAGB58R5` |
| Peter | menhguin (old) | `U0ADNFJRMRS` |

---

## Cron Delivery Format (CRITICAL)

```json
"delivery": { "mode": "announce", "channel": "slack", "to": "C0ACD2BU01X" }
```

- `channel` = channel **TYPE** (`"slack"`, `"telegram"`) — NOT a channel ID
- `to` = target channel/user ID
- **Wrong:** `"channel": "C0ACD2BU01X"` ← puts ID where type goes → "delivery target is missing"

### Cron delivery field swap (2026-02-20)

**Status:** active
**Symptom:** Cron delivery fails with "delivery target is missing."
**Mechanism:** The `channel` field in cron delivery config expects a channel *type* string (`"slack"`, `"telegram"`), not a channel ID. Putting the channel ID in the `channel` field causes the router to find no delivery target.
**Workaround:** Always use `"channel": "slack"` and put the channel ID in `"to"`.
**Obsolescence signal:** If cron delivery accepts a channel ID in the `channel` field and routes correctly, the router has been updated.

### Recurring cron infinite retry (2026-02-27)

**Status:** active
**Symptom:** Recurring crons with `delivery.mode: "announce"` enter infinite retry loops when delivery fails.
**Mechanism:** The `"announce"` mode retries delivery on failure. For recurring crons, each retry triggers a new cron execution, creating a feedback loop. One-shot crons are fine because they don't re-trigger.
**Workaround:** Use `delivery.mode: "none"` for recurring crons and have the agent post to Slack directly. Check if cron has `delivery` configured before manually forwarding (to avoid duplicates).
**Obsolescence signal:** If a recurring cron with `"announce"` mode handles delivery failure gracefully (no retry loop), this is fixed.

### Context overflow from raw Slack JSON (2026-03-15)

**Status:** active
**Symptom:** Orchestrator context blows 200K token limit when fetching multiple threads.
**Mechanism:** Raw Slack JSON from `message read` is ~80% redundant metadata (blocks, bot_profile, icons). Fetching 3-4 threads into one context exhausts the token budget.
**Workaround:** Spawn sub-agents per thread — never fetch raw thread content into the orchestrator's context.
**Obsolescence signal:** If `message read` returns trimmed/summarized output that stays under ~5K tokens per thread, or if context limits increase substantially.
