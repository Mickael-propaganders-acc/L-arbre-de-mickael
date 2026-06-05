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
| **Session Logging** | *(deprecated)* | — | `Obsidian Vault/Daily Notes/` | Every Desktop session |
| **Task Management** | agent-task-workflow | task_manager.py | `tasks/todo.csv`, `tasks/task_archive.csv` | Ongoing |
| **Daily Review** | daily-review | — (CC headless) | `ehoy-data/processed/claude/daily-reviews/` | Nightly @ 23:30 |
| **External Queries** | query-external-data | google_drive_*, plaid_chase, twitter_* | `ehoy-data/raw/*` | On-demand |
| **Diary** | — | — | `.claude/diary/` | Ad-hoc (when patterns noticed) |
| **Claudesday** | claudesday | task_manager.py --archive | Daily Notes | Sundays |
| **Drive Classification** | — | google_drive_classifier.py | `ehoy-data/processed/classification/` | On-demand |
| **Multi-Agent Coordination** | agent-task-workflow | Slack MCP | Slack `#main` (C08HLS8N831) | During parallel work |

### Skills Reference

| Skill | Triggers | Touches | Status |
|-------|----------|---------|--------|
| **~~session-notes~~** | *(deprecated — logging is now a passive behavior, see CLAUDE.md)* | Daily Notes, task_archive.csv | deprecated |
| **agent-task-workflow** | Agent picks up task, `ehoy/.claude/scratchpad/tasks/` work | Task files, Slack, git commits | active |
| *(DELEGATION.md)* | "triage", "pick tasks", "delegate" (Desktop) | todo.csv, task files | active |
| **daily-review** | "daily review", "signoff", "end of day" | diary, todo.csv, Daily Notes | active |
| **query-external-data** | "search email", "check calendar", "find in Drive" | Gmail, Drive, Calendar, IBKR, DBS | active |

| **project-history** | "changelog for [project]" | task_archive.csv, Daily Notes | active |
| **skill-creator** | "create a skill", capturing workflows | .claude/skills/, CLAUDE.md | active |
| **claudesday** | Sundays, "weekly review" | Daily Notes, diary | placeholder |
| **fill-in-forms** | "fill this form", GUI tasks | Web forms, secrets/.env | experimental |
| **agent-liveweb-task-workflow** | HUD job analysis, trace reviews | HUD MCP, scratchpad/liveweb-analysis/ | experimental |

---

## 3. Script Registry

### Core Scripts

| Script | Purpose | Dependencies |
|--------|---------|--------------|
| **config.py** | Unified configuration (paths, models, data classes) | dotenv, anthropic |
| **task_manager.py** | View/archive tasks, agent task board | tasks/*.csv |
| **update_all_maps.py** | Refresh all filesystem maps | mapping_utils, obsidian_*, claude_*, google_* | **DEPRECATED**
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
| Daily Note format | daily-review skill, passive behaviors in CLAUDE.md |
| `.claude/scratchpad/` structure | agent-task-workflow skill |
| `ehoy-data/` paths | config.py (PROCESSED_DIR, RAW_DIR constants) |

### Skill Dependencies

| Skill | Depends on |
|-------|------------|
| agent-task-workflow | Slack MCP, Daily Note format, git |
| daily-review | diary structure, todo.csv, Daily Notes |

| query-external-data | gogcli, IBKR scripts, DBS format, Drive API |

### Script Dependencies

| Script | Depends on |
|--------|------------|
| google_drive_classifier.py | All google_drive_*.py scripts |
| update_all_maps.py | mapping_utils.py, all *_mapping_*.py scripts | **DEPRECATED**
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
python toolkit/update_all_maps.py **DEPRECATED**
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
| Daily recap/signoff | Manual (~midnight) | Daily Note consolidation | Active | See passive behaviors in CLAUDE.md |
| Telegram sync | Daily (not scheduled yet) | `telegram/telegram_export.py --sync` | Pending #115 | Wait for backup protocol |
| Gmail sync | TBD | `gmail/gmail_cleanup.py` | Not started | Token needs Gmail scopes |

### Future Automation Candidates

| Task | Frequency | Complexity | Notes |
|------|-----------|------------|-------|
| Auto daily recap | Daily midnight | Medium | Summarize day's work, prep next day |
| Telegram real-time | Always-on | High | Telethon event listener, needs service |
| Drive classification | Weekly | Medium | Batch process new unclassified docs |

### Cron / launchd (when ready)

```bash
# Example: daily Telegram sync at 3am (crontab -e)
0 3 * * * cd ~/local/ehoy-data && python telegram/telegram_export.py --sync

# List scheduled jobs
crontab -l

# Remove job
crontab -e  # then delete the line
```

**For now:** All syncs are manual until backup protocol is solid.

---

## 9. Device Topology (New — Feb 2026)

Hardware architecture for the three-layer model (ground truth → rich logs → agent execution).

### The Swarm

| Node | Device | Config | Role | Cost (S$) |
|------|--------|--------|------|-----------|
| **Swarmlord** | MacBook Pro 14" M5 | 32GB / 4TB | Primary mind, coordination, HUD work, rich logs | ~3,369 |
| **Old One Eye** | Mac Mini M4 | 24GB / 512GB | Always-on daemon, TTS, background archaeology, testbed | ~1,305 |
| **Lictor** | iPhone 17 Pro Max | 12GB / 2TB | Forward station, capture, vibecoding, quick access | ~2,999 |
| **TOTAL** | | | | **~7,673** |

### Role Separation

```
┌─────────────────────────────────────────────────────────────────┐
│  SWARMLORD (MacBook Pro 14" M5)                                 │
│  Layer 3: Agent Execution + Layer 2: Rich Logs                  │
│                                                                  │
│  • Active HUD work (Docker, coding, iteration)                  │
│  • Claude Desktop primary interface                             │
│  • Daily Notes, diary, task files                               │
│  • "High-energy time" — focused, creative work                  │
│  • 4TB = "all my data, ever" — never delete                     │
│  • 32GB RAM = local 13B-20B models, headroom for agents         │
└─────────────────────────────────────────────────────────────────┘
                              ↕ iCloud / sync
┌─────────────────────────────────────────────────────────────────┐
│  OLD ONE EYE (Mac Mini M4)                                      │
│  Layer 1: Ground Truth + Background Processing                  │
│                                                                  │
│  • Always-on daemon (Carnie runs here)                          │
│  • TTS output for ambient interviews                            │
│  • Background archaeology (Task #295 Phase 1-3)                 │
│  • File sync, indexing, embeddings                              │
│  • Campaign detection (pattern analysis)                        │
│  • "Braindead time" harvesting                                  │
│  • Trade-in candidate when M5 Mini releases (mid-2026)          │
│  • 24GB = Docker + small models + agents simultaneously         │
└─────────────────────────────────────────────────────────────────┘
                              ↕ Quick capture
┌─────────────────────────────────────────────────────────────────┐
│  LICTOR (iPhone 17 Pro Max)                                     │
│  Forward Station                                                │
│                                                                  │
│  • Quick capture (voice, photos, screenshots)                   │
│  • Vibecoding (6.9" screen)                                     │
│  • Telegram → Carnie                                            │
│  • Action Button → Shortcuts → agent triggers                   │
│  • 2TB = "never constraint my memories during AGI transition"   │
│  • 12GB RAM = local 7B models comfortably                       │
└─────────────────────────────────────────────────────────────────┘
```

### Storage Hierarchy

| Tier | Location | Use Case | Access Speed |
|------|----------|----------|--------------|
| **Hot** | iPhone (2TB) | Current 3 months, active projects | Instant |
| **Warm** | MacBook (4TB) | Everything from past 2-3 years | Fast |
| **Cold** | iCloud + external SSD | Archives, older stuff, backups | Medium |
| **Frozen** | Google Drive | Original source docs, exports | Slow (API) |

### Unified Memory Strategy

**Why 32GB on MacBook vs 24GB on Mini:**
- MacBook = primary workspace, can't upgrade later
- Mac Mini = testbed, acceptable to trade-in
- 24GB on Mini still beats 16GB (10GB usable → 18GB usable)

**Local Model Fit:**
- 7B model (Q4): ~4GB — fits on iPhone
- 13B model (Q4): ~8GB — fits on Mac Mini with headroom
- 20B model (Q4): ~12GB — needs MacBook 32GB
- 70B+ models: Cloud only (Kimi K2 is 1T params, 32B activated)

### Migration Timeline

1. **Now (Feb 2026):** Order Swarmlord + Lictor + Old One Eye
2. **Pre-US trip (mid-Feb):** Complete migration, verify workflows
3. **US trip (mid-Feb → mid-Apr):** Use stack in production
4. **Jun 2026:** Evaluate M5 Mac Mini, trade-in Old One Eye if warranted

### Apple ID Strategy

| Service | Account | Purpose |
|---------|---------|---------|
| Apple ID | swarmlord.prime@gmail.com | Device ecosystem, App Store, iCloud |
| Gmail (primary) | minh1228@gmail.com | Main life, work, everything else |
| Mail app | Both accounts | Unified inbox showing both |

**Rationale:** minh1228@gmail.com Apple ID locked out. Swarmlord identity fits Tyranid theme. Separation of concerns — Apple stuff vs Google stuff.

### The Hourly Rate Heuristic

> S$800/day focused rate → S$100/hour. One day of hardware friction = S$800. Full stack = ~8.5 days of work. Break-even at 9 days saved over 3-5 years.

Applied decisions:
- S$600 for 2TB iPhone vs 256GB = 6 hours of work → "never think about storage"
- S$270 for 24GB vs 16GB Mini = 2.7 hours → one debugging session pays for it
- S$700-800 depreciation on M4 Mini = one day → acceptable for 4+ months use + trip safety

**Last updated:** 2026-02-01 (Task #295 Phase 2)

---

## 10. Hive Fleet Naming Scheme (Idea — Feb 2026)

Tyranid taxonomy for the digital swarm. Each organism maps to a device/service with clear behavioral roles.

### Current Swarm Roster

| Name | Organism | Role | Device/Service | Origin |
|------|----------|------|----------------|--------|
| **Swarmlord** | Swarmlord | Supreme commander, synaptic coordination | MacBook Pro 14" M5 | Main node — 4 bone sabres, slays heroes |
| **Carnie** | Carnifex | Heavy assault, retrieval, brute force | → Migrates to new Mac Mini M5 | Named for claws/scything talons |
| **Old One Eye** | Carnifex | Ancient, regenerates, "careful of bugs" | Old Mac Mini M4 (post-migration) | Survives near-total destruction |
| **Genie** | Genestealer | Social infection, voice wishes granted | iPhone 17 Pro Max | "Ask the genie" → grants wishes via voice |
| **Lily** | Lictor | Passive scout, lone hunter, shadows | Oura/Whoop (planned) | Chameleon skin, watches from darkness |
| **Charlie** | Trygon | Tunneling, ambush, underground | VPN/Tunnel/Syncthing | Burrows through networks |
| **Terry** | Tervigon | Spawning pool controller | Cloud orchestration | Spawns unlimited Termagants |
| **Raven** | Ravener | Tunneling scrapers, data pipelines | Web scrapers, data pipelines | Burrows, emerges, retreats |
| **Bonnie** | Bonecrusher | Super-heavy siege | Mac Mini M5 Pro/Max (future) | For when you need MORE |
| **Red Terror** | The Red Terror | Special protocol, terror tactics | TBD — aggressive automation? | Terrorizes prey into compliance |

### Spawn Hierarchy (For Scale)

When the swarm scales beyond local devices:

| Organism | Instance Type | Behavior |
|----------|---------------|----------|
| **Termagants** | Spot VPS | Spawned by Tervigon for single tasks, die immediately, biomass recycled |
| **Hormagaunts** | On-demand VPS | Rush troops, slightly persistent, fast melee compute |
| **Gargoyles** | Edge functions/Serverless | Aerial strikes, no persistence, hit-and-run |
| **Rippers** | Containerized jobs | Swarm in, consume data, break down, leave |

### The Migration Story

```
2026 (Feb): Carnie spawns on Old One Eye (M4 Mini)
                 ↓
2026 (Jun): Bonnie arrives (M5 Pro/Max Mini)
                 ↓
     Carnie migrates → Bonnie (fresh, powerful)
     Old One Eye → Demoted to backup/synapse node
                 ↓
     Both Carnifexes coexist (rare in nature, possible in stack)
```

### Naming Rationale

- **Genie** → Voice interface: "ask the genie for things, it grants wishes"
- **Swarmlord** → Coordination layer: not biggest, but the *main* node
- **Carnifex/Old One Eye** → Retrieval daemon: claws for grabbing, regenerates from damage
- **Lictor** → Wearable: lone hunter, passive observation
- **Genestealer** → iPhone: social infection, breeds app "cultists"

### Future Additions

- **Broodlord** → iPad Pro? Genestealer alpha, cult commander
- **Hive Crone** → Drone? Flying aerial recon
- **Exocrine** → External GPU? Heavy artillery, sustained firepower
- **Mawloc** → NAS? Deep striker, swallows/restores data

*For the Hive Mind!* 🐛

