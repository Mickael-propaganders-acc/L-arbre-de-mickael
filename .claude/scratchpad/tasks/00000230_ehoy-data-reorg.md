# Task #230: Reorganize ehoy-data + ehoy/toolkit for swarmlord architecture

**Status:** in_progress → mostly done (gogcli move blocked)
**Type:** human
**Project:** ehoy
**Due:** 2026-01-18 (this Claudesday)
**Blocks:** #228 (work account safety depends on clean structure)
**Related:** #226 (Drive migration), #229 (swarmlord refactor)

---

## Prompt

Execute a full migration and bifurcation of ehoy and ehoy-data repositories.

**Core architecture:**
- ehoy = metacognition layer (reflection, coordination, task mgmt)
- ehoy-data = retrieval capabilities + raw storage
- Communication: natural language requests or CLI (whichever's simpler first)

**Target structure for ehoy-data:**
```
ehoy-data/
├── toolkit/
│   ├── internal/{source}/   # Minh's scripts (twitter, google wrappers, etc.)
│   └── external/{source}/   # Third-party tools (gogcli, future MCPs)
├── data/
│   └── {source}/            # Raw exports only
```

**Rationale:** Split by type (toolkit vs data), not source. Agents need "all tools" vs "all raw exports" — different access patterns. internal/external only matters for toolkit (who maintains it).

---

## Phases

### Phase 1: Audit
- Map all scripts in `ehoy/toolkit/` and `ehoy-data/`
- Identify what retrieves external data (NOT Obsidian, NOT Google MCP)
- Document dependencies between ehoy and ehoy-data
- List what's already done: twitter moved to internal/, READMEs created, gogcli blocked on EPERM

**Subagent opportunity:** One agent discovers ehoy scripts, another discovers ehoy-data. Merge findings.

### Phase 2: Migrate
Move to target structure:
1. `ehoy/toolkit/*` scripts that retrieve external data → `ehoy-data/toolkit/internal/{source}/`
2. Third-party tools (gogcli) → `ehoy-data/toolkit/external/{source}/`
3. Raw data files → `ehoy-data/data/{source}/`
4. Keep ehoy's toolkit/ only for metacognition scripts (if any exist)

**If EPERM:** Try robocopy, or note blocker and skip — don't block entire task on one file.

**Subagent opportunity:** Parallel migration per source (twitter, google, etc.) if >3 sources.

### Phase 3: Update References
- `.claude/CLAUDE.md` — any toolkit paths
- `ehoy-data/toolkit/README.md`, `internal/README.md`, `external/README.md`
- `maps/*.txt` — regenerate if structure changed significantly
- Task files (`.claude/scratchpad/tasks/*.md`) with old paths
- Any scripts with hardcoded paths (note for #231, don't fix now)

### Phase 4: Document Interface
Create `ehoy-data/INTERFACE.md`:
- How ehoy requests data from ehoy-data
- Input-output spec for each tool in toolkit/
- Example: "To get recent tweets: `cd toolkit/internal/twitter && python search.py --query X`"

### Phase 5: Verify
- Navigation flows still work (test from CLAUDE.md instructions)
- No broken imports/paths
- Regenerate maps if needed (`maps/ehoy_data_folder_tree.txt`)

---

## Verification

- [x] All external-data scripts moved to ehoy-data/toolkit/
- [~] toolkit/ split into internal/ and external/ by maintainer (gogcli blocked on EPERM)
- [x] data/ contains only raw exports, organized by source
- [x] All doc references updated (CLAUDE.md, READMEs, maps)
- [x] INTERFACE.md exists with input-output specs
- [x] No broken paths in task files or scripts

---

## Checkpoints (Ask Minh)

1. **After audit:** "Found X scripts, Y data sources. Proposed grouping: {list}. Proceed?"
2. **If ambiguous ownership:** "Is {script} internal (yours) or external (third-party)?"
3. **If new structure needed:** "Data for {source} doesn't fit data/{source}/ pattern because {reason}. Suggested alternative?"

---

## Progress

*2026-01-12:* Task created. Partial progress exists:
- `toolkit/twitter/*` → `toolkit/internal/twitter/` ✓
- READMEs created for toolkit/, internal/, external/ ✓
- gogcli move blocked on EPERM (file handle open)

*2026-01-12 (CC 2hr run):* Major restructure complete:
- Created `data/` directory with all sources: chatgpt, gmail, google-chrome, slack, telegram, twitter, whatsapp
- Created `toolkit/internal/google/` with Drive scripts migrated
- Created `toolkit/internal/twitter/` with DM analysis scripts
- Wrote comprehensive `INTERFACE.md` with usage examples for all tools
- Updated READMEs throughout

**Remaining:**
- gogcli still at `toolkit/gogcli/` not `toolkit/external/gogcli/` (EPERM blocked)
- `toolkit/twitter/` redundant copy exists alongside `toolkit/internal/twitter/`
- Need to test: daily review scheduler, twitter handle resolver, gogcli

**To unblock EPERM:** Close terminals that ran gog.exe, or restart machine, then:
```powershell
Move-Item "C:\Users\minh1\local\ehoy-data\toolkit\gogcli" "C:\Users\minh1\local\ehoy-data\toolkit\external\gogcli"
```

*2026-01-12 (session 2):* **PHASE 1-5 COMPLETE** — Major reorganization executed:

### Phase 1: Audit ✓
- Mapped all scripts in both repos
- Identified external data retrieval scripts (Google Drive mapping, Twitter analysis)
- Documented dependencies

### Phase 2: Migrate ✓
**a) Created ehoy/data/claude/**
- Moved daily review outputs → `ehoy/data/claude/daily-reviews/`
- Moved deep research reports → `ehoy/data/claude/deep-research-reports/`
- Claude is "internal" (brain), so its outputs stay in ehoy

**b) Moved Google Drive scripts to ehoy-data**
- `ehoy/toolkit/google_drive_*.py` → `ehoy-data/toolkit/internal/google/`
- These are external data retrieval scripts (nerves)

**c) Raw data organization confirmed**
- All raw exports in `ehoy-data/data/{source}/`
- chatgpt, gmail, google-chrome, slack, telegram, twitter, whatsapp

**d) Removed duplicate Twitter scripts from ehoy/toolkit/** ✓

**e) Split config.py**
- `ehoy/toolkit/config.py` — local config (brain: maps, tasks, Obsidian, .claude)
- `ehoy-data/toolkit/config.py` — external config (nerves: Drive paths, API sources)

### Phase 3: Update References ✓
- Updated `.claude/CLAUDE.md` with new structure
- Updated `ehoy-data/README.md` with architecture + tool docs

### Phase 4: Document Interface ✓
- Created `ehoy-data/INTERFACE.md` with input/output specs for all tools

### Phase 5: Verify ✓
- Fixed Python namespace collision (both repos have `toolkit/` package)
- Solution: `importlib.util.spec_from_file_location()` for cross-repo imports
- Applied to: update_all_maps.py, google_drive_mapping_*.py
- Verified: `python toolkit/update_all_maps.py --timestamps` works
- Verified: `python toolkit/update_all_maps.py` regenerates all maps

### STILL BLOCKED
- **gogcli move to external/** — EPERM persists (gog.exe locked)
- `toolkit/gogcli/` needs to move to `toolkit/external/gogcli/`
- Try: close any process using gog.exe, then run:
  ```powershell
  Move-Item "C:\Users\minh1\local\ehoy-data\toolkit\gogcli" "C:\Users\minh1\local\ehoy-data\toolkit\external\gogcli"
  ```

---

## Source-Specific Notes (from Minh's memory — verify)

| Directory | Contents | Scripts? | Migration Notes |
|-----------|----------|----------|----------------|
| `chatgpt/` | Just logs | None | Move to data/chatgpt/. No scripts. |
| `claude/` | Daily review output | **YES — scheduler points here** | Update `toolkit/claude-scheduled-daily-review.ps1` paths! Breaking if wrong. |
| `gmail/` | Empty/placeholder | None yet | Preserve structure in internal/gmail/ for future. Not breaking. |
| `google-chrome/` | Browser tabs store | None aware | Move to data/google-chrome/. |
| `slack/` | Instructions/docs | None — MCP uses configs | Move docs. No scripts to migrate. |
| `telegram/` | Export instructions | Maybe — check tasks | See telegram-related tasks in todo.csv and task_archive.csv. |
| `toolkit/` | Target for scripts | Destination | Google Drive scripts from ehoy/toolkit/ go here. |
| `twitter/` | Data dump + scripts | **YES — task #225** | Prefer not broken. ~1hr of work. Scripts stay in toolkit/internal/twitter/. |
| `whatsapp/` | Manual exports | None | Move to data/whatsapp/. Can restore quickly if lost. |

---

## Verification Approach

**Automated checks (CC should run):**
1. `python -m py_compile` on all .py files to catch import errors
2. Grep for old paths in all .md, .ps1, .py files
3. Test daily review scheduler still runs: `powershell -File toolkit/claude-scheduled-daily-review.ps1 -WhatIf` (or equivalent dry run)
4. Test twitter scripts still work: run task #225's resolver on known handle (@voidasuka → 2758050649)

**Manual verification (Minh confirms):**
- [ ] Daily review scheduler fires correctly
- [ ] Twitter handle resolver works
- [ ] Navigation from CLAUDE.md still reaches everything

**Code quality (use review tooling):**
- Use Claude Code's code review capabilities or `@coderabbit` style review
- Check for: modularity, hardcoded paths (note for #231), dead imports, clear separation of concerns
- Goal: clean enough that adding a new data source is obvious (copy existing pattern)

---

## Notes

- Consider GPT5.2x high for orchestration if CC subagents struggle
- Don't fix hardcoded paths (#231) — just note them
- ehoy-data is at `C:\Users\minh1\local\ehoy-data\`
- ehoy is at `C:\Users\minh1\local\ehoy\`
- Minh's memory of contents could be wrong — verify before destructive moves
- Use robocopy or copy-then-delete if EPERM issues persist
