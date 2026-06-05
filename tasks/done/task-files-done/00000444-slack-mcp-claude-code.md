# Task #444: Set Up Slack MCP Plugin for Claude Code

## Source

Chat: Slack #main thread (Beeper/Slack MCP discussion)
Date: 2026-02-25

## Overview

Install and configure the official Slack MCP plugin (`slackapi/slack-mcp-plugin`) for Claude Code CLI. This gives Claude Code direct programmatic access to Minh's Slack workspace — search messages, send messages, manage canvases, find users — all via MCP protocol over Slack's hosted remote server at `mcp.slack.com`.

**The goal:** Claude Code can natively interact with Slack during coding sessions without leaving the terminal.

---

## Context & Recent Release

**Slack's official MCP plugin** (github.com/slackapi/slack-mcp-plugin):
- Remote MCP server at `https://mcp.slack.com/mcp` — no local server needed
- OAuth-based auth (workspace admin must approve MCP integration)
- Capabilities: search messages/files/users/channels, send messages, retrieve channel histories, access threads, create/share canvases, export content as markdown
- Works with both Claude Code CLI and Cursor IDE
- Client ID for Claude Code: `1601185624273.8899143856786`

**Also related — Claude Code in Slack (Anthropic, Feb 2026):**
- Separate feature: @mention Claude in Slack → spawns Claude Code session on the web
- Requires Claude Pro/Max/Teams/Enterprise with Claude Code access
- Routes between Code and Chat based on message intent
- This is complementary but separate from the MCP plugin

**This task focuses on the MCP plugin** (gives Claude Code CLI → Slack access), not Claude Code in Slack (gives Slack → Claude Code access). Both are useful; MCP plugin is the one we control.

---

## Prompt

### Phase 1: Install Slack MCP Plugin

1. Clone the official plugin:
   ```bash
   git clone https://github.com/slackapi/slack-mcp-plugin.git
   cd slack-mcp-plugin
   ```

2. Register it with Claude Code:
   ```bash
   claude --plugin-dir ./
   ```
   This auto-configures the MCP server. Claude Code will prompt for OAuth authentication to the Slack workspace.

3. **Alternative (manual config):** If plugin-dir approach doesn't work, add to `.mcp.json`:
   ```json
   {
     "mcpServers": {
       "slack": {
         "type": "http",
         "url": "https://mcp.slack.com/mcp",
         "oauth": {
           "clientId": "1601185624273.8899143856786",
           "callbackPort": 3118
         }
       }
     }
   }
   ```

4. Complete OAuth flow — will open browser to authenticate against Minh's Slack workspace ("Minh's Hive Fleet").

### Phase 2: Verify & Test

1. Start a Claude Code session and verify Slack MCP tools are available
2. Test: search for recent messages in #main
3. Test: retrieve a specific thread
4. Test: look up a user profile
5. Test: send a test message to #automations (C0ACD2BU01X)

### Phase 3: Update References & Documentation

1. Update `/Users/minh1/local/ehoy/.claude/reference/claude-code.md` — add Slack MCP to the available tools/integrations section
2. Update `agent-task-workflow` skill files (in workspace `skills/agent-task-workflow/`) — document that Claude Code now has native Slack access via MCP, update any references to Slack coordination to note MCP is available
3. Update TOOLS.md with Slack MCP setup details
4. Note the final config location and any workspace-specific settings
5. Document any admin approval steps that were needed

### Phase 4: Final Verification — Live Slack Test

1. Post a message to Slack #main thread (thread_ts: `1771963075.476439` in channel C08HLS8N831) confirming the Slack MCP is working — this is the Beeper/MCP discussion thread
2. If that doesn't work, post to #automations (C0ACD2BU01X) as fallback
3. Troubleshoot any issues in-thread with Minh

---

## Prerequisites

- [ ] Claude Code CLI installed and working on MacBook
- [ ] Slack workspace admin has approved MCP integration (Minh is admin of "Minh's Hive Fleet" so this should be self-service)
- [ ] Browser available for OAuth flow

## Verification

- [ ] `claude mcp list` (or equivalent) shows Slack MCP server connected
- [ ] Claude Code can search Slack messages (e.g., "search #main for recent messages")
- [ ] Claude Code can retrieve thread history
- [ ] Claude Code can send a test message to #automations
- [ ] `.mcp.json` or plugin config is persisted and survives Claude Code restarts
- [ ] TOOLS.md updated with setup details
- [ ] `claude-code.md` reference updated with Slack MCP info
- [ ] `agent-task-workflow` skill updated to note Slack MCP availability
- [ ] Successfully posted a message to Slack #main thread (1771963075.476439) or #automations via MCP

## Notes

- **Admin approval:** Slack workspace admin must approve MCP integration. Since Minh owns the workspace, he can self-approve.
- **Security:** This uses OAuth with Slack's hosted server — tokens are managed by Slack, not stored locally. Read + write access to the workspace.
- **Scope:** Start with read operations. Write (send messages) is available but use carefully.
- **Related:** Task #284 (Slack agent coordination), Task #65 (messaging app integration)
- **Also consider:** Setting up Claude Code in Slack (the @mention feature) as a follow-up — lets Minh kick off Claude Code sessions from Slack conversations.

## Progress

### 2026-02-25 11:30
**Problem:** Set up Slack MCP for Claude Code
**Solution:** Already installed at `~/.claude/plugins/marketplaces/claude-plugins-official/external_plugins/slack/.mcp.json`. All read/write operations verified. Docs updated.
**Changes:** `.claude/reference/claude-code.md`, `.claude/skills/agent-task-workflow/slack-coordination.md`
**Done.** Phases 1-4 complete.

---

## Phase 5: Slack → CC Local Kickoff Loop (Carnie → Claude Code)

### Goal

Enable Carnie (OpenClaw, always-on GCP) to kick off Claude Code **local** sessions on Minh's MacBook via Slack, creating a seamless inter-agent loop:

```
Carnie detects task → kicks off CC local on MacBook → CC works with full local access
→ CC posts progress to Slack via MCP → Carnie reads and steers → CC responds
→ CC posts [DONE] → Carnie closes the loop
```

### Background

- CC now has Slack MCP — can read/write Slack natively (verified Phase 1-4)
- Carnie runs on GCP, always-on, monitors Slack
- The missing piece: **programmatic kickoff** of CC local from Slack/Carnie
- @Claude in Slack spawns *web* sessions (not local) — cumbersome export step

### Approach A: Headless CC via `claude -p` (simplest, test first)

Claude Code supports headless/non-interactive mode:

```bash
# Basic headless run
claude -p "Your task prompt here" --output-format json

# With session continuation
SESSION=$(claude -p "Analyze project" --output-format json | jq -r '.session_id')
claude -p "Continue analysis" --session-id "$SESSION" --output-format json

# With permission bypassing for fully autonomous runs (use carefully)
claude -p "Task prompt" --dangerously-skip-permissions

# With budget limits
claude -p "Task prompt" --max-budget-usd 5.00
```

Key flags:
- `-p "prompt"` — headless mode, runs and exits (SDK mode)
- `--output-format json` — structured output with session_id, result, token usage
- `--output-format stream-json` — streaming events for real-time progress
- `--session-id` — continue an existing session
- `-c` / `--continue` — resume most recent conversation
- `--max-turns N` — limit agentic turns
- `--max-budget-usd N` — spending cap
- `--allowedTools` — pre-approve specific tools (avoid permission prompts)
- `--dangerously-skip-permissions` — skip all permission prompts (nuclear option)
- `--append-system-prompt` — inject additional instructions

### Implementation Plan

**Step 1: Test headless CC kickoff locally**

On Minh's MacBook, manually test:
```bash
cd /Users/minh1/local/ehoy

# Test 1: Simple headless run with Slack MCP
claude -p "Read the latest 3 messages from Slack channel C08HLS8N831 (#main) and post a reply saying 'CC headless test successful - kicked off at $(date)'" \
  --output-format json \
  --max-turns 5

# Test 2: Task-oriented run
claude -p "Read .claude/CLAUDE.md. Then read the task file at .claude/scratchpad/tasks/00000444_slack-mcp-claude-code.md. Post to Slack channel C08HLS8N831 thread 1771963075.476439 confirming you read the task successfully." \
  --output-format json
```

**Step 2: Script wrapper for Slack-triggered kickoff**

Create a script on MacBook that Carnie can invoke:
```bash
#!/bin/bash
# /Users/minh1/local/ehoy/scripts/cc-kickoff.sh
# Usage: cc-kickoff.sh "task prompt" [--max-budget 5.00]

TASK_PROMPT="$1"
MAX_BUDGET="${2:-5.00}"
EHOY_DIR="/Users/minh1/local/ehoy"

cd "$EHOY_DIR"

# Pull latest from GitHub first
git pull --rebase origin main 2>/dev/null

# Run CC headless with the task
claude -p "$TASK_PROMPT" \
  --output-format stream-json \
  --max-budget-usd "$MAX_BUDGET" \
  --allowedTools "Read" "Write" "Edit" "Bash(git *)" "mcp__slack__*" \
  2>&1 | tee "/tmp/cc-session-$(date +%Y%m%d-%H%M%S).log"
```

**Step 3: Wire up Carnie → MacBook triggering**

Two options (try in order):
1. **OpenClaw node** (preferred) — fix `minh-macbook` node connection, then `nodes run cc-kickoff.sh "prompt"`
2. **SSH fallback** — if node stays broken, enable Remote Login on Mac and use SSH via Tailscale

**Step 4: Full loop test**

Carnie posts to Slack: `[KICKOFF] #444 Phase 5 test`
→ Carnie runs `cc-kickoff.sh` on MacBook (via node or SSH)
→ CC local starts, reads Slack thread for context
→ CC posts progress to Slack via MCP
→ Carnie reads CC's messages, can steer with follow-up messages
→ CC posts `[DONE]` confirmation
→ Carnie acknowledges

### Verification (Phase 5)

- [ ] `claude -p "test prompt"` works headless on MacBook with Slack MCP access
- [ ] `cc-kickoff.sh` script created and tested locally
- [ ] Carnie can trigger the script remotely (via node or SSH)
- [ ] Full round-trip: Carnie kicks off → CC posts to Slack → Carnie reads response
- [ ] CC logs saved locally for future indexing

### Notes

- **Git pull first:** Every kickoff should `git pull` to get latest task files/context from ehoy repo
- **Permissions:** `--dangerously-skip-permissions` is the nuclear option. Prefer `--allowedTools` with explicit whitelist for safety.
- **Session continuity:** Use `--session-id` if Carnie needs to send follow-up instructions to the same CC session
- **Cost control:** `--max-budget-usd` prevents runaway spending on subscription
- **Logs:** Stream to `/tmp/cc-session-*.log` for local indexing (addresses Minh's concern about log retention)
- **@Claude in Slack:** Spawns *web* CC, not local. Final message only, no streaming, requires export. Not suitable for this workflow.
- **Long-term:** Once this works, Option D (OpenClaw node direct invoke) and Option E (headless SDK) become natural upgrades
