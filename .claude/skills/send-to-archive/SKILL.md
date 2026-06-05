---
name: send-to-archive
description: Archive files and folders by moving them to the repo's root `archive/` directory. Use when asked to archive, deprecate, or retire files/skills/configs. Also use when encountering obvious orphan/duplicate/temp files during other work — delete those directly unless unsure, in which case archive and report.
---

# Send to Archive

## Convention

All repos in the ehoy ecosystem (ehoy, carnie-the-carnifex, peter-bot) use a single `archive/` directory at the repo root.

**Never create `_archived/` subfolders.** All archival goes to root `archive/`.

## Rules

### Files and folders → `archive/`

Move to `archive/` mirroring the original path from repo root:

```
# Original location          → Archive location
skills/old-skill/             → archive/skills/old-skill/
.claude/skills/deprecated/    → archive/.claude/skills/deprecated/
tasks/task-files/TASK-042.md  → archive/tasks/task-files/TASK-042.md
config/old-config.yaml        → archive/config/old-config.yaml
```

The mirrored path preserves context about where the file originally lived.

### CSV/database records → stay in-place

Task rows move between `tasks/todo.csv` and `tasks/done/todo-done.csv`. Task files move from `tasks/task-files/` to `tasks/done/task-files-done/`. These are record-level state changes, not filesystem archival. Don't relocate the done/ directory.

### When to archive vs delete vs leave alone

**By default: only archive when Minh explicitly asks.** Don't touch files proactively unless they fall into the categories below.

**Examples of what to do:**

| Situation | Action | Example |
|-----------|--------|---------|
| Minh says "archive this skill" | Archive | `mv skills/old-skill/ archive/skills/old-skill/` |
| Minh says "clean up this folder" | Archive things that look inactive, report what you moved | "Archived: `config/old-setup.yaml` → `archive/config/old-setup.yaml`" |
| You find a `tmp_*` file while doing other work | Delete it | `rm tasks/tmp_kn_4q3z.csv` (stale copy of todo.csv) |
| You find an exact duplicate of an existing file | Delete the duplicate | `rm scripts/task_manager_backup.py` (identical to `scripts/task_manager.py`) |
| You find an empty directory with no purpose | Delete it | `rmdir archive/skills/` (empty) |
| You see a file that seems old but you're not sure | **Don't touch it.** Mention it if relevant to current work | "Noticed `scripts/plaid_chase.py` — looks unused, want me to archive?" |
| You encounter build artifacts / cache | Delete | `rm -rf __pycache__/`, `rm *.pyc` |

**Always report** what you archived or deleted. One line per item:
```
Archived: skills/old-skill/ → archive/skills/old-skill/
Deleted: tasks/tmp_kn_4q3z.csv (stale copy of todo.csv)
```

**When uncertain: ask, don't archive.** The archive should be intentional, not a dumping ground for "maybe not needed."

## Cross-repo consistency

This convention applies identically across ehoy, carnie-the-carnifex, and peter-bot. The `archive/` path mirrors each repo's own structure (ehoy skills are at `.claude/skills/` so they archive to `archive/.claude/skills/`; carnie/peter skills are at `skills/` so they archive to `archive/skills/`).
