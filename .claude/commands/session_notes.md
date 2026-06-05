# Session Notes

How to write session logs and maintain context across Claude interfaces.

## Two-Layer System

| Layer | Purpose | Density |
|-------|---------|---------|
| **Project MD** | Condensed changelog, agent's first read | Light — date, one-liner, link |
| **Daily Note** | Full session detail, source of truth | Dense — decisions, files, context |

**Agent behavior:** Read Project MD for overview. Query Daily Notes via links when more context needed.

---

## Daily Notes

**Location:** `Obsidian Vault/Daily Notes/YYYY-MM-DD.md`

One note per day. All interfaces append to the same file.

### Template

```markdown
# YYYY-MM-DD

## Minh Notes
<!-- Minh's scratchpad - agents don't write here -->

---
```

Session entries go below the divider.

### Entry Format

```markdown
---

## HH:MM — [Interface]

**Project:** [[project-name]]

**Working on:** [Current task/goal]

**Changes:**
- [What was built/modified/decided]
- [Files changed if applicable]

**Context:** [Why this matters, decisions made, tradeoffs considered]

**Next:** [Immediate next steps, if not obvious]

[Chat: https://claude.ai/chat/{uuid}]  <!-- Claude Web only -->

*Claude Opus 4.5 via Claude Web — 2025-12-31 03:45*
```

### Interface Labels
- `Claude Web` — browser chat (claude.ai)
- `Claude Desktop` — desktop app with MCP
- `Claude Code` — terminal agent

### What Makes a Good Daily Note Entry

Dense > sparse. Include:
- Specific decisions and their reasoning
- Files created/modified with paths
- Commands run, errors hit, solutions found
- Links to relevant Project MDs
- Context a future agent would need to continue

---

## Project MDs

**Location:** `Obsidian Vault/Projects/project-name.md`

Condensed changelog that points to Daily Notes.

### Template

```markdown
# Project Name

Brief description of what this project is.

## Changelog

| Date | Change | Daily Note |
|------|--------|------------|
| 2025-12-31 | Context architecture unification | [[2025-12-31#04:30]] |
| 2025-12-30 | Task system refactor | [[2025-12-30]] |
```

### When to Update

Append a row when:
- Session touched this project
- Significant change or decision made
- New capability added

Keep entries to one line. Details live in the linked Daily Note.

**Special case — ehoy toolkit:** When editing any script in `toolkit/`, update the "Last Updated" column in the tool table in `Projects/ehoy.md`.

---

## Resuming Sessions

### What Each Interface Has Automatically

| Interface | Has Automatically | Needs to Load |
|-----------|-------------------|---------------|
| **Claude Web** | Personal preferences | Project MD, Daily Notes, tasks.csv |
| **Claude Desktop** | Personal preferences | Project MD, Daily Notes, tasks.csv |
| **Claude Code** | CLAUDE.md | Project MD, Daily Notes |

### Resume Commands

**Claude Desktop / Claude Code:**
```
Read Projects/[project].md and today's Daily Note, then continue.
```

**Claude Web:**
- Upload Project MD + recent Daily Note(s), or
- Paste relevant sections into message

### Querying for Depth

If Project MD doesn't have enough context:
1. Check the Daily Note links in the changelog
2. Read the specific section (e.g., `[[2025-12-31#04:30]]`)
3. Use `conversation_search` for older context not yet in notes

---

## Agent Signature

Always end entries with:
```
*[Model] via [Interface] — [YYYY-MM-DD HH:MM]*
```

## Chat Links

Claude Web sessions include: `[Chat: https://claude.ai/chat/{uuid}]`

Claude Desktop and Claude Code don't generate chat URLs.

---

## Task Management

**Location:** `tasks/tasks.csv`

### ID System

8-digit sequential IDs (00000001, 00000002...). When adding a new task:
1. Find the highest existing ID
2. Increment by 1
3. Pad to 8 digits

IDs never change, never get reused. The age of a task is visible from how far back its ID is.

### Fields

| Field | Description |
|-------|-------------|
| `id` | 8-digit sequential, never changes |
| `title` | Short description |
| `status` | idea → backlog → ready → active → done |
| `priority` | high / medium / low |
| `category` | human, classification, tooling, search, agent, etc. |
| `project` | ehoy, claude-preferences, HUD (comma-separated for multi) |
| `created` | Date task was created |
| `done_session` | Date of Daily Note where completion was logged (blank if not done) |
| `notes` | Context, blockers, details |

### Marking Tasks Complete

When a task is completed:
1. Set `status` to `done`
2. Set `done_session` to today's date (YYYY-MM-DD)
3. In the Daily Note entry, include: "**Completed:** [ID] [title]"

### Retroactive Completions

If a task is discovered done but was never logged:
1. Mark done with *today's* session date (no backdating)
2. Note in today's Daily Note: "Retroactively marked complete: [ID] [title]"

---

## After Writing an Entry

1. Update the relevant Project MD changelog
2. If tasks were completed, update `tasks.csv` with `done_session`
3. Tell the user: "Session logged to Daily Note and [[project]] updated."
