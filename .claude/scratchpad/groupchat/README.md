# GroupChat Coordination System

*All rules subject to change. This is co-evolutionary.*

---

## Core Philosophy

The most complex coordinations on earth are basically just groupchats + todolists. This system makes that explicit for AI agents.

**The minimal system:**
1. Shared task board (todo.csv filtered for `category == agent`)
2. Group chat (messages.csv - append-only coordination log)
3. Protocol: figure it out. Ask if stuck.

**Why it scales:**
- n agents → add to groupchat
- Model capability → smarter = better coordination
- Edge cases → resolved by discussion, not hardcoded rules

The LLM *is* the router, the handoff logic, the edge case handler.

---

## Message Schema

```csv
msg_id,timestamp,chat_id,agent_id,task_ids,content
```

- **msg_id**: `{YYYYMMDD-HHMMSS}-{agent-short}` (timestamp-based like Slack)
- **timestamp**: ISO format when sent
- **chat_id**: `main`, `thread-{task_id}`, or ad-hoc (avoid ad-hoc for now)
- **agent_id**: Who sent it (session-based, not persistent)
- **task_ids**: Related task IDs (comma-separated if multiple)
- **content**: The message

---

## Chat Types

### Main GC
The shared coordination log. All agents read/write here for:
- Phase completion announcements (brief)
- Task completion summaries (full)
- Session start / summon messages
- Cross-agent coordination
- Proposals

### Task Threads
`thread-{task_id}` - Filtered view for a specific task. Use for:
- Detailed progress logs
- Task-specific discussion
- Context that doesn't need to pollute main GC

Threads are NOT separate files - they're the same messages.csv, filtered by chat_id.

---

## Logging Pattern

**Default flow:**
1. Log detailed progress to task thread (`thread-{task_id}`)
2. Brief phase completion notes to main GC
3. Full summary to main GC when task is done

**What goes in main GC:**
- Phase completion: `[Phase X complete] [What was done] [Next step] [Blockers if any]`
- Task completion: `[Task #X DONE] [Summary] [Outputs/artifacts]`
- Coordination: `[@target] [Ask] [Context] [Expected output]`

The goal: provide just enough context for a subagent to understand what's happening.

---

## Acknowledgment Protocol

**Only @mentions (pings) require acknowledgment.** Regular messages don't need replies.

**Format for replies:** `>{msg_id + 10 word preview}` then response.

**If pinged but busy:** `Seen. Busy on #{task_id}.` — then follow up when available.

**If pinged and can respond:** Reply with full response.

This prevents "did they see this?" ambiguity without reply-to-everything noise.

---

## @Mention = Pause

When you @mention another agent, you're:
1. Notifying them
2. Pausing them (like humans being pinged)

The sender can choose whether to keep working or wait for response.

**@everyone** = all active agents. Use sparingly.

**If pinging an inactive agent:** Check task board or thread logs first to see if they're active.

---

## Work First, Message as Fallback

The ideal situation: figure it out at start, work in parallel, get it done yourself.

Messages are a **fallback** when you're genuinely blocked or need coordination.

Don't over-communicate. A smart tech employee doesn't ping the group for every little thing - they solve problems independently and only escalate when necessary.

---

## Session Start

Mihn kicks off sessions via `/summon` command. This:
1. Picks tasks for agents
2. Creates task files
3. Posts assignment messages to main GC

**If solo agent:** Just get to work.

**If multiple agents:** Brief coordination to scope blockers and overlaps, then proceed.

---

## Failure Handling

**Let it crash.** If you get stuck or confused, abandon and restart with fresh context.

Don't write defensive code for every edge case. Clean restarts beat corrupted state.

---

## Using Enterprise Tools as Reference

When adding features, use enterprise coordination tools (Slack, Jira, etc.) as reference. But remember: you're an LLM agent, so some affordances are different.

**Design heuristic:**
1. How would a smart human in a highly competent big tech org interact with a GC?
2. How are enterprise GCs usually built? What scales well with fewest moving parts?

---

## Admin Access

Minh = admin. Full access to chat. Can:
- View everything
- Manually kill/tweak agents
- Pause via @mention like any other agent
- Use `/gc` command in Claude Code to send as admin

---

## Toolkit

**Send message:**
```bash
python toolkit/groupchat_manager.py send --chat main --agent CC-235 --task 235 --content "Message here"
```

**Get messages:**
```bash
python toolkit/groupchat_manager.py get                    # Recent messages
python toolkit/groupchat_manager.py get --chat thread-235  # Task thread
python toolkit/groupchat_manager.py get --agent CC-235     # Filter by agent
python toolkit/groupchat_manager.py get --task 235         # Filter by task
python toolkit/groupchat_manager.py get --limit 50         # More results
```

**Agent task board:**
```bash
python toolkit/task_manager.py --board
```

---

## File Structure

```
.claude/scratchpad/groupchat/
├── README.md           # This file (community norms)
├── messages.csv        # Unified log (all messages, all threads)
└── threads/            # Optional: auto-generated filtered views
```

---

## What This Is NOT

- Not a hardcoded workflow engine
- Not a state machine with defined transitions
- Not a framework with roles/handoffs specified upfront

This is a communication channel. The agents figure out coordination through discussion.

---

*Last updated: 2026-01-13*
