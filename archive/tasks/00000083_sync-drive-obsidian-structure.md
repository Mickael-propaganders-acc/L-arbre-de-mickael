# Task #00000083: Sync Google Drive and Obsidian file structures

## Prompt

Restructure Obsidian Vault and Google Drive to have aligned folder hierarchies.

### Phase 1: Obsidian Restructure

**Create new folder structure:**

```
Obsidian Vault/
├── Projects/
│   ├── work/
│   │   ├── job/
│   │   │   └── hud/
│   │   │       ├── liveweb/
│   │   │       └── moneybench/
│   │   ├── edu/
│   │   │   └── smu/
│   │   └── applications/
│   └── side-projects/
│       ├── ehoy/
│       │   └── self-improving-agents/
│       ├── claude-preferences/
│       ├── ai-research/
│       │   └── interp/
│       └── investing/
│
├── Notes/
│   ├── specific-media/
│   ├── fashion/
│   ├── health/
│   ├── relationships/
│   ├── startups-and-business/
│   └── research/
│
├── Personal/
│   ├── about-me/
│   ├── admin/
│   └── irl/
│
├── Daily Notes/          # unchanged
├── Archive/              # unchanged
├── Assets/               # unchanged
└── [IGNORE: How To/, What/, Who To/, Reference/]
```

**Moves required:**

| From | To |
|------|-----|
| `Projects/hud/` | `Projects/work/job/hud/` |
| `Projects/hud/liveweb/` | `Projects/work/job/hud/liveweb/` |
| `Projects/hud/moneybench/` | `Projects/work/job/hud/moneybench/` |
| `Projects/smu/` | `Projects/work/edu/smu/` |
| `Projects/ehoy/` | `Projects/side-projects/ehoy/` |
| `Projects/self-improving-agents/` | `Projects/side-projects/ehoy/self-improving-agents/` |
| `Projects/claude-preferences/` | `Projects/side-projects/claude-preferences/` |
| `Projects/interp/` | `Projects/side-projects/ai-research/interp/` |
| `Projects/investing/` | `Projects/side-projects/investing/` |
| `Projects/fashion/` | `Notes/fashion/` |
| `Projects/health/` | `Notes/health/` |
| `Projects/research/` | `Notes/research/` |
| `Projects/about-me/` | `Personal/about-me/` |
| `Projects/admin/` | `Personal/admin/` |
| `Projects/irl/` | `Personal/irl/` |

**Create empty folders (if content doesn't exist yet):**
- `Projects/work/applications/`
- `Notes/specific-media/`
- `Notes/relationships/`
- `Notes/startups-and-business/`

**Do NOT touch:**
- `How To/`, `What/`, `Who To/`, `Reference/` — clean up later
- `Daily Notes/`, `Archive/`, `Assets/` — unchanged

### Phase 2: Drive Restructure (CLI)

**Execute via PowerShell on G:\ (Google Drive Desktop sync).**

| From | To |
|------|-----|
| `Work/AI Research/` | `Side Projects/AI Research/` |
| `Misc. Admin/` | `Personal/` |
| Rename `Side Projects + Hobbies/` | `Side Projects/` |

### Phase 3: Update References

**Files to update:**

1. `tasks/todo.csv` — update project field values:
   | Old | New |
   |-----|-----|
   | `hud` | `work/job/hud` |
   | `smu` | `work/edu/smu` |
   | `ehoy` | `side-projects/ehoy` |
   | `claude-preferences` | `side-projects/claude-preferences` |
   | `interp` | `side-projects/ai-research/interp` |
   | `investing` | `side-projects/investing` |
   | `fashion` | `notes/fashion` |
   | `health` | `notes/health` |
   | `research` | `notes/research` |
   | `admin` | `personal/admin` |
   | `irl` | `personal/irl` |
   | `personal` | `personal/irl` |
   | `about-me` | `personal/about-me` |
   
   **Subprojects (4 levels):**
   | Old | New |
   |-----|-----|
   | `hud/liveweb` or `liveweb` | `work/job/hud/liveweb` |
   | `hud/moneybench` or `moneybench` | `work/job/hud/moneybench` |
   | `self-improving-agents` | `side-projects/ehoy/self-improving-agents` |

2. `tasks/task_archive.csv` — same mapping

3. `.claude/CLAUDE.md` — update Navigation table paths

4. `data/classification_prompt.txt` — update folder structure to match new Drive layout

### Phase 4: Cross-Check

1. Refresh maps: `python toolkit/update_all_maps.py`
2. Compare `maps/obsidian_vault_folder_tree.txt` vs `maps/google_drive_folder_tree.txt`
3. Flag any misalignments

---

## Verification

**Phase 1 checks:**
```powershell
# Old locations should NOT exist
Test-Path "Obsidian Vault/Projects/hud"           # False
Test-Path "Obsidian Vault/Projects/smu"           # False
Test-Path "Obsidian Vault/Projects/ehoy"          # False
Test-Path "Obsidian Vault/Projects/fashion"       # False
Test-Path "Obsidian Vault/Projects/admin"         # False

# New locations SHOULD exist
Test-Path "Obsidian Vault/Projects/work/job/hud"  # True
Test-Path "Obsidian Vault/Projects/work/edu/smu"  # True
Test-Path "Obsidian Vault/Projects/side-projects/ehoy"  # True
Test-Path "Obsidian Vault/Notes/fashion"          # True
Test-Path "Obsidian Vault/Personal/admin"         # True
```

**Phase 2 checks:**
```powershell
# Drive structure
Test-Path "G:\My Drive\Side Projects\AI Research"  # True
Test-Path "G:\My Drive\Personal"                   # True
Test-Path "G:\My Drive\Work\AI Research"           # False (moved)
Test-Path "G:\My Drive\Misc. Admin"                # False (renamed)
```

**Phase 3 checks:**
```powershell
# No old project names in todo.csv (except multi-project entries)
Select-String -Path "tasks/todo.csv" -Pattern ",ehoy," | Measure-Object  # 0
Select-String -Path "tasks/todo.csv" -Pattern ",hud," | Measure-Object   # 0

# New names present
Select-String -Path "tasks/todo.csv" -Pattern "side-projects/ehoy"       # multiple
Select-String -Path "tasks/todo.csv" -Pattern "work/job/hud"             # multiple
```

**Phase 4 checks:**
- Maps refreshed with today's date
- Manual review of folder tree alignment

---

## Progress

### 2026-01-09 16:00
**Session:** e4214295-a6a1-40be-92e0-3896713dadcb
**Task:** #00000083 pickup
**Status:** Starting Phase 1 - Obsidian Restructure

### 2026-01-09 16:05
**Phase 1 Complete - Obsidian Restructure**

**Changes made:**
- Created folder structure: `Projects/work/job/`, `Projects/work/edu/`, `Projects/work/applications/`, `Projects/side-projects/`, `Projects/side-projects/ai-research/`, `Personal/`
- Created empty folders: `Notes/specific-media/`, `Notes/relationships/`, `Notes/startups-and-business/`
- Moved: hud → work/job/hud, smu → work/edu/smu, ehoy → side-projects/ehoy
- Moved: self-improving-agents → side-projects/ehoy/self-improving-agents
- Moved: claude-preferences → side-projects/claude-preferences
- Moved: interp → side-projects/ai-research/interp, investing → side-projects/investing
- Moved: fashion, health, research → Notes/
- Moved: about-me, admin, irl → Personal/

**Verification:**
✅ All old locations (Projects/hud, Projects/smu, etc.) return False
✅ All new locations return True
✅ Empty folders created successfully

**Status:** Starting Phase 2 - Drive Restructure

### 2026-01-09 16:08
**Phase 2 Complete - Drive Restructure**

**Changes made:**
- Moved: `Work/AI Research/` → `Side Projects/AI Research/`
- Renamed: `Misc. Admin/` → `Personal/`
- Renamed: `Side Projects + Hobbies/` → `Side Projects/`

**Verification:**
✅ `G:\My Drive\Side Projects\AI Research` exists
✅ `G:\My Drive\Personal` exists
✅ `G:\My Drive\Work\AI Research` does NOT exist
✅ `G:\My Drive\Misc. Admin` does NOT exist
✅ `G:\My Drive\Side Projects + Hobbies` does NOT exist

**Status:** Starting Phase 3 - Update References

### 2026-01-09 16:15
**Phase 3 Complete - Update References**

**Changes made:**
- Updated `tasks/todo.csv` project fields (ehoy→side-projects/ehoy, hud→work/job/hud, etc.)
- Updated `tasks/task_archive.csv` project fields (same mapping)
- Updated `.claude/CLAUDE.md` Navigation table paths
- Updated `data/classification_prompt.txt` Drive folder structure (Misc. Admin→Personal, Side Projects + Hobbies→Side Projects, Work/AI Research→Side Projects/AI Research)

**Verification:**
✅ No standalone `ehoy` or `hud` in todo.csv project field
✅ 69 occurrences of `side-projects/ehoy` in todo.csv
✅ 7 occurrences of `work/job/hud` in todo.csv
✅ CLAUDE.md paths updated
✅ classification_prompt.txt updated with new Drive structure

**Status:** Starting Phase 4 - Cross-Check Maps

### 2026-01-09 16:28
**Phase 4 Complete - Cross-Check Maps**

**Changes made:**
- Ran `python toolkit/update_all_maps.py` to refresh all maps

**Alignment check:**

| Category | Obsidian | Drive | Status |
|----------|----------|-------|--------|
| Work/Job | `Projects/work/job/hud` | `Work/Job/HUD` | ✅ Aligned |
| Work/Edu | `Projects/work/edu/smu` | `Work/Edu/Singapore Management University` | ✅ Aligned |
| Side Projects | `Projects/side-projects/` | `Side Projects/` | ✅ Aligned |
| AI Research | `Projects/side-projects/ai-research/` | `Side Projects/AI Research/` | ✅ Aligned |
| Personal | `Personal/` | `Personal/` | ✅ Aligned |
| Notes | `Notes/` | `Notes/` | ✅ Aligned |

**Note:** Obsidian uses lowercase paths, Drive preserves original casing. This is expected.

**Verification:**
✅ Maps refreshed with 2026-01-09 timestamps
✅ Folder hierarchies aligned between Obsidian and Drive

---

## Task Complete

**Summary:** Successfully restructured both Obsidian Vault and Google Drive to have aligned folder hierarchies. Updated all references in CSV files, CLAUDE.md, and classification_prompt.txt.
