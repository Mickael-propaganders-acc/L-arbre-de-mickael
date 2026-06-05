# Claude Code Reference

*Last verified: 2026-05-30*

Platform-specific instructions for Claude Code sessions. Core instructions are in CLAUDE.md — this file covers Code-specific patterns only.

## ⚠️ Data retention — silent transcript deletion (mitigated)

By default, Claude Code runs cleanup on startup and **`unlink()`s anything in `~/.claude/projects/*.jsonl` older than `cleanupPeriodDays` days (default 30)**. No warning, no prompt, no trash — just gone. No first-run disclosure; not surfaced in `/config`.

Mitigation applied 2026-05-30 in `~/.claude/settings.json`:
```json
"cleanupPeriodDays": 36500
```
(~100 years — effectively off; matches Home Assistant's `purge_keep_days: 36500` pattern for consistency across the fleet.) Backup of pre-change settings at `~/.claude/settings.json.bak-2026-05-30`.

Full retention rationale + per-machine reapply instructions: `architecture/data-retention-policies.md` (this is the canonical retention doc — see it for the broader audit). The fix is **per-machine** — reapply on every Mac that runs Claude Code.

Docs: <https://code.claude.com/docs/en/settings> · <https://code.claude.com/docs/en/data-usage>.

---

## Environment

- **Host:** MacBook Pro (Swarmlord) — Claude Code runs on the MacBook, not the Mac Mini
- **Terminal:** macOS (zsh/bash)
- **Python:** `python` works directly (no full path needed)
- **Tools:** Use native Read/Edit/Write/Glob/Grep — don't use Filesystem MCP
- **Paths:** macOS paths (`~/local/ehoy/...`)
- **Fetch URLs:** Use `curl` (not `web_fetch` — that's Desktop)

---

## Session Start

1. Read CLAUDE.md (frontloaded, should be in context)
2. Read task file + Slack thread if task has one (primary context sources)
3. Check diary — `log/diary/README.md` if continuing work from a prior session

---

## Principles

- **Verify before claiming.** Code that "should work" doesn't count. Run it.
- **Create tools, don't work around.** Need it twice → function. Need it across sessions → script in `scripts/`.
- **Log to task file + Slack thread.** Task files in scratchpad are the canonical record. `log/daily/` is Desktop's domain.

---

## Task Workflow

When picking up delegated tasks:
1. Read task file from `ehoy/tasks/task-files/`
2. Log session ID in first Progress entry
3. Announce to Slack thread (channel/thread_ts from task file's `## Slack Thread` section)
4. Follow agent-task-workflow skill: `.claude/skills/agent-task-workflow/SKILL.md`
5. Update task file with progress
6. Mark complete in todo.csv when Minh confirms

**Task file location:** `ehoy/tasks/task-files/00000###-task-slug.md`

**Session ID:** Use `${CLAUDE_SESSION_ID}` (built into Claude Code environment)

---

## Slack MCP (Native Access)

**Claude Code has native Slack read/write access** via the official Slack MCP plugin (slackapi/slack-mcp-plugin, GA 2026-02-17).

**Plugin:** `~/.claude/plugins/marketplaces/claude-plugins-official/external_plugins/slack/.mcp.json`
**Server:** `https://mcp.slack.com/mcp` (remote, OAuth-based — no local server needed)
**Workspace:** Minh's Hive Fleet (menhguin.slack.com)
**Auth:** user OAuth (`xoxp`-equivalent) — sees all channels and DMs you can see, same as cookie workaround but proper OAuth. Read-only scopes granted, no `chat:write`.

**[CUSTOM]** Migrated 2026-05-30 from the claude.ai cookie-based workaround (`Slack MCP XOXC + XOXD` in 1Password `Work - Safe`) to the official `slackapi/slack-mcp-plugin`. Same "see everything" surface, proper OAuth auth, proper scopes.

**Available tools** (prefix `mcp__claude_ai_Slack__`):
- `slack_read_channel` — Read channel message history
- `slack_read_thread` — Read thread replies
- `slack_read_user_profile` — Look up user profiles
- `slack_search_public` / `slack_search_public_and_private` — Search messages
- `slack_search_channels` — Find channels by name
- `slack_search_users` — Find users
- `slack_send_message` — Send messages (supports thread replies via `thread_ts`)
- `slack_create_canvas` / `slack_read_canvas` — Canvas operations
- `slack_send_message_draft` — Draft messages for review

**Tools are deferred** — use `ToolSearch` with `+slack` to load before first use.

---

## Slack Coordination

**Log progress to Slack, not just task files.** Enables multi-agent coordination.

**Channel:** Use the thread specified in the task file's `## Slack Thread` section. Tasks can come from any channel.

**Coordination model:**
- Human triggers which agent runs
- Agents read shared state (Slack thread + task files)
- Agents post progress back to thread
- Slack is the shared coordination bus

**Message formats:**
- Start: `[STARTING] #{id}: {title}`
- Progress: `[Phase X complete] {What} | Next: {Next step}`
- Completion: `[DONE] #{id}: {Summary}`

> **Note:** The old `groupchat_manager.py` CSV system is deprecated. Use native Slack MCP tools.

---

## Call For Help

When stuck or need human input — invoke `beep-boop-call-your-human` skill.

**Quick version:**
1. Write blocker to task file Progress section
2. Post to Slack thread explaining what you need
3. Double-beep: `osascript -e 'beep 2'` (uses system default alert sound)
4. Continue any unblocked parallel work, or stop if fully blocked

See `.claude/skills/beep-boop-call-your-human/SKILL.md` for full notification spec across platforms.

---

## Parallel Agents / Subagents

**Consider subagents when:**
- Embarrassingly parallel — independent tasks, no shared state
- Breadth-first work — multi-context summarization
- Fault isolation — risky operations
- Checkpointing — intermediate results to review

**Avoid subagents when:**
- Tight iterative loops
- Shared state mutation (git conflicts)
- Small tasks (spawn overhead > task time)
- Context loss would hurt more than parallelism helps

**File ownership:** Each agent owns its task file. Don't touch another agent's file.

---

## Worktree Setup

*When running in git worktree (path contains `.claude-worktrees`)*

Symlink gitignored folders:
```bash
ln -s ~/local/ehoy/secrets <worktree>/secrets
```

---

## Interface Labels (for signatures)

- `Claude Code CLI` — terminal agent, no GUI
- `Claude Code Desktop Local` — VS Code/Cursor extension, local
- `Claude Code Desktop Remote` — VS Code/Cursor extension, remote/container

Include worktree name if applicable:
`*Claude Opus 4.5 via Claude Code Desktop Local (worktree: silly-bose) — 2026-01-04 02:30*`

---

## Safety Rails

- Don't touch `secrets/` (credentials, tokens)
- Don't modify user files in Drive unless explicitly asked
- Don't erase git history (force push, reset --hard) without explicit ask
- **Committing to main is fine** — commit freely, push, announce in Slack thread. See agent-task-workflow for details.

---

## Tool Selection

| Task | Tool | NOT |
|------|------|-----|
| Read file | Read | cat, head, tail |
| Edit file | Edit | sed, awk |
| Create file | Write (new) / Edit (existing) | echo >, cat << |
| Find files | Glob | find, ls |
| Search content | Grep | grep, rg via bash |
| Run commands | Bash | — |

**Parallel tool calls:** When operations are independent, call multiple tools in one message.

---

## Efficiency Patterns

**Long files:** Use offset/limit params on Read. Don't load 200+ line files to edit one section.

**File editing:** Default to Edit with targeted old_string/new_string. Use Write only for new files.

**todo.csv:**
- Check format: Read with limit=5
- Find specific task: Grep for `#123` or keyword
- Full read: Only when triaging or selecting tasks
- Archive done: Follow todo-task-manager skill (grep + edit CSV directly)

**Timestamps:** `date +"%H:%M"`

---

## Git Workflow

**Commits (default: commit to main freely):**
- Commit frequently with descriptive messages
- Push immediately after committing
- Announce each commit in the Slack thread with a brief summary
- Stage specific files, not `git add -A`
- Add `Co-Authored-By: Claude <noreply@anthropic.com>`

**Why:** Multi-agent, multi-device setup. GitHub is the shared bus. Everything is reversible via `git revert`.

**PRs (for production/shared codebases):**
- Use `gh pr create` with HEREDOC body
- Include Summary + Test Plan sections
- If you detect you're in a large production codebase (not personal projects), check with Minh about commit policy first.

**Safety (always ask first):**
- Never `--force` push without explicit ask
- Never `reset --hard` without explicit ask
- Never erase/rewrite history without explicit ask
- Never skip hooks (`--no-verify`) without explicit ask

---

## Logging

**Where to log:**
- Task progress → task file in `ehoy/tasks/task-files/`
- Milestones → Slack thread (from task file)
- Diary observations → `log/diary/YYYY-MM-DD.md`

**Don't write to `log/daily/`** — that's Desktop's domain.

---

## Automated Daily Review

Daily reviews now run via OpenClaw cron.

**Legacy script:** `scripts/claude-scheduled-daily-review.sh` — Archived at `archive/scripts/legacy-daily-review/`. Daily reviews now run via OpenClaw cron.
**Output:** `~/local/ehoy-data/processed/claude/daily-reviews/YYYY-MM-DD.md`

Covers filesystem scans (diary, questions, tasks, overdue). Cannot:
- Access chat data (Desktop only)
- Write to `log/daily/` (requires approval)

---

## Session Logs

Claude Code session logs are stored locally at `~/.claude/projects/<project-name>/<session-id>.jsonl`.

**To browse/search sessions:**
```bash
claude --resume                    # Interactive picker — shows recent sessions, select to resume
claude --resume "search term"      # Filter sessions by search term
claude --resume --project ehoy     # Filter by project
```

This is the easiest way to find and view past sessions. The `--resume` picker shows timestamps, project names, and first-message previews. No custom scripts needed.

**Raw access (if you need to parse programmatically):**
```bash
ls -lt ~/.claude/projects/*/       # List all session files by recency
cat ~/.claude/projects/<project>/<session>.jsonl | jq -r 'select(.type=="user") | .message.content[:80]'
```
