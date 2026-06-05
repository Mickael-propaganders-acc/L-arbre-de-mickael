# CC Execution Prompt — Task Triage + Claudesday Prep

## Context
Task triage completed in Desktop. Scratchpad at `.claude/scratchpad/tasks/00000190_task-triage.md` has all verdicts. Today is Jan 10 (Saturday), tomorrow is Jan 11 (Claudesday).

## Job 1: Execute Triage Verdicts

Read the scratchpad file and execute:

1. **Archive done/dead tasks** — Move from `tasks/todo.csv` to `tasks/task_archive.csv`:
   - Done: #4, #9, #30, #45, #49, #50, #55, #58, #62, #86, #89, #92-95, #104, #106, #110, #120, #196
   - Dead: #14-16, #22-25, #28, #31-32, #40, #101

2. **Apply date shifts** — Update due dates in todo.csv per table in scratchpad:
   - Jan 12 → Jan 11: #80, #88, #111, #113, #114, #121, #187, #191, #199
   - Jan 15 → Jan 18: #97, #103
   - Feb 2 → Feb 1: #110, #189
   - Feb 23 → Feb 22: #192
   - Feb 28 → Mar 1: #69, #70

3. **Update merge notes** — Add cross-references in notes field:
   - #189: "Merged from #63"
   - #187: "Merged from #72"
   - #117: "Merged from #59 and #108"
   - #105: "Merged from #103"
   - #48: "Merged from #106 — she was kind of an ass about it and next term i have to talk to higher ups"

4. **Set ongoing** — Change #85 due date to "ongoing"

## Job 2: Cluster Tasks Due Jan 10-11

After executing verdicts, scan todo.csv for tasks due today or tomorrow. Group by:
- **Human-only** (Minh must do): IRL, decisions, external people
- **Agent-assisted** (Desktop + Minh): research, writing, coordination
- **Agent-grindable** (CC can do): infra, automation, file operations

Output a prioritized checklist for Claudesday.

## Execution Notes
- Use subagents if helpful for parallel CSV operations
- Log progress to scratchpad
- Don't modify Daily Notes (Desktop will handle)
