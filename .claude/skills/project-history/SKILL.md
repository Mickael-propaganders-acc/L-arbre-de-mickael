---
name: project-history
description: Project changelog lookup. Auto-invoke for "show history for [project]", "what changed in [project]", "changelog for [project]", "project history", or when reviewing what work has been done on a specific project.
---

# Project History

*Trigger: "show history for [project]", "what changed in [project]", "changelog for [project]"*

Filter `tasks/task_archive.csv` by the `project` field.

## Format

For each matching row, output:
```
- [done_session] #ID: title — notes
```

Link to Daily Note `[[done_session]]` for detailed context.

## Example

User: "Show history for ehoy"

```
- 2026-01-08 #91: Clean up session notes — Deduplicated logging instructions, State-Tool as canary
- 2026-01-07 #88: Telegram export automation — Working via Telethon, cron scheduled
- 2026-01-06 #85: Agent pilot launch — First parallel agent workflow
```

## Notes

- Archive is the source of truth for project history
- Project README changelogs have been deprecated in favor of this
- For details on any entry, check the linked Daily Note
- Spontaneous work (not from todo) also appears here if substantive
