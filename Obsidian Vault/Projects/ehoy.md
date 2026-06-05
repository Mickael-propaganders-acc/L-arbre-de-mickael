# ehoy

**(E**ntire **H**istory **o**f **Y**ou) — Personal knowledge corpus enabling AI agents to navigate Minh's entire digital history more effectively than he can himself.

## Mission

Shift from human-centric organization to AI-optimized data structures. Consolidate scattered information into a unified, agent-accessible format. The goal: agents should know this data better than Minh does.

## Data Sources

| Source | Status | Notes |
|--------|--------|-------|
| Google Drive | Active | ~740 unclassified .gdoc files, classification in progress |
| Obsidian | Active | Local vault nested in ehoy, Daily Notes for session logs |
| Notion | Planned | — |
| Claude chat logs | Planned | — |
| ChatGPT chat logs | Planned | — |
| Messaging (Telegram, WhatsApp) | Planned | CRM-like response reminders |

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
| `google_drive_api.py` | Low-level Google Drive API | 2026-01-01 |
| `google_drive_reader.py` | High-level document reading | 2026-01-01 |
| `google_drive_folder_tree.py` | Folder structure + file maps | 2026-01-01 |
| `google_drive_summaries.py` | Searchable document registry | 2026-01-01 |
| `google_drive_log.py` | Operation audit trail | 2026-01-01 |
| `google_drive_summarizer.py` | AI summarization | 2026-01-01 |
| `google_drive_classification.py` | AI classification | 2026-01-01 |
| `google_drive_file_mover.py` | File operations | 2026-01-01 |
| `google_drive_classifier.py` | Classification orchestrator | 2026-01-01 |
| `task_manager.py` | Task CLI | 2025-12-30 |

> **TODO:** Make tool descriptions fields/variables that update globally (see task #40 in `tasks/tasks.csv`)

## Classification Context

See `Projects/about-me.md` for Minh's background. For deeper personality/working style context, see `.claude/claude personal preferences latest.md`.

## Key Files

| File | Purpose |
|------|---------|
| `.claude/CLAUDE.md` | Agent operating instructions |
| `.claude/claude personal preferences latest.md` | Desktop preferences (version-controlled backup) |
| `.claude/commands/session_notes.md` | Session logging protocol |
| `Obsidian Vault/Projects/about-me.md` | Minh's background for classification |
| `tasks/tasks.csv` | Task backlog |
| `data/` | Classification outputs, document summaries |

## Changelog

| Date | Change | Daily Note |
|------|--------|------------|
| 2026-01-01 | Toolkit refactor: renamed 9 scripts with `google_drive_` prefix, added Worktree Setup to CLAUDE.md | [[2026-01-01#10:30]] |
| 2026-01-01 | Task system refactor: 8-digit stable IDs, project field, done_session tracking, Process Design in CLAUDE.md | [[2026-01-01#09:15]] |
| 2025-12-31 | CLAUDE.md refactored: general principles vs coding-specific, created about-me.md | [[2025-12-31#05:45]] |
| 2025-12-31 | Consolidated README into ehoy.md, added tool table, data sources, agent stack | [[2025-12-31#05:30]] |
| 2025-12-31 | Simplified logging: removed redundant files, leaner preferences file, Project MDs as context staging | [[2025-12-31#05:15]] |
| 2025-12-31 | File renames, retroactive Daily Note formatting | [[2025-12-31#05:00]] |
| 2025-12-31 | Two-layer logging system (Project MDs + Daily Notes), renamed handoff.md → session_notes.md | [[2025-12-31#04:45]] |
| 2025-12-31 | Added preference edit logging, MCP project instructions | [[2025-12-31#04:30]] |
| 2025-12-31 | Merged session-continuity.md into handoff.md | [[2025-12-31#04:15]] |
| 2025-12-31 | Context architecture unification, multi-interface Daily Notes format | [[2025-12-31#03:45]] |
| 2025-12-30 | Task system refactor (CSV + CLI), Obsidian integration, logging enhancements | [[2025-12-30]] |
| 2025-12-29 | Initial toolkit build — Drive API, classification system, modular tools | [[2025-12-29]] |
