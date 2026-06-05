# Slack Coordination

**Replaced:** `groupchat-coordination.md` (CSV-based local coordination)

---

## Overview

Agent coordination now uses Slack instead of local CSV files. This enables:
- Real-time shared context across all agents
- Async handoffs without clipboard-pasting
- Human-orchestrated coordination (human triggers which agent runs)

**Key principle:** Slack is shared context AND the inter-agent coordination bus. Agents post progress and can read each other's messages in threads. Direct @mention triggering between Slack apps doesn't work (same-app loop protection), but agents can coordinate asynchronously by reading/writing to shared threads.

> ⚡ **Experimental (2026-02-25):** Slack MCP access from Claude Code is stable. Inter-agent coordination via shared Slack threads is new and being tested. The pattern: Carnie posts task context → CC reads thread + works → CC posts progress → Carnie reads and steers. Report issues to Minh.

---

## Coordination Model

```
Human (Minh)
    │
    ├── triggers Claude Desktop
    ├── triggers Claude Code (via @mention or direct prompt)
    └── triggers Carnie (via @mention)

Agents read:
    - Slack thread for shared context
    - Task files in `ehoy/.claude/scratchpad/tasks/`

Agents write:
    - Progress updates to Slack thread
    - Detailed logs to task files
```

---

## Slack Channels

**Workspace:** menhguin.slack.com

Tasks can be kicked off from any channel. The task file's `## Slack Thread` section specifies which channel/thread to use for that task. Common channels:
- `#main` (C08HLS8N831) — big tasks, agent coordination
- `#automations` (C0ACD2BU01X) — cron jobs, automated outputs
- Other channels as needed — use whatever channel the discussion started in

---

## How to Post

### Claude Code (via Slack MCP — Native)

Claude Code has native Slack MCP access via the official plugin at `~/.claude/plugins/marketplaces/claude-plugins-official/external_plugins/slack/`. Tools are deferred — use `ToolSearch` with `+slack` to load before first use.

```
# Load tools first
ToolSearch(query="+slack send")

# Then use directly
mcp__claude_ai_Slack__slack_send_message(channel_id="C08HLS8N831", message="[STARTING] #284: Task title")
mcp__claude_ai_Slack__slack_read_channel(channel_id="C08HLS8N831", limit=10)
mcp__claude_ai_Slack__slack_read_thread(channel_id="C08HLS8N831", message_ts="1234567890.123456")
```

### Claude Desktop

Use Slack MCP connector to read/write to #main.

### Carnie

Socket mode connected. Can read/write to #main and reply in threads.

---

## Message Patterns

**Task start:**
```
[STARTING] #{task_id}: {task title}
```

**Phase progress:**
```
[Phase X complete] {What was done} | Next: {Next step}
```

**Task completion:**
```
[DONE] #{task_id}: {title}
{Summary of changes}
{Key outputs/artifacts}
```

**Blocker/question:**
```
[BLOCKED] #{task_id}: {brief description}
Need: {what you need from human}
```

---

## Thread Usage

- **Main thread:** Task coordination, major milestones
- **Replies in thread:** Detailed progress, incremental updates
- **Human triggers agents** by @mention or direct prompt
- **Agents post back to same thread** for continuity
- **Inter-agent reads:** At task start, read the thread for context from other agents (Carnie may have posted task details, steering instructions, or research)
- **Inter-agent replies:** If another agent posts a question or blocker in the thread, respond to it. Check thread periodically during long tasks.

### Thread as Task Context (⚡ experimental)

When a task file includes a `Thread:` reference, the Slack thread is part of the task context:

```markdown
## Notes
Thread: https://menhguin.slack.com/archives/C08HLS8N831/p1771963075476439
```

At task start:
1. `git pull --rebase origin main` (get latest task files)
2. Read the referenced Slack thread for context
3. Post `[STARTING]` to the same thread
4. Work the task, posting progress to the thread
5. Post `[DONE]` with summary to the thread

This enables Carnie (or other agents) to kick off tasks by posting to Slack, with CC picking up context from the thread rather than requiring everything in the task file.

---

## Agents Verified

- **Claude Desktop** — Native Slack connector
- **Claude Code** — Native Slack MCP plugin (`mcp.slack.com`). Full read/write: channels, threads, search, send, canvases, user profiles. OAuth-based, tokens managed by Slack.
- **Carnie** — Socket mode, async @mention handling
