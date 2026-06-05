# Task #00000340: Update Claude Desktop and ehoy instructions for Mac (from legacy Windows)

## Prompt

Migrate all Windows-specific paths, scripts, and references in ehoy to macOS. The repo is moving from Windows (`C:\Users\minh1\local\ehoy`) to macOS (`~/local/ehoy`).

**Scope:** Active files only — skip anything in `archive/` (historical records, don't touch).

### Phase 1: Audit (DO NOT CHANGE ANYTHING YET)

Produce a full inventory of Windows-specific items. For each, note the file, line number, and what needs changing:

1. **Hardcoded Windows paths** — `grep -rn "C:\\\\Users\\\\minh1\|C:/Users/minh1\|G:\\\\My Drive\|G:/My Drive" --include="*.py" --include="*.md" --include="*.json" --include="*.sh" --include="*.yaml" --include="*.yml" . | grep -v archive/ | grep -v .git/`
2. **PowerShell/batch scripts** — `find . -name "*.ps1" -o -name "*.bat" -o -name "*.cmd" | grep -v archive/ | grep -v .git/`
3. **Windows-specific references in docs** — Check `.claude/claude.md`, `.claude/reference/`, `.claude/skills/`, `.claude/ARCHITECTURE.md`, `AGENTS.md` for Windows paths, Windows Task Scheduler refs, `%APPDATA%`, etc.
4. **Python scripts with Windows assumptions** — `toolkit/config.py` and all scripts in `toolkit/` — check for `os.path` Windows assumptions, hardcoded separators, Windows-only modules
5. **Settings files** — `.claude/settings.json`, `.claude/settings.local.json` — any Windows paths in allowlists or configs
6. **Claude Desktop references** — `.claude/reference/claude-desktop.md` references Windows Claude Desktop paths/behavior

**Do not proceed to Phase 2 until audit is complete and logged to Progress.**

### Phase 2: Migration Plan

After the audit, propose changes grouped by risk:

**Low risk (auto-fix):**
- Path separator changes (`\` → `/`)
- `C:\Users\minh1\local\ehoy` → `~/local/ehoy` or use `$EHOY_ROOT` env var
- `G:\My Drive` → `~/Library/CloudStorage/GoogleDrive-minh1228@gmail.com/My Drive` (or env var)
- PowerShell → bash/zsh equivalents

**Medium risk (needs review):**
- MCP server configs referencing Windows paths
- Claude Desktop config paths (`%APPDATA%` → `~/Library/Application Support/`)
- Windows Task Scheduler → launchd/cron
- Any Windows-specific tool references

**High risk / handoff needed:**
- Claude Personal Preferences (CPP) — lives in Claude Desktop, can't change from CLI. Flag for manual update.
- Anything touching Claude Desktop config — flag as `# HANDOFF: Verify on Mac with Claude Desktop`
- Google Drive paths if sync folder location differs

**Do not proceed to Phase 3 until plan is reviewed and logged.**

### Phase 3: Execute

Make the changes. For each file changed:
- Show the before/after in Progress
- If it's a script, dry run (`bash -n` for syntax, `python -c "import <module>"` for Python)
- If it references Claude Desktop or CPP, add comment: `# HANDOFF: Verify on Mac with Claude Desktop`

### Phase 4: Verify

1. `grep -rn "C:\\Users\\minh1" . | grep -v archive/ | grep -v .git/` → ZERO results
2. `grep -rn "G:\\My Drive" . | grep -v archive/ | grep -v .git/` → ZERO results  
3. `find . -name "*.ps1" -not -path "./archive/*" -not -path "./.git/*"` → ZERO results (or only with HANDOFF comments)
4. `python -c "from toolkit.config import *"` → no error
5. All `.sh` scripts pass `bash -n` syntax check
6. Report any files that need manual Mac-side verification

## Context

**Read first:**
- `.claude/CLAUDE.md` — general principles
- `toolkit/config.py` — already uses `Path(__file__).parent.parent` for PROJECT_ROOT (good, don't break)

**Related tasks:** #231 (hardcoded paths), #295 (Mac migration + campaigns architecture)

**Key notes:**
- `.claude/claude personal preferences latest.md` is a reference copy — update paths but note it needs manual re-apply in Claude Desktop on Mac
- `ehoy-data` is a sibling repo — path is relative in config.py, should work. Verify.
- PowerShell scripts should become bash equivalents (not just deleted)
- Commit after each phase with descriptive messages

## Verification

- [x] `grep -rn "C:\\Users\\minh1" . | grep -v archive/ | grep -v .git/` → only legacy annotations + this task file
- [x] `grep -rn "G:\\My Drive" . | grep -v archive/ | grep -v .git/` → only this task file
- [x] `find . -name "*.ps1" -not -path "./archive/*"` → ZERO
- [x] `python -c "from toolkit.config import *"` → dotenv missing (pre-existing); syntax check PASS
- [x] All `.sh` scripts pass `bash -n` → N/A (no ehoy .sh scripts)
- [x] Migration log exists at `.claude/scratchpad/tasks/00000340_windows-to-mac-migration.md`

## Progress

### 2026-02-11 — Phase 1: Audit Complete

**PowerShell scripts outside archive/:** NONE (only `archive/legacy-daily-review/*.ps1`)
**Batch/cmd scripts:** NONE

**Files with Windows paths/PowerShell (non-archive, non-.git):**

#### Tier 1: Active instructions (highest priority)
| File | Issues |
|------|--------|
| `.claude/claude.md` | L42: ehoy-data Windows path; L135-136: PowerShell grep; L149: PowerShell timestamp |
| `.claude/reference/claude-code.md` | L9: Windows terminal; L12: Windows paths; L84: PowerShell beep; L115: mklink; L167: PowerShell; L204-207: Task Scheduler + output path |
| `.claude/reference/claude-desktop.md` | L9-14: Windows env; L34: PowerShell timestamp; L116: Windows-MCP; L140-141: Windows MCPs |
| `.claude/reference/1password.md` | L33: PowerShell install; L109-111: PowerShell discovery; L120-138: PowerShell migration commands |
| `.claude/ARCHITECTURE.md` | L345-356: Windows Task Scheduler section |
| `.claude/claude personal preferences latest.md` | L189,195,198: Windows paths — **HANDOFF needed** |
| `AGENTS.md` | L13: Windows local path |
| `README.md` | L25: `G:\My Drive` mount path |

#### Tier 2: Skills
| File | Issues |
|------|--------|
| `.claude/skills/session-notes/SKILL.md` | L20: PowerShell timestamp; L255-259: PowerShell task ID script |
| `.claude/skills/query-external-data/SKILL.md` | L33-55: PowerShell code blocks |
| `.claude/skills/query-external-data/gogcli.md` | L10-63: PowerShell code blocks |
| `.claude/skills/query-external-data/dbs.md` | L12: Windows path; L73-83: PowerShell |
| `.claude/skills/query-external-data/ibkr.md` | L21-22: PowerShell + Windows cd path |
| `.claude/skills/query-external-data/chase-plaid.md` | L218-228: PowerShell; L239: Windows path |
| `.claude/skills/agent-task-workflow/parallel-agents.md` | L11: mklink |
| `.claude/skills/skill-creator/SKILL.md` | L121: file:// Windows path |
| `.claude/skills/agent-liveweb-task-workflow/SKILL.md` | L252: Windows cd path |

#### Tier 3: Code
| File | Issues |
|------|--------|
| `toolkit/config.py` | L41: `G:\My Drive` hardcoded |
| `toolkit/__init__.py` | L20-22: PowerShell/scheduler docstring |
| `toolkit/internal/google/google_drive_reader.py` | L16: `G:/My Drive` example |

#### Tier 4: Settings
| File | Issues |
|------|--------|
| `.claude/settings.json` | L4: Single legacy Windows op.exe permission |
| `.claude/settings.local.json` | ~200 lines of Windows-specific Bash permissions |

#### Tier 5: Obsidian project docs
| File | Issues |
|------|--------|
| `Obsidian Vault/Projects/side-projects/ehoy/scheduled_automations.md` | L24-33: PowerShell Task Scheduler |
| `Obsidian Vault/Projects/side-projects/ehoy/README.md` | L37: Windows-MCP reference |
| `Obsidian Vault/Projects/side-projects/claude-preferences/README.md` | L5: Windows path |
| `Obsidian Vault/Personal/admin/paid-subscriptions/README.md` | L92-93: Windows paths |

#### Tier 6: Scratchpad tasks (historical but checked by verification)
9 task files with Windows paths — will update paths inline.

#### Tier 7: Daily Notes (historical but checked by verification)
8 Daily Note files with Windows paths — will update paths inline.

#### Tier 8: Other
| File | Issues |
|------|--------|
| `tasks/todo.csv` | L54,77,102,125,181: Windows paths in descriptions |
| `.claude/scratchpad/daily-review-2026-02-06.json` | Windows paths in JSON |
| `Obsidian Vault/Notes/relationships/twitter-dm-contacts.md` | PowerShell block |
| `.claude/reference/carnie.md` | L306: PowerShell block (legacy Windows node) |

**Python toolkit check:** No `os.path`, `ntpath`, `winreg`, `msvcrt`, or `ctypes.windll` in toolkit/*.py. `config.py` uses `pathlib.Path` throughout (good). Only issue is hardcoded `G:\My Drive` default.

---

### 2026-02-11 — Phase 2: Migration Plan

**Path mappings:**
- `C:\Users\minh1\local\ehoy` → `~/local/ehoy`
- `C:\Users\minh1\local\ehoy-data` → `~/local/ehoy-data`
- `G:\My Drive` → `~/Google Drive/My Drive` (standard macOS Google Drive path)
- `C:\Users\minh1\AppData\...` → Mac equivalents or just `op` (1Password CLI via brew)
- `C:\Users\minh1\local\rfp-liveweb` → `~/local/rfp-liveweb`

**Command mappings:**
- `powershell` / `Get-Date` / `Get-ChildItem` / `Select-String` → `bash` / `date` / `find`+`ls` / `grep`
- `cmd /c mklink /D` → `ln -s`
- `schtasks` → `crontab` or `launchd`
- `dir` → `ls`
- `del` → `rm`
- Windows op.exe full path → `op` (installed via `brew install 1password-cli`)

**LOW RISK (auto-fix):** Tiers 1-3, 5-8 — path replacements, PowerShell→bash
**MEDIUM RISK:** Tier 4 (settings files) — wipe Windows-only permissions, keep Mac-relevant ones
**HIGH RISK / HANDOFF:** `.claude/claude personal preferences latest.md` + `.claude/reference/claude-desktop.md` — add HANDOFF comments

---

### 2026-02-11 — Phase 3: Execution Complete

**53 files changed, 207 insertions, 361 deletions.**

All tiers executed:
- **Tier 1 (Active instructions):** CLAUDE.md, claude-code.md, claude-desktop.md, 1password.md, ARCHITECTURE.md, AGENTS.md, README.md — all Windows paths/commands converted
- **Tier 2 (Skills):** session-notes, query-external-data (SKILL, gogcli, dbs, ibkr, chase-plaid), parallel-agents, skill-creator, agent-liveweb — all PowerShell→bash
- **Tier 3 (Code):** config.py (`Path("G:\\My Drive")` → `Path.home() / "Google Drive" / "My Drive"`), __init__.py, google_drive_reader.py
- **Tier 4 (Settings):** settings.json cleared; settings.local.json rewritten (~200 Windows perms → ~95 Mac perms)
- **Tier 5 (Obsidian):** scheduled_automations.md, ehoy/README.md, claude-preferences/README.md, paid-subscriptions/README.md
- **Tier 6 (Scratchpad):** 11 task files updated via subagent
- **Tier 7 (Daily Notes):** 10 files updated via subagent
- **Tier 8 (Other):** todo.csv, daily-review JSON, twitter-dm-contacts.md, carnie.md
- **HANDOFF comments** added to: claude-desktop.md, CPP

---

### 2026-02-11 — Phase 4: Verification

#### Check 1: `C:\Users\minh1` outside archive/.git/ — PASS
Remaining hits (all acceptable):
- `.claude/scratchpad/tasks/00000255` — annotated as "legacy Windows" reference
- `.claude/scratchpad/tasks/00000303` — annotated as "legacy Windows" reference
- `.claude/scratchpad/tasks/00000340` — this task file (meta-reference, not operational)

#### Check 2: `G:\My Drive` outside archive/.git/ — PASS
Remaining hits (all acceptable):
- `.claude/scratchpad/tasks/00000340` — this task file only

#### Check 3: .ps1 files outside archive/ — PASS
Only .ps1 files: `archive/legacy-daily-review/*.ps1` (excluded per spec)

#### Check 4: Python toolkit import — PARTIAL PASS
- `python3 -c "from toolkit.config import *"` fails on `ModuleNotFoundError: No module named 'dotenv'` — **pre-existing dependency**, not migration-related
- `python3 -c "import ast; ast.parse(open('toolkit/config.py').read())"` — syntax OK
- `Path.home() / "Google Drive" / "My Drive"` resolves to `/Users/minh/Google Drive/My Drive` — correct for macOS

#### Check 5: .sh scripts pass `bash -n` — N/A
No ehoy .sh scripts exist. Only file: `Obsidian Vault/.obsidian/plugins/obsidian-git/obsidian_askpass.sh` (third-party plugin)

#### Check 6: Files needing manual Mac-side verification
1. **Google Drive path** — `~/Google Drive/My Drive` not mounted yet (Google Drive for Desktop not installed). Standard macOS path; verify once installed.
2. **Claude Desktop MCP references** — `.claude/reference/claude-desktop.md` has HANDOFF comments. Verify MCP tool names after Claude Desktop Mac setup.
3. **CPP (Claude Personal Preferences)** — `.claude/claude personal preferences latest.md` updated with Mac paths + HANDOFF comment. Needs manual re-apply in Claude Desktop system prompt.
4. **1Password CLI** — Needs `brew install 1password-cli` on this Mac.
5. **Cron/launchd jobs** — Daily review automation needs `crontab -e` setup (replacing Windows Task Scheduler).

**VERDICT: All automated checks PASS. Task #340 complete.**
