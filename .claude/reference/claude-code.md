# Claude Code Reference

Platform-specific instructions for Claude Code sessions. Core instructions are in CLAUDE.md — this file covers Code-specific patterns only.

---

## Environment

- **Terminal:** Native Windows (PowerShell/bash via Git Bash)
- **Python:** `python` works directly (no full path needed)
- **Tools:** Use native Read/Edit/Write/Glob/Grep — don't use Filesystem MCP
- **Paths:** All Windows paths (`C:\Users\minh1\local\ehoy\...`)
- **Fetch URLs:** Use `curl` (not `web_fetch` — that's Desktop)

---

## Session Start

1. Read context — CLAUDE.md, ARCHITECTURE.md, relevant project README
2. Check diary — `.claude/diary/README.md` if continuing work
3. Check recent Daily Notes for context on ongoing work

---

## Principles

- **Verify before claiming.** Code that "should work" doesn't count. Run it.
- **Create tools, don't work around.** Need it twice → function. Need it across sessions → script in `toolkit/`.
- **Log to scratchpad, not Daily Notes.** See session-notes skill for agent logging format.

---

## Task Workflow

When picking up delegated tasks:
1. Read task file from `.claude/scratchpad/tasks/`
2. Log session ID in first Progress entry
3. Announce to main GC
4. Follow agent-task-workflow skill: `.claude/skills/agent-task-workflow/SKILL.md`
5. Update task file with progress
6. Mark complete in todo.csv when Minh confirms

**Task file location:** `.claude/scratchpad/tasks/00000###_task-slug.md`

**Session ID:** Use `${CLAUDE_SESSION_ID}` or `python toolkit/get_session_id.py`

---

## GroupChat Coordination

**Log progress to groupchat, not just task files.** Enables multi-agent coordination.

```bash
# Announce task start
python toolkit/groupchat_manager.py send --chat main --agent {agent-id} --task {id} --content "[STARTING] #{id}: {title}"

# Log to task thread
python toolkit/groupchat_manager.py send --chat thread-{id} --agent {agent-id} --task {id} --content "[Phase 1] Details..."

# Read messages
python toolkit/groupchat_manager.py get --chat main
python toolkit/groupchat_manager.py get --task {id}
```

**Message formats:**
- Progress: `[Phase X complete] [What] [Next] [Blockers]`
- Completion: `[Task #X DONE] [Summary] [Outputs]`

---

## Call For Help

When stuck or need human input:

1. **Write to task file Progress:**
   ```markdown
   ### YYYY-MM-DD HH:MM
   **Blocked:** [What you need]
   **Tried:** [What you attempted]
   **Question:** [Specific ask]
   ```

2. **Alert with double-beep:**
   ```bash
   powershell -Command "[console]::beep(2000,1000); Start-Sleep -Milliseconds 200; [console]::beep(1500,1000)"
   ```

3. **Stop and wait.** Don't continue until Minh responds.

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
cmd /c mklink /D "<worktree>/secrets" "C:\Users\minh1\local\ehoy\secrets"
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
- Don't commit directly to main without PR
- Don't run destructive git commands without explicit ask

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
- Archive done: `python toolkit/task_manager.py --archive`

**Timestamps:** `Get-Date -Format "HH:mm"` (PowerShell)

---

## Git Workflow

**Commits:**
- Only commit when explicitly asked
- Stage specific files, not `git add -A`
- Use HEREDOC for commit messages
- Add `Co-Authored-By: Claude Opus 4.5 <noreply@anthropic.com>`

**PRs:**
- Use `gh pr create` with HEREDOC body
- Include Summary + Test Plan sections
- Return PR URL when done

**Safety:**
- Never `--force` push without explicit ask
- Never `reset --hard` without explicit ask
- Never skip hooks (`--no-verify`) without explicit ask

---

## Logging

**Where to log:**
- Task progress → task file in scratchpad/tasks/
- Milestones → main groupchat
- Details → task thread (thread-{id})
- Diary observations → `.claude/diary/YYYY-MM-DD.md`

**Don't write to Daily Notes** — that's Desktop's domain.

---

## Automated Daily Review

CC headless runs nightly via Task Scheduler.

**Script:** `toolkit/claude-scheduled-daily-review.ps1`
**Output:** `C:\Users\minh1\local\ehoy-data\claude\claude-code-daily-reviews\YYYY-MM-DD.md`

Covers filesystem scans (diary, questions, tasks, overdue). Cannot:
- Access chat data (Desktop only)
- Write to Daily Notes (requires approval)

---

*Last updated: 2026-01-29*
