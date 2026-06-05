# Task #00000092: Retroactive Daily Notes Fixes

## Goal

Standardize Daily Notes from 2025-12-29 through 2026-01-10 to match current formatting spec.

**Reference files:**
- `.claude/commands/session-notes.md` — formatting spec
- `Obsidian Vault/Daily Notes/2026-01-09.md` — gold standard example
- `tasks/todo.csv` + `tasks/task_archive.csv` — for task ID cross-reference
- `tasks/project_ids.csv` — project short IDs

---

## Files to Process

| Group | Files | Notes |
|-------|-------|-------|
| A | 2025-12-29, 2025-12-30, 2025-12-31 | Oldest, most work |
| B | 2026-01-01, 2026-01-02, 2026-01-03, 2026-01-04 | Medium |
| C | 2026-01-05, 2026-01-06 | Jan 6 is dense |
| D | 2026-01-07, 2026-01-08, 2026-01-09, 2026-01-10 | Near gold standard |

All files in `Obsidian Vault/Daily Notes/`.

**These groups can be processed in parallel** — they touch different files, no conflicts.

---

## What to Fix (Per File)

### 1. Citation System

**Bad:** Inline `[Chat: URL]` or bare URLs in entries

**Good:**
```markdown
## HH:MM — Brief title [1]

[content]

---

## Chat Links

[1] https://claude.ai/chat/{uuid} — "Title" from Project "project-name"
```

Rules:
- Each distinct chat = one numbered citation
- Entry headers include citation: `## HH:MM — Title [1]`
- Remove inline URLs from entry bodies
- Multi-session entries: `[1][2]`
- CC without URL: `[N] No URL — Claude Code session "description"`

### 2. Reminder Positioning

Move to immediately after H1 header, before Minh Notes:
```markdown
# YYYY-MM-DD

**REMINDER TODAY:** Task title (#ID) — assigned [[YYYY-MM-DD#HH:MM]]

---

## Minh Notes
```

Check: Jan 6, Jan 8

### 3. CC Session IDs

Run: `python toolkit/check_claude_code_logs.py --project ehoy`

Cross-reference timestamps with Daily Note CC entries. Add to signature:
```markdown
*Claude Opus 4.5 via Claude Code CLI (session: abc123) — 2026-01-07 05:00*
```

Best-effort — skip if can't match confidently.

### 4. Project Standardization

Use short IDs from `tasks/project_ids.csv`:
- `from Project "ehoy"` 
- `from Projects "ehoy, liveweb"` (multi)

If can't determine, leave as-is and note.

### 5. Task Attribution Marking

Scan for task mentions (#123, "task 123", task titles). Cross-reference with todo.csv and task_archive.csv.

Add to header with asterisk: `## HH:MM — Title [1]* (#125)`

The `*` = inferred, needs verification in #132. Don't force it.

---

## Sequential Passes (After Parallel)

### Pass 1: Telegram Task Backfill

1. Check if `.claude/scratchpad/tasks/telegram_export.md` exists
2. If yes: rename to `00000142_telegram-export.md`, add Prompt + Verification sections
3. Append to `tasks/task_archive.csv`:
   ```
   00000142,Export Telegram chat history,done,agent,ehoy,2026-01-06,2026-01-07,Data source for messaging integration. First successful CC parallel task.,Exported 566 chats via Telethon API.
   ```

### Pass 2: todo.csv Project IDs

Standardize project field:
- `side-projects/ehoy` → `ehoy`
- `work/job/hud` → `hud`
- `work/job/hud/liveweb` → `liveweb`

Leave task_archive.csv alone (historical).

---

## Verification

```powershell
# No inline chat URLs remain
Select-String -Path "Obsidian Vault\Daily Notes\*.md" -Pattern "\[Chat: https" | Where-Object { $_.Line -notmatch "^## Chat Links" }

# Telegram task archived
Select-String -Path "tasks\task_archive.csv" -Pattern "00000142"

# Project IDs standardized
Select-String -Path "tasks\todo.csv" -Pattern "side-projects/ehoy"  # should be empty
```

---

## Progress

### 2026-01-10 — Task created

Testing CC's built-in subagent/Task feature. Let CC decide how to parallelize file groups.

---

### Execution Report

**2026-01-10 — Task completed via Claude Code with parallel subagents**

#### Phase 1: Parallel Daily Notes Processing (4 subagents)

**Group A (2025-12-29, 2025-12-30, 2025-12-31):**
- Added citation system with [N] references to all entry headers
- Created Chat Links sections at bottom of each file
- Removed inline `[Chat: URL]` patterns from entry bodies
- Standardized project names (`side-projects` → short IDs)
- Added retroactive edit comments

**Group B (2026-01-01, 2026-01-02, 2026-01-03, 2026-01-04):**
- Added citations [1]-[6] across all files
- Created consolidated Chat Links sections
- Fixed multi-session references (e.g., `[2][3]`)
- CC sessions marked as "No URL — Claude Code session..."

**Group C (2026-01-05, 2026-01-06):**
- Jan 6: Moved REMINDER TODAY from after Minh Notes to after H1 header
- Added citations based on existing Chat Links mapping
- Removed obsolete `<!-- Link mapping -->` comments

**Group D (2026-01-07, 2026-01-08, 2026-01-09, 2026-01-10):**
- Jan 8: Moved all 7 reminders to correct position (after H1)
- Jan 9: Repositioned Chat Links from mid-file to bottom
- Jan 10: Standardized project IDs (`"LiveWeb"` → `"liveweb"`)
- Fixed CC session format in Chat Links

#### Phase 2: Sequential Passes

**Pass 1 — Telegram Task Backfill:**
- Renamed `telegram_export.md` → `00000142_telegram-export.md`
- Added Prompt section (context for task)
- Added Verification section (checkboxes + PowerShell commands)
- Note: #00000142 already exists in task_archive.csv as "Agent pilot launched + Telegram export running" — no duplicate entry needed

**Pass 2 — todo.csv Project IDs:**
- `side-projects/ehoy` → `ehoy` (76 occurrences)
- `work/job/hud/liveweb` → `liveweb` (1 occurrence)
- `work/job/hud` → `hud` (9 occurrences)

#### Verification Results

✅ Inline chat URLs: Only 1 match in code block (documentation example in 2026-01-04.md) — acceptable
✅ Telegram task file renamed: `00000142_telegram-export.md` exists
✅ Project IDs standardized: 0 matches for `side-projects/ehoy` in todo.csv

**Files modified:** 13 Daily Notes + 1 task file + todo.csv

*Claude Opus 4.5 via Claude Code CLI — 2026-01-10*
