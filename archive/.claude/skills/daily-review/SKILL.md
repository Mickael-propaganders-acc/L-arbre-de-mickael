---
name: daily-review
description: End-of-day consolidation checklist. Auto-invoke for "daily review", "end of day review", "signoff", "nightly review", "wrap up the day", "what's overdue", or when starting a new daily note and yesterday has no review.
---

# Daily Review

*Audience: Desktop*

*Trigger: First entry in a new daily note → check if last daily note has a review*

End-of-day consolidation for Desktop sessions.

---

## Checklist

1. **Check diary** — Any patterns about Minh worth capturing from today's session(s)? Write them now.

2. **Check questions.md** — Any burning questions to surface? Any new ones to add? (`.claude/diary/questions.md`)

3. **Agent consolidation** (if applicable):
   - Check `ehoy/.claude/scratchpad/tasks/` for today's progress entries
   - Summarize in Daily Note under "Agent Work Summary" section
   - Link to task files rather than duplicating content
   - Scan for completed work not yet marked in `todo.csv` — raise to Minh for confirmation

4. **Overdue task review**:
   - Parse `tasks/todo.csv` for overdue items (due < today)
   - For each: decide NOW — do today OR postpone with reason
   - No silent accumulation — every overdue gets a decision
   - Log postponements in Daily Note (see Postponement Format below)

5. **Tomorrow's tasks** — Preview what's due tomorrow from `todo.csv`

6. **Reminders for tomorrow** — Any tasks that should surface tomorrow? Add to tomorrow's Daily Note:
   ```markdown
   **REMINDER TODAY:** [Task] (#ID) — assigned [[YYYY-MM-DD#HH:MM]]
   ```

7. **Compaction journal dump** (Desktop only) — See `.claude/reference/claude-desktop.md` → Daily Review

8. **Final log** — If not already logged, add session summary to Daily Note.

---

## Postponement Format

When postponing overdue tasks, double-entry:

**In todo.csv:** Update due date + append to notes: `Postponed from YYYY-MM-DD.`

**In Daily Note:**
```markdown
## HH:MM — Task Postponements

- #64 (message backlog) → Jan 18. Social energy low, prioritizing infra.
- #88 (SSN backup) → Jan 12. Need to find physical card first.
```

---

## Output Format

At end of daily note:

```markdown
## Daily Review

- Diary: [updated / nothing notable]
- Agent work: [consolidated / none today]
- Overdue: [X reviewed, Y postponed / none]
- Tomorrow: [X tasks due]
- Reminders: [added X / none]

*Review complete — YYYY-MM-DD HH:MM*
```

---

## Automated Daily Review

CC headless runs nightly. See `.claude/reference/claude-code.md` → Automated Daily Review

Desktop should check staged reviews at `ehoy-data/claude/claude-code-daily-reviews/` and process as needed.

---

## Notes

- This is experimental — iterate as we learn what's useful
- If last daily note has no review, don't backfill obsessively — just do today's
- The trigger (first entry in new note) is a heuristic, not a hard rule
