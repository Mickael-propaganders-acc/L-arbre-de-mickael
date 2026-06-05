# ehoy

**(E**ntire **H**istory **o**f **Y**ou) — Personal knowledge corpus enabling AI agents to navigate Minh's entire digital history more effectively than he can himself.

## Mission

Shift from human-centric organization to AI-optimized data structures. Consolidate scattered information into a unified, agent-accessible format. The goal: agents should know this data better than Minh does.

**Ultimate workflow goal:** Claude Desktop as primary work interface for 50-80% of all work queries. Minh has already reached this for personal tasks (hasn't opened apps other than Claude Desktop and occasionally Cursor for days). The real test: whether this scales to fulltime job demands (HUD work, repos, meetings). The vision is doing nearly all work without leaving Claude Desktop.

## Data Sources

| Source | Status | Notes |
|--------|--------|-------|
| Google Drive | Active | ~740 unclassified .gdoc files, classification in progress |
| Obsidian | Active | Local vault nested in ehoy, Daily Notes for session logs |
| Notion | Planned | — |
| Claude chat logs | Planned | — |
| ChatGPT chat logs | Planned | — |
| Messaging (Telegram, WhatsApp) | Planned | CRM-like response reminders |

## Claude Features & Tools In Use

Documenting which Claude/Anthropic features are actively used in ehoy workflows.

| Feature | Status | Notes |
|---------|--------|-------|
| Filesystem MCP | Active | Primary interface for local file operations |
| Personal Preferences | Active | CPP in `.claude/`, iterated heavily |
| Memory System | Active | Persistent context across conversations |
| Memory User Edits | Active | `memory_user_edits` tool for explicit memory storage |
| Past Chats Search | Active | `conversation_search` + `recent_chats` for history |
| Google Drive Connector | Active | Drive search + fetch via Claude Web/Desktop |
| Linear Connector | Active | Task management integration |
| Gmail/Calendar Connectors | Active | Email and scheduling integration |
| Supermemory MCP | Active | Semantic search layer (billing sync issues noted) |
| Windows-MCP | Active | PowerShell, app control, desktop state |
| Computer Use Environment | Available | Linux VM for file creation, scripts, deliverables |
| Persistent Artifact Storage | Untested | `window.storage` API for stateful artifacts |
| AI-Powered Artifacts | Untested | Artifacts calling Claude API directly |
| Deep Research Mode | Untested | Multi-step research with citations |
| Claude for Chrome (beta) | Untested | Browsing agent for web automation |
| Claude for Excel (beta) | Untested | Spreadsheet agent |
| Claude Code CLI | Active | Terminal agent, worktrees, hooks |

**Exploring:** See `new_tools_to_explore.md` for features worth trying but not yet actively used.

## Agent Stack

| Interface | Purpose |
|-----------|---------|
| Claude Desktop | MCP filesystem access, personal preferences |
| Claude Code | Terminal agent, execution-focused |
| Claude Web | Brainstorming, preferences/memory features |
| Cursor | Diff viewing, version control |

## Toolkit

Tools in `toolkit/` — in active development, changes logged below.

| Tool | Purpose | Last Updated |
|------|---------|--------------|
| `config.py` | Shared configuration, data classes | 2025-12-29 |
| `mapping_utils.py` | Shared utilities for filesystem mapping | 2026-01-03 |
| `google_drive_mapping_folder_tree.py` | Google Drive folder structure | 2026-01-03 |
| `google_drive_mapping_file_map.py` | Google Drive full file map | 2026-01-03 |
| `obsidian_mapping_folder_tree.py` | Obsidian Vault folder structure | 2026-01-03 |
| `obsidian_mapping_file_map.py` | Obsidian Vault full file map | 2026-01-03 |
| `update_all_maps.py` | Single trigger for all map updates | 2026-01-03 |
| `google_drive_api.py` | Low-level Google Drive API | 2026-01-01 |
| `google_drive_reader.py` | High-level document reading | 2026-01-01 |
| `google_drive_summaries.py` | Searchable document registry | 2026-01-01 |
| `google_drive_log.py` | Operation audit trail | 2026-01-01 |
| `google_drive_summarizer.py` | AI summarization | 2026-01-01 |
| `google_drive_classification.py` | AI classification | 2026-01-01 |
| `google_drive_file_mover.py` | File operations | 2026-01-01 |
| `google_drive_classifier.py` | Classification orchestrator | 2026-01-01 |
| `task_manager.py` | Task CLI (focused view default) | 2026-01-03 |

> **TODO:** Make tool descriptions fields/variables that update globally (see task #40 in `tasks/todo.csv`)

## Classification Context

See `Projects/about-me/README.md` for Minh's background. For deeper personality/working style context, see `.claude/claude personal preferences latest.md`.

## Project Structure

Projects live in `Obsidian Vault/Projects/{project}/` with:
- `README.md` — notes, context (history via project-history.md command)
- Project-specific data/code files (e.g., `hud/liveweb/tasks.yaml`)
- Subprojects can nest (e.g., `hud/liveweb/` under `hud/`)

Reference docs (about-me.md, claude-preferences.md) stay at Projects root.

## Key Files

| File | Purpose |
|------|---------|
| `.claude/CLAUDE.md` | Agent operating instructions |
| `.claude/claude personal preferences latest.md` | Desktop preferences (version-controlled backup) |
| `.claude/commands/project-history.md` | View project changelog from archive |
| `.claude/commands/session-notes.md` | Session logging protocol |
| `Obsidian Vault/Projects/about-me/README.md` | Minh's background for classification |
| `maps/` | Filesystem maps (Drive + Obsidian) |
| `tasks/todo.csv` | Active tasks |
| `tasks/task_archive.csv` | Completed tasks |
| `Obsidian Vault/Projects/self-improving-agents/` | Agent scaffold patterns (Boris, Simon) |
| `../ehoy-data/claude app/` | Deep Research outputs (artifacts exported from Claude) |
| `data/` | Classification outputs, document summaries |

## Navigation

**All filesystem navigation should start from `maps/`.** Don't hardcode paths that might change.

```bash
# Refresh all maps
python toolkit/update_all_maps.py

# Check when maps were last updated
python toolkit/update_all_maps.py --timestamps

# Update only Drive or Obsidian
python toolkit/update_all_maps.py --drive
python toolkit/update_all_maps.py --obsidian
```

Maps are the single source of truth for filesystem structure. If a path seems wrong, refresh maps first.

## History

For project history, use `.claude/commands/project-history.md` command.
