---
name: agent-task-workflow
description: Agent task execution — pickup, work, verify, complete. For task CREATION/DELEGATION, see DELEGATION.md instead.
---

# Agent Task Execution

**⚠️ THIS FILE IS FOR AGENTS EXECUTING TASKS.**

**For task selection, creation, and delegation (Desktop) → [DELEGATION.md](DELEGATION.md)**

---

| Topic | File |
|-------|------|
| Task creation, selection, handoff prompts | [DELEGATION.md](DELEGATION.md) |
| GC commands, message formats, @mentions | [groupchat-coordination.md](groupchat-coordination.md) |
| Worktrees, subagents, file ownership | [parallel-agents.md](parallel-agents.md) |

---

## First Action

1. **Read your task file** in `scratchpad/tasks/` — that's your spec, verification, and progress log
2. **Log your session ID** in the first Progress entry (enables correlating with raw JSONL logs)
3. **Announce to main GC:**
```bash
python toolkit/groupchat_manager.py send --chat main --agent {your-agent-id} --task {task_id} --content "[STARTING] #{task_id}: {task title}"
```

---

## Pickup

**Before writing any code or making changes:**

1. **Create a plan with TodoWrite.** Break down the task into explicit steps. This persists across compaction.
   - Foundations first — what enables later steps?
   - Reversible before irreversible — safer to undo if wrong
   - Validate assumptions early — audit before committing

2. **Assess parallelism.** Could this task benefit from subagents? Check [parallel-agents.md](parallel-agents.md):
   - Embarrassingly parallel subtasks? → Subagents
   - Need context isolation? → Subagent
   - Tight iterative loop or shared state? → Stay sequential

3. **Ask clarifying questions.** Surface:
   - Ambiguities in the task spec
   - Multiple valid approaches (propose your preferred one)
   - Assumptions you're making

4. **Wait for confirmation on complex tasks.** If destructive operations, architectural decisions, or unclear scope — pause after presenting your plan.

---

## Execution

1. Read CLAUDE.md for general principles
2. Read task file for specific instructions
3. Do the work
4. Append to Progress section as you go
5. Log progress to groupchat (main GC for milestones, task thread for details)

### Progress Format

**Append to Progress section as you work:**

```markdown
### YYYY-MM-DD HH:MM
**Problem:** [What you're solving]
**Solution:** [What you did]
**Changes:** [Files modified]
```

**For verification completion:**
```markdown
**Verification:**
✅ `grep -r "## Changelog" ...` — empty (passed)
✅ `tail -5 task_archive.csv` — shows migrations (passed)
**Done.**
```

---

## Verification

**Before reporting done, run ALL verification checks.**

1. Execute each check in the Verification section
2. If ANY fail → debug, fix, re-run
3. If stuck after 3 attempts → Call for Help
4. Only report success when ALL pass

---

## Completion

**Only mark a task done when Minh explicitly confirms "100% completed" or equivalent.**

If work is done but not yet confirmed:
1. Write final verification results to Progress section
2. Report completion to Minh with summary
3. **Leave task file in scratchpad/** — don't archive yet
4. **Leave task in todo.csv** — don't move to archive yet

Once Minh confirms:
1. Move task file to `archive/task_files/`
2. Move task row from `tasks/todo.csv` to `tasks/task_archive.csv`
3. Desktop logs to Daily Note at daily review

**Why:** Tasks often have follow-up work or edge cases that surface after initial "done" state.

---

## Call For Help

When stuck or need human input — see `.claude/reference/claude-code.md` → Call For Help

**Summary:** Write blocker to task file → double-beep → stop and wait.

---

## Escalation Rules: Ask vs Proceed

**ALWAYS Ask Before:**
- Modifying config files or secrets
- Running destructive commands (delete, drop, truncate)
- Changing API contracts or database schemas
- Touching test files
- Any action with unclear scope or intent

**PROCEED Without Asking:**
- Reading files
- Running tests
- Formatting code
- Adding comments
- Creating new files in expected locations

**STOP and Report If:**
- Tests fail unexpectedly
- You encounter unfamiliar patterns
- Task scope seems to expand beyond original request
- You're uncertain about Minh's intent

---

## Quick Reference

| Phase | Action |
|-------|--------|
| Start | **TodoWrite** to create plan, ask clarifying questions |
| Start | Read task file in `scratchpad/tasks/` |
| Start | Announce task start to main GC |
| Work | Append to Progress section + log to task thread |
| Work | Phase complete → brief note to main GC |
| Verify | Run all checks, retry if fail |
| Stuck | Write blocker + double-beep + wait |
| Done | Full summary to main GC, record verification results |

---

## Session Identification

See `.claude/reference/claude-code.md` → Task Workflow for session ID capture.

Use `${CLAUDE_SESSION_ID}` or `python toolkit/get_session_id.py`

---

## Notes

- **Git commits are also logs** — commit frequently with descriptive messages
- **Don't touch Daily Notes** — Desktop handles those at daily review
- **Task files persist** — they're the canonical record of agent work
- **Verification is mandatory** — no "done" without passing checks
