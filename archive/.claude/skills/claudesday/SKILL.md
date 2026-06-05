---
name: claudesday
description: "Weekly review and planning ritual. Use when: it's Sunday, user says 'claudesday', 'weekly review', 'sunday review', 'weekly planning', 'plan the week', 'what should I focus on this week', 'triage the backlog', or any request to review the past week and set direction for the next one."
---

# Claudesday

Weekly review ritual — triage the past week, clear the backlog, set direction for the next one. Lean and procedural. Desktop-driven because it needs file access (`log/daily/`, `log/diary/`, tasks) and conversation history.

---

## Pre-Flight

1. **Load context:**
   - Read `tasks/todo.csv` (full file — this is triage)
   - Read recent Daily Notes (`log/daily/` for past 7 days)
   - Read `log/diary/` entries from past week (if any)
   - Check `MEMORY.md` for long-term priorities and patterns

2. **Check the date:** Confirm it's Sunday (or that Minh explicitly asked for a review). Log the Claudesday session start in `log/daily/`.

---

## Phase 1: Review the Past Week

1. **Scan completed work:** What got done this week? Pull from `log/daily/` + task archive.
2. **Review overdue tasks:** List anything past its `due` date. For each:
   - Still relevant? → Reschedule with new due date
   - Obsolete? → Mark `done` with cancellation note
   - Blocked? → Note the blocker, escalate if needed
3. **Check waiting tasks:** Any `waiting` items where the external blocker may have resolved?
4. **Diary patterns:** Read diary entries for recurring themes, frustrations, wins. Surface patterns worth noting.

**Output:** Brief summary of the week — what shipped, what slipped, what patterns emerged.

---

## Phase 2: Triage the Backlog

1. **Full task scan:** Review every active task in `todo.csv` (not just overdue)
2. **For each task, decide:**
   - **Do this week** → Ensure due date is set within next 7 days
   - **Defer** → Push due date, add postponement note
   - **Kill** → Mark done with cancellation reason
   - **Delegate** → Create task file in `tasks/task-files/`, assign agent
   - **Leave** → No change needed (ongoing, future, etc.)
3. **Check for `idea` tasks** that are ready to promote to `todo`
4. **Sanity check categories:** Are `human` vs `agent` vs `human+agent` assignments still right?

---

## Phase 3: Set Direction for Next Week

1. **Pick 3-5 priority tasks** for the upcoming week. These should be:
   - High leverage (moves the needle on current projects)
   - Achievable within the week
   - A mix of human and agent work
2. **Set due dates** on priority tasks if not already set
3. **Identify blockers** that need to be cleared early in the week
4. **Note any scheduled events** (meetings, deadlines, travel) that affect capacity

**Output:** Priority list for the week, written to `log/daily/`.

---

## Phase 4: Housekeeping

1. **Archive done tasks:** Move any `done` tasks from `todo.csv` → `tasks/done/todo-done.csv`
2. **Update MEMORY.md:** Distill any significant learnings or context changes from the week
3. **Clean scratchpad:** Move completed task files from `tasks/task-files/` → `tasks/done/task-files-done/`
4. **Commit + push:** `git add -A && git commit -m "claudesday: weekly review YYYY-MM-DD" && git push`

---

## Post-Review

Log the Claudesday summary in `log/daily/` under `## Claudesday`:

```markdown
## Claudesday — YYYY-MM-DD

**Week in review:** [2-3 sentence summary]
**Shipped:** [list of completed items]
**Priorities for next week:**
1. [task]
2. [task]
3. [task]
**Patterns noticed:** [any recurring themes]
```

---

## Notes

- Keep the review under 60 minutes. It's triage, not deep work.
- If Minh isn't available, run phases 1-2 autonomously and present findings when he's back.
- Claudesday is the *only* time to do a full `todo.csv` scan. Daily reviews only check overdue + in-progress.
