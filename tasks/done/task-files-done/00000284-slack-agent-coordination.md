# Task #284: Slack-Based Agent Coordination System

## Source

Chat: Claude Desktop session
Date: 2026-01-29

## Overview

Migrate agent coordination from local CSV-based groupchat (`messages.csv`) to Slack-based async coordination. All agents write to the same Slack workspace, enabling true async handoffs without manual clipboard-pasting between interfaces.

**The goal:** Drop in when you want, agents coordinate in background. Ping an agent via Slack with task kickoff, it picks up async.

---

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                     Slack Workspace                              │
│                  (Minh's Hive Fleet)                            │
│                                                                  │
│  #main (C08HLS8N831)                                            │
│  ├── [Task #X start] ──→ thread: detailed progress, handoffs    │
│  ├── [Task #Y start] ──→ thread: task-specific discussion       │
│  └── Cross-cutting coordination, standups, pings                │
│                                                                  │
└──────────────────────────┬───────────────────────────────────────┘
                           │
         ┌─────────────────┼─────────────────┐
         │                 │                 │
         ▼                 ▼                 ▼
┌─────────────────┐ ┌─────────────────┐ ┌─────────────────┐
│  Claude Desktop │ │  Claude Code    │ │    Clawdbot     │
│                 │ │   in Slack      │ │   (Carnifex)    │
│  Slack MCP      │ │  Native app     │ │  Slack channel  │
│  connector ✓    │ │  (research      │ │  (clawdbot      │
│                 │ │   preview)      │ │   configure)    │
└─────────────────┘ └─────────────────┘ └─────────────────┘
      You              Heavy exec          Background/cron
   orchestrate        coding tasks         async responder
```

### Channel Strategy

- **Single channel + threads** — mirrors `messages.csv` + `thread-{task_id}` pattern
- Use existing `#main` (C08HLS8N831)
- Task lifecycle:
  1. Task starts → announcement message to main channel
  2. Progress → replies in thread on that message
  3. Handoffs → @mention in thread, target agent picks up async
  4. Completion → summary message to main channel

### What Replaces What

| Before (CSV) | After (Slack) |
|--------------|---------------|
| `messages.csv` main | `#main` channel messages |
| `thread-{task_id}` filter | Slack thread on task message |
| `@agent-id` in CSV | Native @mentions |
| Manual clipboard sync | Automatic — all see same channel |
| `groupchat_manager.py` | Slack API / MCP / native apps |

### Message Format (Preserved from #235)

- **Start:** `[STARTING] #{task_id}: {title}`
- **Progress:** `[Phase X complete] [What] [Next] [Blockers]`
- **Completion:** `[DONE] #{task_id}: {summary}`

---

## Phases

### Phase 1: Claude Desktop Verification ✓

**Confirmed working (2026-01-29):**
- [x] Read channels (`slack_search_channels`)
- [x] Read user profile (`slack_read_user_profile`)
- [x] Write message to channel (`slack_send_message`)
- [x] Create thread (reply with `thread_ts`)

**Workspace:** `Minh's Hive Fleet`
**Channel IDs:**
- `#main`: C08HLS8N831
- `#social`: C08HLS8QML7

**Test messages sent:**
- Main channel: Task kickoff announcement (ts: 1769676297.383099)
- Thread reply: Confirmation of thread capability

### Phase 2: Claude Code in Slack Setup

**How it works (from Anthropic docs):**
1. @mention `@Claude` in a **channel** (not DMs)
2. If it detects coding intent → spins up Claude Code session on claude.com/code
3. Posts progress updates back to the Slack thread
4. Uses conversation context for task understanding

**Requirements:**
- Claude app installed from Slack App Marketplace
- User authenticates with Claude account
- Works in channels only, not DMs
- "Code + Chat" routing mode available

**Setup steps:**
1. [x] Verify Claude app is installed in workspace
2. [ ] Check routing mode in Claude App Home
3. [ ] Test @Claude mention in #main with coding task
4. [ ] Verify it creates Claude Code session
5. [ ] Verify progress updates appear in thread

**Verification:**
- [ ] Claude Code can read context from `#main`
- [ ] Claude Code responds to @mention with coding task
- [ ] Progress updates appear in Slack thread
- [ ] Can access full session at claude.com/code

**Reference:** https://code.claude.com/docs/en/slack

### Phase 3: Clawdbot Slack Setup

**How it works:**
Clawdbot uses native Slack channel support via Bolt SDK. Configure in `clawdbot.json`:

```json
{
  "channels": {
    "slack": {
      "enabled": true,
      "appToken": "xapp-...",
      "botToken": "xoxb-...",
      "groupPolicy": "allowlist",
      "channels": ["C08HLS8N831"]
    }
  }
}
```

**Setup steps:**
1. [ ] Create Slack app in Slack API dashboard (api.slack.com/apps)
2. [ ] Configure OAuth scopes (channels:read, channels:history, chat:write, etc.)
3. [ ] Install app to workspace, get bot token
4. [ ] Enable Socket Mode, get app token
5. [ ] Run `clawdbot configure --section slack` on VPS
6. [ ] Add `#main` to channel allowlist
7. [ ] Restart gateway

**Verification:**
- [ ] Clawdbot can read from `#main`
- [ ] Clawdbot can write to `#main`
- [ ] Clawdbot can reply to thread
- [ ] Clawdbot responds to @mention async (the big one!)
- [ ] (Stretch) Clawdbot can create channels

**Reference:** 
- `.claude/reference/clawdbot.md` — VPS connection details
- https://docs.molt.bot/channels/slack — Slack channel config

**VPS commands:**
```bash
# SSH to clawdbot VPS
gcloud compute ssh clawdbot --zone=us-central1-a

# Configure Slack
clawdbot configure --section slack

# Check config
cat ~/.clawdbot/clawdbot.json

# Restart gateway
pkill -f entry.js; sleep 2; cd /usr/lib/node_modules/clawdbot && setsid node --max-old-space-size=512 dist/entry.js gateway --port 18789 </dev/null >/tmp/gateway.log 2>&1 &
```

### Phase 4: Integration Test

**The real test:** Can you ping an agent via Slack and have it pick up a task async?

**Test scenario 1 (Clawdbot):**
1. Desktop posts task message to `#main` with @clawdbot mention
2. Clawdbot sees mention, picks up task
3. Clawdbot creates thread, logs progress
4. Clawdbot completes, posts summary
5. Desktop sees completion in Slack without any clipboard handoff

**Test scenario 2 (Claude Code):**
1. Desktop posts coding task to `#main` with @Claude mention
2. Claude Code session spins up automatically
3. Progress updates appear in thread
4. Session link shared for full transcript

**Verification:**
- [ ] Full async round-trip works (Desktop → Clawdbot → Desktop)
- [ ] Full async round-trip works (Desktop → Claude Code → Desktop)
- [ ] Multiple agents can coordinate in same thread
- [ ] @mentions trigger correct agent

---

## Future Extensions (KIV)

### Git Integration (Task #268)

Once Slack coordination is solid:
- Commits at phase boundaries with conventional format
- Commit announcements posted to Slack threads
- Git history as durable backup / structured metadata
- Redundancy: if Slack dies, git survives

**Link:** See task #268 for git-based coordination design. Update #268 after Slack is working.

### Additional Channels

Could use other channels for:
- `#diary` — agent observations, reflections
- `#daily-notes` — automated daily summaries
- `#alerts` — monitoring, cron job outputs

But for now: just task coordination in `#main`.

---

## Technical Reference

### Claude Desktop (This Session)

**Access:** Official Slack MCP connector (already working)

**Tools available:**
- `slack_search_channels` — find channels
- `slack_read_channel` — read messages
- `slack_send_message` — post message (with optional `thread_ts` for threads)
- `slack_read_thread` — read thread
- `slack_search_public` / `slack_search_public_and_private` — search messages

### Claude Code in Slack

**Status:** Research preview (launched Dec 2025)

**Key behaviors:**
- Detects coding intent from @Claude mentions in channels
- Creates Claude Code session on claude.com/code
- Posts status updates and completion summaries to Slack thread
- Shares link to full session transcript
- Can retry as Code or Chat if routing was wrong

**Limitations:**
- Only works in channels, not DMs
- Requires Claude account authentication
- Coding detection is automatic (can override with explicit request)

### Clawdbot (Carnifex)

**VPS:** `clawdbot` on GCP
- Zone: us-central1-a
- Tailscale: clawdbot.tailcc8211.ts.net
- Gateway port: 18789

**Slack config path:** `~/.clawdbot/clawdbot.json` → `channels.slack`

**Key settings:**
- `enabled`: true
- `botToken`: xoxb-... (from Slack app)
- `appToken`: xapp-... (for Socket Mode)
- `groupPolicy`: "allowlist" or "open"
- `channels`: array of channel IDs to monitor

---

## Verification Summary

### Minimum Viable (All must pass):

**Claude Desktop:**
- [x] Can read channels
- [x] Can write message to `#main`
- [x] Can create thread (reply to existing message)

**Claude Code:**
- [x] Responds to @Claude mention in channel
- [x] Creates Claude Code session
- [x] Posts progress to Slack thread
- [x] "Open in CLI" available (session teleportation)

**Clawdbot:**
- [x] Can read from `#main`
- [x] Can write to `#main`
- [x] Can reply to thread
- [x] Responds to @mention async

### Stretch Goals:

- [ ] Any agent can create new channels
- [x] Full async task handoff works end-to-end
- [x] Cross-agent coordination in same thread (all 3 agents posting to same thread)

---

## Progress

### 2026-01-29 ~16:00 SGT
**Started:** Desktop session, designing architecture

**Completed:**
- Confirmed Claude Desktop Slack MCP access (read/write/threads all work)
- Researched Claude Code in Slack (official research preview, Dec 2025)
- Researched Clawdbot Slack setup (native channel support via Bolt)
- Created task file
- Added to todo.csv
- Posted test messages to #main

**Test messages:**
- Task kickoff: https://menhguin.slack.com/archives/C08HLS8N831/p1769676297383099
- Thread reply: Confirmed thread creation works

**Next steps:**
1. ~~Set up Claude Code in Slack (verify app installed, test @mention)~~ DONE
2. ~~Set up Clawdbot Slack channel (configure on VPS)~~ DONE
3. ~~Run integration tests~~ DONE

### 2026-01-29 ~18:10 SGT
**ALL PHASES COMPLETE** 🎉

**Phase 2 (Claude Code):**
- Verified Claude app installed and responding
- @mention triggers Claude Code session on claude.ai/code
- Posts progress/completion to Slack thread
- "Open in CLI" available for session teleportation
- Finding: Same-app @mention limitation (Desktop can't trigger CC via @mention — loop protection)

**Phase 3 (Carnie/Clawdbot):**
- Socket mode connected
- Can read/write #main
- Can reply to threads
- Responds to @mention async

**Findings:**
- Claude Desktop ↔ Claude Code share same Slack app ID → can't trigger each other
- Human orchestrates which agent runs; agents read shared state and post back
- Slack is shared context, not agent-to-agent message bus
- 3/4 agents have native Slack (Desktop, CC Web, Carnie). CLI Claude Code needs workaround.

**Thread:** https://menhguin.slack.com/archives/C08HLS8N831/p1769676297383099

---

## TODO: GC → Slack Migration Cleanup

**Status:** Pending — blocked on secrets handling for CC

**What's left:**
1. Remove all `groupchat`, `messages.csv`, `gc_` references from:
   - `.claude/skills/agent-task-workflow/SKILL.md`
   - `.claude/skills/session-notes/SKILL.md`
   - `.claude/CLAUDE.md`
   - `.claude/commands/`
   - `toolkit/groupchat_manager.py` (deprecate)

2. Add Slack coordination instructions where gc was removed

3. **Blocker:** CC mid-task Slack logging needs secrets access

**Options for CC Slack logging:**

| Option | Pros | Cons |
|--------|------|------|
| **Slack webhook** | 5 min setup, no OAuth | Can't reply to threads |
| **Bot script** (`toolkit/slack_post.py`) | Full API, thread replies work | Need bot token in secrets |
| **Carnie relay** | No new tokens | Adds complexity |
| **Accept limitation** | Simple | No real-time progress |

**Recommendation:** Option 2 (bot script) — need to grab bot token from Slack app settings and figure out how CC accesses secrets safely.

**Also TODO (minor):** Branch cleanup flow — CC leaves branches like `claude/slack-migrate-agents-slack-0dqDp` hanging after edits. Need periodic cleanup or merge-and-delete workflow. Not urgent.

**Context posted to thread:** https://menhguin.slack.com/archives/C08HLS8N831/p1769682130111879

---

## Handoff Prompts

### For Clawdbot Setup (via Telegram or direct)

```
Task #284: Slack Agent Coordination - Clawdbot Setup

Configure Slack channel for Carnifex:

1. Check if Slack is already configured:
   cat ~/.clawdbot/clawdbot.json | grep -A 20 '"slack"'

2. If not configured, run:
   clawdbot configure --section slack

3. You'll need:
   - Bot token (xoxb-...) from Slack app
   - App token (xapp-...) for Socket Mode
   - Channel ID: C08HLS8N831 (#main)

4. After config, restart gateway and test:
   - Read recent messages from #main
   - Post test message: "[CLAWDBOT] Carnifex online"
   - Reply to a thread

The goal: respond async when @mentioned in Slack.

Report what's configured and what's needed.
```

### For Claude Code Test (in Slack #main)

```
@Claude Fix a simple bug: in the file `.claude/scratchpad/tasks/00000284_slack-agent-coordination.md`, update the Progress section to note that Claude Code test was initiated. Just add a bullet point under the latest date.
```

