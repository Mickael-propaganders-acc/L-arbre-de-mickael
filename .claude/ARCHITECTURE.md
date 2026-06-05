# ARCHITECTURE.md

*Central registry for ehoy ecosystem. Replaces scattered READMEs and maps.*

**Last updated:** 2026-01-21 (Task #266 Phase 5)

---

## 1. Repository Structure

### ehoy/ (Execution Layer)

```
ehoy/
├── .claude/                    # Claude configuration
│   ├── CLAUDE.md              # Operating instructions (entry point)
│   ├── ARCHITECTURE.md        # This file
│   ├── diary/                 # Claude's observations + questions.md
│   ├── scratchpad/            # Agent working directory
│   │   ├── tasks/             # Task execution files (00000NNN_title.md)
│   │   ├── groupchat/         # Multi-agent coordination (messages.csv, threads/)
│   │   └── liveweb-analysis/  # HUD eval analysis outputs
│   └── skills/                # Agent Skills (10 skills, see Section 2)
├── archive/                    # Deprecated docs + maps
│   └── maps/                  # Filesystem navigation caches (deprecated)
│       ├── obsidian_vault_folder_tree.txt
│       ├── obsidian_vault_file_map.txt
│       └── claude_config_folder_tree.txt
├── Obsidian Vault/            # Knowledge base
│   ├── Daily Notes/           # Session logs (YYYY-MM-DD.md)
│   ├── Projects/              # Project context + READMEs
│   ├── Personal/              # Bio, admin
│   └── Notes/                 # Unstructured knowledge
├── tasks/                      # Task management CSVs
│   ├── todo.csv               # Active tasks
│   ├── task_archive.csv       # Completed tasks
│   ├── goals.csv              # Strategic hypotheses
│   └── project_ids.csv        # Project taxonomy
├── toolkit/                    # Scripts (see Section 3)
│   └── internal/              # Integration-specific scripts
│       ├── google/            # Drive classification pipeline
│       └── twitter/           # DM analysis tools
└── secrets/                    # Credentials (out of git)
```

### ehoy-data/ (Data Layer)

```
ehoy-data/
├── raw/                        # Input: unprocessed exports
│   ├── chatgpt/               # Conversation exports
│   ├── dbs/                   # Bank transactions + statements
│   ├── gmail/                 # (Planned) Email automation
│   ├── google-chrome/         # Session snapshots
│   ├── lac/                   # Order history
│   ├── reddit/                # GDPR export
│   ├── slack/                 # MCP setup docs
│   ├── telegram/              # Chat exports (JSON)
│   ├── twitter/               # DMs, tweets, media (~13GB)
│   └── whatsapp/              # Chat history
└── processed/                  # Output: Claude-generated
    ├── classification/        # Drive doc classification logs
    ├── transcripts/           # Compaction transcripts (journal.txt)
    └── claude/
        ├── daily-reviews/     # Nightly automated reviews
        └── deep-research-reports/  # Research exports
```

---

## 2. Active Processes

| Process | Skill | Scripts | Data Location | Frequency |
|---------|-------|---------|---------------|-----------|
| **Session Logging** | session-notes | — | `Obsidian Vault/Daily Notes/` | Every Desktop session |
| **Task Management** | agent-task-workflow | task_manager.py | `tasks/todo.csv`, `tasks/task_archive.csv` | Ongoing |
| **Daily Review** | daily-review | — (CC headless) | `ehoy-data/processed/claude/daily-reviews/` | Nightly @ 23:30 |
| **External Queries** | query-external-data | google_drive_*, plaid_chase, twitter_* | `ehoy-data/raw/*` | On-demand |
| **Diary** | — | — | `.claude/diary/` | Ad-hoc (when patterns noticed) |
| **Claudesday** | claudesday | task_manager.py --archive | `tasks/goals.csv`, Daily Notes | Sundays |
| **Drive Classification** | — | google_drive_classifier.py | `ehoy-data/processed/classification/` | On-demand |
| **Multi-Agent Coordination** | agent-task-workflow | groupchat_manager.py | `.claude/scratchpad/groupchat/` | During parallel work |

### Skills Reference

| Skill | Triggers | Touches | Status |
|-------|----------|---------|--------|
| **session-notes** | "log this", "session notes", any file work | Daily Notes, transcripts, task_archive.csv | active |
| **agent-task-workflow** | Agent picks up task, scratchpad/tasks/ work | Task files, groupchat, git commits | active |
| *(DELEGATION.md)* | "summon", "pick tasks", "delegate" (Desktop) | todo.csv, task files | active |
| **daily-review** | "daily review", "signoff", "end of day" | diary, todo.csv, Daily Notes | active |
| **query-external-data** | "search email", "check calendar", "find in Drive" | Gmail, Drive, Calendar, IBKR, DBS | active |

| **project-history** | "changelog for [project]" | task_archive.csv, Daily Notes | active |
| **skill-creator** | "create a skill", capturing workflows | .claude/skills/, CLAUDE.md | active |
| **claudesday** | Sundays, "weekly review" | goals.csv, Daily Notes, diary | placeholder |
| **fill-in-forms** | "fill this form", GUI tasks | Web forms, secrets/.env | experimental |
| **agent-liveweb-task-workflow** | HUD job analysis, trace reviews | HUD MCP, scratchpad/liveweb-analysis/ | experimental |

---

## 3. Script Registry

### Core Scripts

| Script | Purpose | Dependencies |
|--------|---------|--------------|
| **config.py** | Unified configuration (paths, models, data classes) | dotenv, anthropic |
| **task_manager.py** | View/archive tasks, agent task board | tasks/*.csv |
| **groupchat_manager.py** | Multi-agent coordination log | scratchpad/groupchat/*.csv |
| **update_all_maps.py** | Refresh all filesystem maps | mapping_utils, obsidian_*, claude_*, google_* |
| **get_session_id.py** | Get current Claude Code session ID | ~/.claude/projects/**/*.jsonl |
| **check_claude_code_logs.py** | View session logs | ~/.claude/projects/**/*.jsonl |
| **mapping_utils.py** | Shared utilities for tree/map generation | — |

### Navigation Scripts

| Script | Output | Location |
|--------|--------|----------|
| **obsidian_mapping_folder_tree.py** | obsidian_vault_folder_tree.txt | toolkit/ |
| **obsidian_mapping_file_map.py** | obsidian_vault_file_map.txt | toolkit/ |
| **claude_config_mapping_folder_tree.py** | claude_config_folder_tree.txt | toolkit/ |

### Google Drive Pipeline (toolkit/internal/google/)

| Script | Purpose |
|--------|---------|
| **google_drive_api.py** | OAuth + Drive API integration |
| **google_drive_reader.py** | Read Google Docs content |
| **google_drive_classifier.py** | Main orchestrator for classification pipeline |
| **google_drive_classification.py** | Claude-based document classification |
| **google_drive_summarizer.py** | Claude-based document summarization |
| **google_drive_file_mover.py** | Discover unclassified files, move to folders |
| **google_drive_summaries.py** | Document summaries registry (stateful CSV) |
| **google_drive_log.py** | Classification audit trail (append-only) |
| **google_drive_mapping_folder_tree.py** | Generate Drive folder tree |
| **google_drive_mapping_file_map.py** | Generate Drive file map |

### Twitter Tools (toolkit/internal/twitter/)

| Script | Purpose |
|--------|---------|
| **twitter_analyze_dms.py** | Analyze DM export, list conversation stats |
| **twitter_search_dms.py** | Search DMs for keywords |
| **twitter_resolve_handles.py** | Build handle → user ID cache |

### External Services

| Script | Purpose |
|--------|---------|
| **plaid_chase.py** | Chase transactions via Plaid API |

---

## 4. Dependency Map

**"When updating X, also check Y"**

### Core Dependencies

| If you change... | Also check... |
|------------------|---------------|
| `config.py` | All scripts in toolkit/ (paths, model settings) |
| `tasks/todo.csv` schema | task_manager.py, agent-task-workflow |
| Daily Note format | session-notes skill, daily-review skill |
| `.claude/scratchpad/` structure | agent-task-workflow skill, groupchat_manager.py |
| `ehoy-data/` paths | config.py (PROCESSED_DIR, RAW_DIR constants) |

### Skill Dependencies

| Skill | Depends on |
|-------|------------|
| session-notes | Daily Note format, task_archive.csv schema |
| agent-task-workflow | groupchat_manager.py, session-notes format, git |
| daily-review | diary structure, todo.csv, Daily Notes |

| query-external-data | gogcli, IBKR scripts, DBS format, Drive API |

### Script Dependencies

| Script | Depends on |
|--------|------------|
| google_drive_classifier.py | All google_drive_*.py scripts |
| update_all_maps.py | mapping_utils.py, all *_mapping_*.py scripts |
| task_manager.py | tasks/todo.csv, tasks/task_archive.csv |

### Data Flow

```
┌─────────────────────────────────────────────────────────────────┐
│                      WEEKLY (Claudesday)                         │
│  Review goals → Update hypothesis → Set tasks → Archive done     │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      DAILY (Manual)                              │
│  Desktop sessions → Daily Notes → Task progress → Diary          │
└─────────────────────────────────────────────────────────────────┘
                              ↓
┌─────────────────────────────────────────────────────────────────┐
│                      NIGHTLY (Automated @ 23:30)                 │
│  CC headless → Scan diary/tasks/overdue → Daily Review output    │
└─────────────────────────────────────────────────────────────────┘
                              ↓
                    (feeds back into next day)
```

---

## 5. Adding New Data Sources

Standard operating procedure for integrating a new external data source.

### Step 1: Determine Integration Type

| Type | Characteristics | Example |
|------|-----------------|---------|
| **Manual export** | User downloads periodically | Twitter GDPR, Reddit export |
| **API integration** | Script fetches data | Plaid, Google Drive |
| **MCP connector** | Real-time Claude access | Slack MCP, HUD MCP |

### Step 2: Set Up Raw Data Location

```bash
# Create folder in ehoy-data/raw/
mkdir -p ../ehoy-data/raw/{source_name}/

# Add README.md explaining:
# - What data lives here
# - How to refresh/export
# - Format description
```

### Step 3: Create Retrieval Script (if API-based)

```python
# toolkit/internal/{source_name}/{source_name}_api.py
# Follow patterns from google_drive_api.py:
# - OAuth/auth handling
# - Rate limiting
# - Error handling
# - CONFIG integration
```

### Step 4: Add to query-external-data Skill

```markdown
# .claude/skills/query-external-data/{source_name}.md
# Document:
# - How to query this source
# - Available commands/scripts
# - Output format
# - Limitations
```

### Step 5: Update ARCHITECTURE.md

Add to:
1. Repository Structure (ehoy-data/raw/{source_name}/)
2. Script Registry (if new scripts)
3. Dependency Map (what depends on this)

### Step 6: Test Integration

```bash
# Verify scripts work
python toolkit/internal/{source_name}/{source_name}_api.py --test

# Verify skill works
# Ask Claude: "search my {source_name} for X"
```

### Checklist

- [ ] Raw data location created (`ehoy-data/raw/{source}/`)
- [ ] README.md in raw folder
- [ ] Retrieval script (if API-based)
- [ ] Skill documentation (if query-able)
- [ ] ARCHITECTURE.md updated
- [ ] Integration tested

---

## 6. Ground Truth Hierarchy

When sources conflict, prefer earlier in chain:

1. **Daily Notes** — Manual, Minh-authored, timestamped
2. **Daily Review** — Automated scan, high-signal summary
3. **Diary** — Pattern recognition, questions for Minh
4. **Tasks** — Work tracking, external sources logged

---

## 7. Known Blockers

| Data Flow | Blocker | Task |
|-----------|---------|------|
| Google Drive → ehoy | Multi-account Claude connectors | #193, #206 |
| Messaging → ehoy | Integration setup incomplete | #65, #96, #115 |
| HUD Drive → Claude | OAuth verification for Workspace | #228 |
| Reference docs → archive | No automated snapshots | #258 |
| Multi-agent coordination | Native Task* tool discovery | #252, #255 |

---

## Maintenance

**Refresh maps:**
```bash
python toolkit/update_all_maps.py
```

**Archive done tasks:**
```bash
python toolkit/task_manager.py --archive
```

**View task board:**
```bash
python toolkit/task_manager.py --board
```

---

## 8. Scheduled Tasks

Registry of recurring sync scripts and scheduled automation.

### Current Syncs

| Task | Trigger | Script/Action | Status | Notes |
|------|---------|---------------|--------|-------|
| Claudesday | Manual (Sundays) | Review notes, set weekly priorities | Active | See claudesday skill |
| Daily recap/signoff | Manual (~midnight) | Daily Note consolidation | Active | See session-notes skill |
| Telegram sync | Daily (not scheduled yet) | `telegram/telegram_export.py --sync` | Pending #115 | Wait for backup protocol |
| Gmail sync | TBD | `gmail/gmail_cleanup.py` | Not started | Token needs Gmail scopes |

### Future Automation Candidates

| Task | Frequency | Complexity | Notes |
|------|-----------|------------|-------|
| Auto daily recap | Daily midnight | Medium | Summarize day's work, prep next day |
| Telegram real-time | Always-on | High | Telethon event listener, needs service |
| Drive classification | Weekly | Medium | Batch process new unclassified docs |

### Windows Task Scheduler (when ready)

```powershell
# Example: daily Telegram sync at 3am
schtasks /create /tn "TelegramSync" /tr "python C:\Users\minh1\local\ehoy-data\telegram\telegram_export.py --sync" /sc daily /st 03:00

# List scheduled tasks
schtasks /query /tn "TelegramSync"

# Delete task
schtasks /delete /tn "TelegramSync" /f
```

**For now:** All syncs are manual until backup protocol is solid.
