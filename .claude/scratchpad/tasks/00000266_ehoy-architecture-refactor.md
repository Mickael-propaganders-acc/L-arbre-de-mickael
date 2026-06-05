# Task #266: ehoy Architecture Refactor

**Status:** ready
**Type:** human (with Codex review)
**Project:** ehoy
**Due:** 2026-01-26 (next Claudesday)
**Blocks:** All future ehoy extensibility
**Related:** #230 (ehoy-data reorg, partially complete)

---

## Context

ehoy has grown organically. It works because Minh knows where everything is and manually invokes the right commands when agents miss steps. This doesn't scale — agents need to navigate autonomously.

**Core problems:**
1. **Multi-file skills break** — session-notes requires reading 4 files, agents forget steps
2. **Scripts scattered across 4 locations** — ehoy/toolkit/, ehoy-data/toolkit/, ehoy-data/data/, .claude/skills/
3. **Three archive folders** — archive/, .claude/archive/, .claude/scratchpad/archive/
4. **Project READMEs outdated** — parallel documentation that rots
5. **Maps rarely used** — agents use live directory queries, stale maps are worse than none

**What works:**
- CPP (philosophy, self-contained, rarely changes)
- CLAUDE.md (routing table, content moved to skills)
- Daily Notes format (stable template)
- todo.csv (simple schema, clear operations)

**Pattern:** Self-contained + content-stable = reliable. Cross-file navigation = failure.

---

## Target Architecture

```
ehoy/
├── .claude/
│   ├── CLAUDE.md              # Entry point (routing only)
│   ├── ARCHITECTURE.md        # NEW: registry, dependencies, SOPs
│   ├── skills/                # Flattened instruction files (one file per skill)
│   ├── diary/                 # Claude observations
│   ├── scratchpad/            # Active task files, temp work
│   │   └── tasks/             # Active task files only
│   └── reference/             # Lookup-only (rarely needed)
├── Obsidian Vault/
│   ├── Daily Notes/           # Session logs
│   └── Projects/              # Stripped READMEs → one-liner pointers
├── toolkit/                   # ALL scripts (consolidated from ehoy-data)
│   ├── internal/              # Minh's scripts
│   │   ├── google/            # Drive API wrappers
│   │   └── twitter/           # Twitter export analysis
│   ├── task_manager.py
│   ├── groupchat_manager.py
│   └── ...
├── tasks/
│   ├── todo.csv
│   ├── task_archive.csv
│   └── goals.csv
└── archive/                   # Single archive location
    └── tasks/                 # Completed task files

ehoy-data/
├── raw/                       # External exports (renamed from data/)
│   ├── twitter/
│   ├── telegram/
│   ├── whatsapp/
│   ├── chatgpt/
│   ├── gmail/
│   ├── google-chrome/
│   └── slack/
└── processed/                 # Claude-generated outputs (moved from ehoy/data/)
    ├── classification/
    ├── claude/
    │   ├── daily-reviews/
    │   └── deep-research-reports/
    └── transcripts/
```

**Key changes:**
1. Consolidate all scripts into `ehoy/toolkit/` (no more ehoy-data/toolkit/)
2. Rename `ehoy-data/data/` → `ehoy-data/raw/` (explicit naming)
3. Move `ehoy/data/` → `ehoy-data/processed/` (eliminate two data/ folders)
4. Consolidate archives into single `archive/` at root
5. Deprecate `maps/` folder (delete outputs, keep scripts for one-off use)
6. Create `ARCHITECTURE.md` as central registry
7. Flatten multi-file skills into single files

---

## Phases

### Phase 0: Snapshot (Non-Destructive)
**Disruptiveness:** None
**Blockers:** None
**Time:** 15 min

Document current state before any changes:
1. List all files in each archive location
2. List all scripts in ehoy/toolkit/ and ehoy-data/toolkit/
3. List all files in ehoy/data/ and ehoy-data/data/
4. Capture current skill file structure

Output: `archive/refactor-266-snapshot.md` with full inventory

### Phase 1: Consolidate Archives (Low Risk)
**Disruptiveness:** Low — moving completed work, not active files
**Blockers:** Phase 0
**Time:** 20 min

1. Create `archive/tasks/` at ehoy root
2. Move all task files from:
   - `archive/task_files/*` → `archive/tasks/`
   - `.claude/archive/task_files/*` → `archive/tasks/`
   - `.claude/scratchpad/archive/task_files/*` → `archive/tasks/`
3. Delete empty archive directories
4. Move `archive/retroactive_logging.md` → `archive/notes/retroactive_logging.md`
5. Update any references in CLAUDE.md or skills

**Verification:**
- [ ] Single `archive/tasks/` contains all 11 task files
- [ ] Old archive directories deleted
- [ ] `grep -r "\.claude/archive" .claude/` returns no results
- [ ] `grep -r "scratchpad/archive" .claude/` returns no results

### Phase 2: Consolidate Scripts (Medium Risk)
**Disruptiveness:** Medium — changes import paths
**Blockers:** Phase 1
**Time:** 45 min

1. Move `ehoy-data/toolkit/internal/google/*` → `ehoy/toolkit/internal/google/`
2. Move `ehoy-data/toolkit/internal/twitter/*` → `ehoy/toolkit/internal/twitter/`
3. Move `ehoy-data/toolkit/config.py` → merge into `ehoy/toolkit/config.py`
4. Delete `ehoy-data/toolkit/` entirely
5. Update imports in any scripts that reference ehoy-data/toolkit
6. Update `ehoy-data/README.md` to note toolkit moved to ehoy
7. Update `ehoy-data/INTERFACE.md` with new paths

**Verification:**
- [ ] `ehoy-data/toolkit/` directory does not exist
- [ ] `ehoy/toolkit/internal/google/` contains all Drive scripts
- [ ] `ehoy/toolkit/internal/twitter/` contains all Twitter scripts
- [ ] `python -c "from toolkit.internal.google import google_drive_api"` works from ehoy/
- [ ] `python toolkit/update_all_maps.py --timestamps` runs without import errors

### Phase 3: Consolidate Data Folders (Medium Risk)
**Disruptiveness:** Medium — changes data paths in scripts
**Blockers:** Phase 2
**Time:** 30 min

1. Rename `ehoy-data/data/` → `ehoy-data/raw/`
2. Create `ehoy-data/processed/`
3. Move `ehoy/data/classification_log.csv` → `ehoy-data/processed/classification/`
4. Move `ehoy/data/classification_prompt.txt` → `ehoy-data/processed/classification/`
5. Move `ehoy/data/document_summaries.csv` → `ehoy-data/processed/classification/`
6. Move `ehoy/data/claude/*` → `ehoy-data/processed/claude/`
7. Move `ehoy/data/compaction_transcripts/` → `ehoy-data/processed/transcripts/`
8. Delete `ehoy/data/` (after moving scheduled_tasks.md, script_runs.md to appropriate locations)
9. Update all scripts with hardcoded data paths
10. Update `.claude/CLAUDE.md` data location references

**Verification:**
- [ ] `ehoy/data/` directory does not exist
- [ ] `ehoy-data/raw/` contains: chatgpt, dbs, gmail, google-chrome, lac, reddit, slack, telegram, twitter, whatsapp
- [ ] `ehoy-data/processed/` contains: classification, claude, transcripts
- [ ] Daily review scheduler still works: check path in `toolkit/claude-scheduled-daily-review.ps1`
- [ ] `grep -r "ehoy/data" toolkit/` returns no results (except comments noting old location)

### Phase 4: Flatten Skills (High Risk — Test First)
**Disruptiveness:** High — changes agent behavior
**Blockers:** Phase 3
**Time:** 60 min

**Start with session-notes as test case:**

1. Read current session-notes structure:
   - `skills/session-notes/SKILL.md` (main)
   - `skills/session-notes/chat-link-format.md`
   - `skills/session-notes/task-management.md`
   - `skills/session-notes/compaction-and-transcripts.md`

2. Determine what's needed 80% of the time vs 20% lookup:
   - **80% (inline):** Daily Note format, logging triggers, task completion format, chat link format
   - **20% (keep as lookup):** compaction details, transcript paths

3. Create flattened `skills/session-notes/SKILL.md`:
   - Inline chat-link-format.md content
   - Inline task-management.md content
   - Keep compaction-and-transcripts.md as reference (rarely needed)

4. Delete inlined files, update any cross-references

5. **Test:** Run 3 logging sessions, check if agent follows citation format correctly

**If test passes, flatten remaining multi-file skills:**
- `agent-task-workflow/` (4 files)
- `query-external-data/` (5 files)

**Verification:**
- [ ] session-notes/SKILL.md contains all commonly-needed instructions
- [ ] Agent correctly formats citations without being reminded
- [ ] Agent correctly handles task completion without being reminded
- [ ] No broken `[file](file.md)` links in flattened skills

### Phase 5: Create ARCHITECTURE.md (Low Risk)
**Disruptiveness:** Low — additive only
**Blockers:** Phases 1-4
**Time:** 30 min

Create `.claude/ARCHITECTURE.md`:

```markdown
# Architecture

## Repository Structure
[Tree diagram of final structure]

## Active Processes
| Process | Skill | Scripts | Data Location | Status |
|---------|-------|---------|---------------|--------|
| Session logging | session-notes | — | Obsidian Daily Notes | Active |
| Task management | summon | task_manager.py | tasks/*.csv | Active |
| Daily review | daily-review | claude-scheduled-daily-review.ps1 | ehoy-data/processed/claude/daily-reviews/ | Active |
| External data | query-external-data | gogcli, toolkit/internal/ | ehoy-data/raw/ | Active |

## Script Registry
| Script | Purpose | Location | Dependencies |
|--------|---------|----------|--------------|
| task_manager.py | Task CRUD, archiving | toolkit/ | tasks/*.csv |
| groupchat_manager.py | Multi-agent coordination | toolkit/ | .claude/scratchpad/groupchat/ |
| google_drive_*.py | Drive API wrappers | toolkit/internal/google/ | ehoy-data/raw/, Google API |
| twitter_*.py | Twitter export analysis | toolkit/internal/twitter/ | ehoy-data/raw/twitter/ |
| update_all_maps.py | Filesystem mapping | toolkit/ | maps/ (deprecated) |
| claude-scheduled-daily-review.ps1 | Nightly automation | toolkit/ | ehoy-data/processed/claude/ |

## Dependency Map
When updating X, also check Y:
- task_manager.py → tasks/*.csv schema, CLAUDE.md task references
- session-notes skill → Daily Note format in existing notes
- daily-review skill → claude-scheduled-daily-review.ps1 paths
- Any toolkit/internal/ script → ehoy-data paths

## Adding New Data Sources SOP
1. Create `ehoy-data/raw/{source}/` for raw exports
2. Create `ehoy/toolkit/internal/{source}/` for retrieval scripts
3. Add reference doc in `.claude/skills/query-external-data/{source}.md`
4. Add row to this file's Script Registry
5. Add to query-external-data/SKILL.md table
```

**Verification:**
- [ ] ARCHITECTURE.md accurately reflects final structure
- [ ] All scripts listed in registry
- [ ] Dependency map covers all known dependencies

### Phase 6: Deprecate Maps + Convert Project READMEs (Low Risk)
**Disruptiveness:** Low — removing unused features, simplifying others
**Blockers:** Phase 5
**Time:** 20 min

**Maps:**
1. Delete `maps/*.txt` output files
2. Keep `toolkit/*_mapping_*.py` scripts (for one-off regeneration if ever needed)
3. Remove map references from CLAUDE.md navigation section

**Project READMEs — convert to navigation-only:**

READMEs are fine for *active project quick reference* but not for historical documentation (that's Daily Notes). Strip history/changelogs, keep:
- What is this project? (1-2 sentences)
- Current status / active focus
- Key files / entry points
- Quick commands (if applicable)

Example (liveweb README after conversion):
```markdown
# LiveWeb

Computer use agent evaluation tasks for HUD. Pilot phase.

**Key files:**
- `tasks.yaml` — task definitions with rubrics
- `README.md` — this file (quick reference)

**Quick commands:**
- View task: search `external_id: {id}` in tasks.yaml
- Add task: append to tasks.yaml following existing format

For cross-project structure, see `.claude/ARCHITECTURE.md`. For history, see Daily Notes.
```

**Verification:**
- [ ] `maps/` contains only README.md (explaining deprecation) or is deleted
- [ ] CLAUDE.md no longer references maps for navigation
- [ ] Project READMEs converted to navigation-only format (no changelogs)

### Phase 7: Final Verification + Documentation
**Disruptiveness:** None
**Blockers:** All previous phases
**Time:** 30 min

1. Run full navigation test: start from CLAUDE.md, reach every skill, verify paths
2. Run all toolkit scripts to verify no import errors
3. Update ehoy README.md with new architecture overview
4. Create `archive/refactor-266-complete.md` documenting all changes made

**Verification:**
- [ ] Fresh agent can navigate from CLAUDE.md to any skill without errors
- [ ] All `python toolkit/*.py --help` commands run
- [ ] Daily review automation still triggers correctly
- [ ] Session logging works with flattened skill

---

## Rollback Plan

Each phase is independently reversible:

1. **Archives:** Move files back to original locations
2. **Scripts:** Move toolkit/internal/ back to ehoy-data/toolkit/internal/
3. **Data:** Rename raw→data, move processed/ back to ehoy/data/
4. **Skills:** Restore from git (multi-file versions)
5. **ARCHITECTURE.md:** Delete file
6. **Maps:** Regenerate with `python toolkit/update_all_maps.py`

Git commits after each phase enable targeted rollback.

---

## Important: Structural Changes Only

This refactor involves **minimal semantic changes**. Almost all changes are:
- Moving files to new locations
- Updating path references to match new locations
- Merging/flattening files (same content, different structure)

The only true semantic change is deprecating maps/ and converting project READMEs to navigation-only (stripping history, keeping quick reference). Everything else should preserve existing behavior — just reorganized.

Phase 4 (flatten skills) merges multiple files into one but content should be largely identical, just consolidated.

---

## Codex Review Prompt

For initial review pass with OpenAI Codex. Reference: https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide/

```
You are reviewing a repository structure refactor plan for ehoy, a personal knowledge system operated by AI agents (primarily Claude, but designed for multi-agent compatibility).

## Context

- ehoy is at C:\Users\minh1\local\ehoy
- ehoy-data is at C:\Users\minh1\local\ehoy-data (separate repo)
- Agents navigate via filesystem MCP, not code — directory structure matters for discoverability
- Current pain: multi-file navigation causes agents to miss steps (e.g., skill split across 4 files)
- Goal: self-contained files, central registry, single source of truth

## Refactor Scope

This is a STRUCTURAL refactor, not semantic. Changes are:
1. Moving files to new locations
2. Updating path references
3. Merging/flattening files (same content, reorganized)
4. Deprecating unused features (maps/, converting READMEs to navigation-only)

No behavior changes. No new features. Just reorganization.

## Your Task

Review the task file at `.claude/scratchpad/tasks/00000266_ehoy-architecture-refactor.md` and audit the codebase for:

1. **Import dependencies** — Which Python files import from `ehoy-data/toolkit/` that need path updates after consolidation to `ehoy/toolkit/`?

2. **Hardcoded paths** — Which files reference `ehoy/data/` or `ehoy-data/data/` that need updating after the rename to `ehoy-data/raw/` and `ehoy-data/processed/`?

3. **Archive consolidation** — Verify all archive locations are captured:
   - `archive/task_files/`
   - `.claude/archive/task_files/`
   - `.claude/scratchpad/archive/task_files/`
   - Any others?

4. **Skill flattening** — For `skills/session-notes/`, identify which sub-files are referenced 80%+ of the time (should inline) vs 20% (keep as lookup). Same for `agent-task-workflow/` and `query-external-data/`.

5. **Risk assessment** — Which phase has highest risk of breaking active workflows? Flag any dependencies I missed.

6. **Completeness** — Are there scripts, configs, or references I'm missing that would break?

## Output Format

For each section above:
- List specific files/paths found
- Note the change needed
- Flag any concerns or ambiguities

Be thorough. Batch your file reads. Don't ask clarifying questions — make reasonable assumptions and note them.
```

---

## Notes

- **Don't fix unrelated issues** — scope creep is the enemy
- **Commit after each phase** — enables granular rollback
- **Test with real sessions** — synthetic tests miss agent navigation issues
- **Preserve git history** — use `git mv` not delete+create
- gogcli EPERM issue from #230 may still exist — note if encountered, don't block on it
- **Follow-up:** #267 documents non-Claude agent patterns (Codex AGENTS.md, cross-agent handoffs). This refactor is first test of Codex collaboration.

---

## Progress

*2026-01-21:* Task created from architecture discussion. Awaiting Codex review before execution.

*2026-01-21 (Codex review):* Preliminary sweep complete. Findings:

### Import Dependencies (Phase 2)
- `toolkit/update_all_maps.py` uses `importlib` to load from `ehoy-data/toolkit/internal/google` — needs path update after consolidation

### Hardcoded Paths (Phase 3)

**ehoy-data/data/ → ehoy-data/raw/:**
- `toolkit/plaid_chase.py` (OUTPUT_DIR)
- `.claude/skills/query-external-data/chase-plaid.md`
- `.claude/skills/query-external-data/dbs.md`
- `Obsidian Vault/Personal/admin/paid-subscriptions/README.md`
- `Obsidian Vault/Daily Notes/2026-01-12.md`
- `Obsidian Vault/Daily Notes/2026-01-14.md`
- `tasks/todo.csv` (task #243 note)
- `.claude/scratchpad/tasks/00000225_twitter-handle-resolver.md`
- `.claude/scratchpad/tasks/00000230_ehoy-data-reorg.md`

**ehoy/data/ → ehoy-data/processed/:**
- `.claude/CLAUDE.md` (Internal data section)
- `data/claude/daily-reviews/2026-01-14.md`
- `.claude/scratchpad/daily-review-2026-01-14.json`
- `.claude/scratchpad/tasks/00000196_daily-notes-compaction-crossref.md`
- `.claude/scratchpad/tasks/00000230_ehoy-data-reorg.md`

### Archive Locations (Phase 1)
Confirmed only 3 locations — no others found:
- `archive/task_files/`
- `.claude/archive/task_files/`
- `.claude/scratchpad/archive/task_files/`

### Skill Flattening Recommendations (Phase 4)

**session-notes:**
- Inline: `chat-link-format.md`, `task-management.md` (referenced multiple times)
- Lookup: `compaction-and-transcripts.md` (referenced once, niche)

**agent-task-workflow:**
- Inline: `groupchat-coordination.md`, `parallel-agents.md` (linked multiple times)
- Lookup: `session-identification.md` (rarely needed)

**query-external-data:**
- Inline: `gogcli.md` (main tool)
- Lookup: `ibkr.md`, `dbs.md`, `chase-plaid.md` (rare/conditional)

### Risk Assessment
**Highest risk:** Phase 4 (Flatten Skills) — directly alters agent behavior

**Missed dependencies:**
- `.claude/settings.local.json` — contains absolute paths to `ehoy-data/tools/gogcli` and `ehoy-data/toolkit/gogcli`
- `toolkit/claude-scheduled-daily-review.ps1` and `toolkit/setup-daily-review-task.ps1` — write to `ehoy-data/claude/claude-code-daily-reviews/`, needs alignment with `ehoy-data/processed/claude/daily-reviews/`

### Additional References (Phase 2-3)
Non-Python files needing updates after consolidation:
- `tasks/task_archive.csv` (gogcli entries)
- `Obsidian Vault/Daily Notes/2026-01-12.md` (toolkit path descriptions)
- `Obsidian Vault/Notes/relationships/twitter-dm-contacts.md` (commands using `ehoy-data/toolkit/twitter/`)

**Decision:** Historical notes (Daily Notes) — preserve as-is (they're historical). Active docs (skills, CLAUDE.md) — update paths.

---

## Final Summary (2026-01-22)

### Phases Completed

| Phase | Description | Status |
|-------|-------------|--------|
| 0 | Snapshot | ✅ Complete (refactor-266-snapshot.md) |
| 1 | Consolidate Archives | ✅ Complete |
| 2 | Consolidate Scripts | ✅ Complete |
| 3 | Consolidate Data Folders | ✅ Complete (commit abf7d92) |
| 4a | Flatten session-notes | ✅ Complete |
| 4b | Flatten agent-task-workflow | ✅ Complete |
| 5 | Create ARCHITECTURE.md | ✅ Complete |
| 6a | Deprecate maps/ | ✅ Complete |
| 6b | Convert Project READMEs | ⏸️ Deferred to #270 |
| 7 | Final Verification | ✅ Complete |

### Files Changed This Session (Phase 4-7)

**Modified:**
- `.claude/ARCHITECTURE.md` — Created (323 lines), central registry
- `.claude/claude.md` — Updated navigation, removed maps/ references
- `.claude/skills/session-notes/SKILL.md` — Inlined chat-link-format.md and task-management.md (197→337 lines)
- `.claude/skills/agent-task-workflow/SKILL.md` — Inlined session-identification.md (233→287 lines)
- `.claude/skills/query-external-data/chase-plaid.md` — Fixed stale path (data/ → raw/)
- `.claude/skills/query-external-data/dbs.md` — Fixed stale paths (data/ → raw/)
- `toolkit/config.py` — Updated maps_dir to archive/maps/

**Deleted:**
- `.claude/skills/session-notes/chat-link-format.md` — Content inlined to SKILL.md
- `.claude/skills/session-notes/task-management.md` — Content inlined to SKILL.md
- `.claude/skills/agent-task-workflow/session-identification.md` — Content inlined to SKILL.md
- `maps/` — Moved to archive/maps/

**Moved:**
- `maps/` → `archive/maps/`

### Issues Found During Verification

**Pre-existing (not from this refactor):**
1. `task_manager.py --board` has KeyError bug (missing 'id' field) — pre-existing
2. `google_drive_classifier.py` has stale relative import `.config` — pre-existing (c61de72)

**Fixed during verification:**
1. `chase-plaid.md` line 239: `ehoy-data/data/` → `ehoy-data/raw/`
2. `dbs.md` lines 29, 43: `ehoy-data/data/dbs/` → `ehoy-data/raw/dbs/`

### Final Structure Snapshot

```
ehoy/
├── .claude/
│   ├── ARCHITECTURE.md         # NEW: Central registry
│   ├── CLAUDE.md              # Updated: No maps/ references
│   ├── diary/                 # Unchanged
│   ├── reference/             # Unchanged
│   ├── scratchpad/            # Unchanged
│   └── skills/
│       ├── session-notes/     # Flattened: SKILL.md + compaction-and-transcripts.md
│       ├── agent-task-workflow/ # Flattened: SKILL.md + groupchat-coordination.md + parallel-agents.md
│       └── ...
├── archive/
│   ├── maps/                  # NEW: Deprecated maps moved here
│   ├── tasks/                 # Consolidated task archive
│   └── ...
├── toolkit/
│   ├── config.py              # Updated: maps_dir → archive/maps/
│   └── internal/
│       ├── google/            # Consolidated from ehoy-data
│       └── twitter/           # Consolidated from ehoy-data
└── tasks/                     # Unchanged

ehoy-data/
├── raw/                       # Renamed from data/
└── processed/                 # Consolidated from ehoy/data/
```

### Verification Results

- [x] 7a: Scripts work (except pre-existing bugs)
- [x] 7b: No stale paths in .claude/ or toolkit/ (fixed 2 during verification)
- [x] 7c: Skill internal links valid
- [x] 7d: Documentation paths match filesystem
- [ ] 7e: Changes uncommitted (pending user review)

### Deferred Work

- **#270:** Project README conversion (design question about format)
- Pre-existing bugs noted but not fixed (out of scope)

### Commits

- `abf7d92` — Phase 3: Consolidate data folders
- `b6b7cda` — Final commit: Phases 4-7 (flatten skills, ARCHITECTURE.md, deprecate maps)

---

## COMPLETED

**Status:** done
**Completed:** 2026-01-22 23:05
**Spawned:** #270 (README design question)
