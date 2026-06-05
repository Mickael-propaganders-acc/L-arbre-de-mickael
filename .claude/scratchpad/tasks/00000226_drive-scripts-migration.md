# Task #00000226: Migrate Drive scripts to ehoy-data/toolkit/internal

## Prompt

**Read first:**
- `.claude/CLAUDE.md`
- `.claude/commands/agent-task-workflow.md`

**Context — Swarmlord Philosophy:**

ehoy is a metacognition layer. It's compatible with ANY external tool that has natural language/CLI input + useful output. We just document input-output endpoints per tool.

**ehoy-data/toolkit/ structure:**
- `external/` — third-party tools we use (gogcli, etc.)
- `internal/` — scripts made by Minh as alternative interfaces to APIs

The Google Drive scripts are Minh's own API wrappers. They're not actively maintained — we prefer external tools (gogcli, Claude MCPs) for most use cases. But they exist as fallback/alternative, so we preserve them in `internal/google/`.

**Scripts to migrate** (all in `ehoy/toolkit/`):

| Script | Purpose (document during Phase 1) |
|--------|-----------------------------------|
| `google_drive_api.py` | Core API wrapper |
| `google_drive_classification.py` | ? |
| `google_drive_classifier.py` | ? |
| `google_drive_file_mover.py` | ? |
| `google_drive_log.py` | ? |
| `google_drive_mapping_file_map.py` | ? |
| `google_drive_mapping_folder_tree.py` | ? |
| `google_drive_reader.py` | ? |
| `google_drive_summaries.py` | ? |
| `google_drive_summarizer.py` | ? |

**Destination:** `C:\Users\minh1\local\ehoy-data\toolkit\internal\google\`

---

### Phase 1: Document existing scripts

For each script:
1. Read the code
2. Write a one-line description of what it does
3. Note any dependencies (imports from other google_drive_* scripts)
4. Note current status: working / broken / deprecated / unknown

Create `ehoy-data/toolkit/internal/google/README.md` with:
- Overview: Minh's Google API wrappers (alternative to gogcli/MCPs)
- Table of all scripts with descriptions
- Dependency graph if scripts import each other
- Which scripts actually work vs deprecated
- Note: not actively maintained, preserved as fallback

**Do not proceed to Phase 2 until Phase 1 verification passes.**

---

### Phase 2: Migrate scripts + update references

1. Create `ehoy-data/toolkit/internal/google/` directory
2. Copy all google_drive_* scripts to new location
3. Update any internal imports (google_drive_api → relative imports)
4. Delete originals from `ehoy/toolkit/`
5. Grep ehoy repo for references to these scripts and update paths:
   - `Select-String -Path "C:\Users\minh1\local\ehoy\**\*.md" -Pattern "google_drive_" -Recurse`
   - `Select-String -Path "C:\Users\minh1\local\ehoy\**\*.py" -Pattern "google_drive_" -Recurse`
6. Update `ehoy/toolkit/update_all_maps.py` if it calls any migrated scripts
7. Update CLAUDE.md if it references these scripts

**Do not delete originals until new location is verified working.**

---

## Verification

### Phase 1
- [ ] `Test-Path "C:\Users\minh1\local\ehoy-data\toolkit\internal\google\README.md"` returns True
- [ ] README contains table with all 10 scripts and their purposes
- [ ] README notes which scripts are deprecated/broken

### Phase 2
- [ ] `Test-Path "C:\Users\minh1\local\ehoy-data\toolkit\internal\google\google_drive_api.py"` returns True
- [ ] `Get-ChildItem "C:\Users\minh1\local\ehoy\toolkit\google_drive_*.py"` returns empty (originals deleted)
- [ ] `Select-String -Path "C:\Users\minh1\local\ehoy\**\*.py" -Pattern "from toolkit.google_drive" -Recurse` — no broken imports in ehoy
- [ ] `Select-String -Path "C:\Users\minh1\local\ehoy\**\*.md" -Pattern "ehoy\\toolkit\\google_drive"` — no stale doc references
- [ ] `python -m py_compile C:\Users\minh1\local\ehoy-data\toolkit\internal\google\*.py` passes (syntax valid)

## Progress

