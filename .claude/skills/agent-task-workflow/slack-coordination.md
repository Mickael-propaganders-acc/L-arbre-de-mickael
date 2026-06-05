# Slack Coordination

**Replaced:** `groupchat-coordination.md` (CSV-based local coordination)

---

## Overview

Agent coordination now uses Slack instead of local CSV files. This enables:
- Real-time shared context across all agents
- Async handoffs without clipboard-pasting
- Human-orchestrated coordination (human triggers which agent runs)

**Key principle:** Slack is shared context, not agent-to-agent message bus. Agents cannot trigger each other directly (same app ID = loop protection).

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
    - Task files in scratchpad/tasks/

Agents write:
    - Progress updates to Slack thread
    - Detailed logs to task files
```

---

## Slack Channel

**Channel:** `#main` (C08HLS8N831)

**Workspace:** minh1228gmail-kjj5024.slack.com

---

## How to Post

### Claude Code (via Slack MCP)

Use native Slack MCP tools when available:
```
slack_send_message(channel="C08HLS8N831", text="[STARTING] #284: Task title")
```

### Claude Desktop

Use Slack MCP connector to read/write to #main.

### Carnie (Clawdbot)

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

---

## What Changed (from GroupChat CSV)

| Old (messages.csv) | New (Slack) |
|--------------------|-------------|
| `python toolkit/groupchat_manager.py send ...` | Slack MCP `slack_send_message` |
| `@agent-id` in CSV | @mention in Slack (human-triggered only) |
| Local CSV polling | Native Slack real-time |
| threads/ folder exports | Slack thread native |

---

## Agents Verified

- **Claude Desktop** — Native Slack connector
- **Claude Code** — @mention triggers claude.ai/code session, posts back to thread
- **Carnie** — Socket mode, async @mention handling

---

*Last updated: 2026-01-29 (Task #284)*
