# Refactor #266 - Pre-Refactor Snapshot

**Created:** 2026-01-21
**Purpose:** Document current state before architecture refactor

---

## Archive Locations (3 total)

### 1. `archive/` (ehoy root)
```
archive/
├── retroactive_logging.md (12,888 bytes)
└── task_files/
    ├── 00000083_sync-drive-obsidian-structure.md
    ├── 00000092_retroactive-daily-notes-fixes.md
    ├── 00000134_instruction-consolidation.md
    ├── 00000142_telegram-export.md
    ├── 00000190_cc-execution-prompt.md
    └── 00000190_task-triage.md
```
**6 task files**

### 2. `.claude/archive/`
```
.claude/archive/
└── task_files/
    └── 00000222_gogcli-install.md
```
**1 task file**

### 3. `.claude/scratchpad/archive/`
```
.claude/scratchpad/archive/
└── task_files/
    ├── 00000233_gogcli-cleanup.md
    ├── 00000234_commands-to-skills-migration.md
    ├── 00000246_refactor-instruction-docs.md
    └── 00000256_auto-create-skills.md
```
**4 task files**

**Total archived task files: 11**

---

## Scripts in ehoy/toolkit/

```
toolkit/
├── __init__.py
├── __pycache__/
├── check_claude_code_logs.py
├── claude_config_mapping_folder_tree.py
├── claude-scheduled-daily-review.ps1
├── config.py
├── get_session_id.py
├── groupchat_manager.py
├── mapping_utils.py
├── obsidian_mapping_file_map.py
├── obsidian_mapping_folder_tree.py
├── plaid_chase.py
├── setup-daily-review-task.ps1
├── task_manager.py
└── update_all_maps.py
```
**14 scripts (excluding __init__.py and __pycache__)**

---

## Scripts in ehoy-data/toolkit/

```
ehoy-data/toolkit/
├── __init__.py
├── __pycache__/
├── config.py
├── external/
│   └── README.md (placeholder)
├── internal/
│   ├── __init__.py
│   ├── __pycache__/
│   ├── README.md
│   ├── google/
│   │   ├── __init__.py
│   │   ├── __pycache__/
│   │   ├── google_drive_api.py
│   │   ├── google_drive_classification.py
│   │   ├── google_drive_classifier.py
│   │   ├── google_drive_file_mover.py
│   │   ├── google_drive_log.py
│   │   ├── google_drive_mapping_file_map.py
│   │   ├── google_drive_mapping_folder_tree.py
│   │   ├── google_drive_reader.py
│   │   ├── google_drive_summaries.py
│   │   └── google_drive_summarizer.py
│   └── twitter/
│       ├── README.md
│       ├── twitter_analyze_dms.py
│       ├── twitter_resolve_handles.py
│       └── twitter_search_dms.py
└── README.md
```
**Key scripts:**
- `config.py` - configuration (needs merge with ehoy/toolkit/config.py)
- `internal/google/` - 10 Google Drive scripts
- `internal/twitter/` - 3 Twitter scripts

---

## Files in ehoy/data/

```
ehoy/data/
├── classification_log.csv (36,555 bytes)
├── classification_prompt.txt (10,108 bytes)
├── claude/
│   ├── daily-reviews/
│   │   ├── 2026-01-14.md
│   │   ├── daily-review-2026-01-10.json
│   │   └── README.md
│   └── deep-research-reports/
│       ├── Claude Code The Comprehensive Configuration Guide.md
│       ├── Engineering reliable instruction following in Claude agent systems.md
│       ├── Multi-agent coordination what actually works in production.md
│       ├── Multi-Agent Coordination-What Actually Works in Productionv2.md
│       ├── Parallel AI Agents Need Task Isolation, Not Better Git.md
│       ├── Practical guidelines for working with AI coding agents.md
│       └── US State Contractor Recovery Funds Research for AI Evaluation Tasks.md
├── compaction_transcripts/
│   └── journal.txt
├── document_summaries.csv (13,191 bytes)
├── scheduled_tasks.md
└── script_runs.md
```

---

## Files in ehoy-data/data/

```
ehoy-data/data/
├── chatgpt/
├── dbs/
├── gmail/
├── google-chrome/
├── lac/
├── reddit/
├── slack/
├── telegram/
├── twitter/
└── whatsapp/
```
**10 subdirectories for external data exports**

---

## Skill File Structure

```
.claude/skills/
├── agent-liveweb-task-workflow/
│   ├── SKILL.md
│   └── csv-export.md
├── agent-task-workflow/
│   ├── SKILL.md
│   ├── groupchat-coordination.md
│   ├── parallel-agents.md
│   └── session-identification.md
├── claudesday/
│   └── SKILL.md
├── daily-review/
│   └── SKILL.md
├── fill-in-forms/
│   └── SKILL.md
├── project-history/
│   └── SKILL.md
├── query-external-data/
│   ├── SKILL.md
│   ├── chase-plaid.md
│   ├── dbs.md
│   ├── gogcli.md
│   └── ibkr.md
├── session-notes/
│   ├── SKILL.md
│   ├── chat-link-format.md
│   ├── compaction-and-transcripts.md
│   └── task-management.md
├── skill-creator/
│   └── SKILL.md
└── summon/
    └── SKILL.md
```

**Multi-file skills (candidates for flattening in Phase 4):**
- `session-notes/` - 4 files
- `agent-task-workflow/` - 4 files
- `query-external-data/` - 5 files
- `agent-liveweb-task-workflow/` - 2 files

**Single-file skills:**
- `claudesday/`, `daily-review/`, `fill-in-forms/`, `project-history/`, `skill-creator/`, `summon/`

---

## Notes

- Total archived task files across 3 locations: **11 files**
- `archive/retroactive_logging.md` exists at root archive level (not a task file)
- ehoy-data/toolkit/ has substantial code that needs consolidation
- ehoy/data/ has mixed content (classification, claude outputs, transcripts)
