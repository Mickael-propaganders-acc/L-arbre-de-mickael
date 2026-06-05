<!-- DEPRECATED 2026-02-25: Session-notes functionality split into:
  - Daily review prompt: prompts/daily-review-latest.md (logging, philosophy, citations)
  - Todo task manager: .claude/skills/todo-task-manager/SKILL.md (task ops)
  - External references: ehoy/references/external-sources.csv (citation DB)
  This file is archived for historical reference only. -->

---
name: session-notes
description: Defines Daily Note format, logging triggers, and session signatures. Invoked when logging sessions, creating notes, recording work, or starting conversations involving file changes.
---

# Session Notes

*Audience: Desktop (primarily) — agents invoke `/agent-task-workflow`*

| Topic | File |
|-------|------|
| Transcript paths, journal.txt, compaction | [compaction-and-transcripts.md](compaction-and-transcripts.md) |

---

## First Action

**Desktop:** See `.claude/reference/claude-desktop.md` → First Action: State-Tool

**Claude Code:** Use native timestamp: `date +"%H:%M"`

If timestamp unavailable, use `(time unknown)`. Never guess.

---

## Logging Triggers

| Trigger | Action |
|---------|--------|
| **Any work** | → Daily Note (Problem → Solution → Changes) |
| **Planned task done** | → Daily Note with **TASK FINISHED #[ID]** + move to archive |
| **Spontaneous substantive change** | → Daily Note + append directly to archive |
| **Exploration/discussion only** | → Daily Note only, no archive entry |
| **Session end** | → Final log + run daily-review if applicable |
| **Stuck** | → Claude Code: invoke `/agent-task-workflow` call-for-help |

**The archive heuristic:** "Would this show up in a project changelog?" If yes → archive. If no → Daily Note only. See [Task Management](#task-management) section below for task ID assignment and CSV operations.

---

## Daily Note Format

**Location:** `Obsidian Vault/Daily Notes/YYYY-MM-DD.md`

One note per day. All interfaces append to the same file.

**Every Sunday, please start the note with IT'S CLAUDESDAY.**

**Template:**
```markdown
# YYYY-MM-DD

## Minh Notes
<!-- Minh's scratchpad - agents don't write here -->

---

## HH:MM — [Brief title] [1]

**Problem:** [What challenge/friction/need prompted this work]

**Solution:** [What was done and why this approach]

**Changes:**
- [Specific files/systems modified]

**Next:** [If not obvious]

*Claude Opus 4.5 via Claude Desktop — 2025-12-31 03:45*

---

## References

### Chat Links
[1] https://claude.ai/chat/{uuid} — "Chat title" from Project "ehoy"

### External Sources
[S1] URL — Brief description (if any external sources used)
```

See [Citation System](#citation-system) section below for citation numbering, external sources, and multi-project sessions.

**Reminders (for tasks with due dates):**
Position ABOVE Minh Notes, immediately after H1 date header:
```markdown
# YYYY-MM-DD

**REMINDER TODAY:** [Task title] (#[ID]) — assigned [[YYYY-MM-DD#HH:MM]]

---

## Minh Notes
```

---

## Examples

**Example 1: Good work entry (Problem/Solution/Changes)**
```markdown
## 14:30 — Fix auth token refresh [1]

**Problem:** Users getting logged out randomly — token wasn't refreshing before expiry

**Solution:** Added 5-minute buffer to token refresh check, now refreshes at 55 minutes instead of waiting for 60-minute expiry

**Changes:**
- `src/auth/tokenManager.ts` — added REFRESH_BUFFER_MS constant, updated shouldRefresh()

*Claude Opus 4.5 via Claude Desktop — 2026-01-18 14:30*
```

**Example 2: Task completion entry**
```markdown
## 16:00 — Complete CRM integration [2]

**TASK FINISHED #00000125:** Implement CRM base schema

**Problem:** Needed customer data model for the new CRM feature

**Solution:** Created normalized schema with Customer, Contact, and Interaction tables

**Changes:**
- `db/migrations/001_crm_schema.sql` — new migration
- `src/models/crm/` — Customer.ts, Contact.ts, Interaction.ts

*Claude Opus 4.5 via Claude Desktop — 2026-01-18 16:00*
```

**Example 3: Exploration only (no archive)**
```markdown
## 11:00 — Research auth libraries [1]

**Problem:** Evaluating options for auth system — need to pick between Clerk, Auth0, and custom

**Solution:** Compared features, pricing, integration effort. Clerk fits best for our scale. No code changes yet.

**Changes:** None (research only)

**Next:** Create task to implement Clerk integration

*Claude Opus 4.5 via Claude Desktop — 2026-01-18 11:00*
```

---

## Good Entries

**Good entries include:**
- **Problem → Solution structure:** Why this work happened, not just what changed
- **Minh's reasoning when he gives it:** Capture the detail, not just the conclusion
- **Direct quotes when his phrasing captures something** (see CPP for examples)
- Files created/modified with paths
- Context a future agent needs to continue

**NEVER include:** API keys, tokens, passwords, or secrets (even partial).

**Why we log:** Context windows are finite. Sessions end. Compaction loses micro-decisions. Logging externalizes what would otherwise vanish — so future agents (and Minh) can reconstruct not just *what* happened but *why*. For transcript handling and compaction details, see [compaction-and-transcripts.md](compaction-and-transcripts.md).

**The bottleneck is context, not tokens.** Rich logging now enables faster iteration later.

**Resuming a session:** "Read Projects/ehoy/README.md and today's Daily Note, then continue."

---

## Agent Logging

**Agents: Invoke `/agent-task-workflow` for your workflow.** Agents log to `scratchpad/`, not Daily Notes.

**At signoff, Desktop adds to Daily Note:**
```markdown
## Agent Work
- #125 crm-draft — done, base schema implemented
- #121 toolkit-audit — in progress, reviewing scripts
```

One line per task touched. Full details stay in the task file.

---

## Citation System

*Inlined from chat-link-format.md*

Two types of citations:
- **[N]** — Chat links (Claude conversations)
- **[SN]** — Source links (external URLs: docs, blog posts, papers, tools)

List all citations at the bottom of the daily note under **References**.

### References Section Format

```markdown
## References

### Chat Links
[1] https://claude.ai/chat/abc123 — "Title" from Project "ehoy"
[2] https://claude.ai/chat/def456 — "Another chat" from Project "hud"

### External Sources
[S1] https://platform.claude.com/docs/... — Anthropic Agent Skills docs
[S2] https://simonwillison.net/... — Simon Willison on Claude Code patterns
```

**Inline usage:**
- Chat: `## 14:30 — Implement auth flow [1]`
- Source: `Based on patterns from [S1], created new skill structure.`

### Chat Link Format

```
[N] URL — "Title" from Project "project-name"
```

**Example:**
```
[1] https://claude.ai/chat/abc123-def456 — "Auth implementation" from Project "ehoy"
```

### Multi-Project Sessions

When a session spans multiple projects:

```
[1] https://claude.ai/chat/abc123 — "Cross-project refactor" from Projects "ehoy, hud"
```

### Claude Code Notes

- **CLI:** Has no chat URL — note session title if known
- **Desktop Local (VS Code/Cursor):** Include worktree name if applicable

### Interface Labels

**Full list:** See `.claude/reference/claude-desktop.md` and `.claude/reference/claude-code.md`

---

## Task Management

*Inlined from task-management.md*

### Locations

- **Active tasks:** `tasks/todo.csv`
- **Completed tasks:** `tasks/task_archive.csv`

### Task IDs

8-digit sequential (00000001, 00000002...). Find highest, increment, pad. **Never reuse.**

**Before creating a new task ID:** Check BOTH `todo.csv` AND `task_archive.csv` for the highest existing ID.

Bash one-liner:
```bash
todo=$(grep -oP '^\d+' ~/local/ehoy/tasks/todo.csv | sort -n | tail -1)
arch=$(grep -oP '^\d+' ~/local/ehoy/tasks/task_archive.csv | sort -n | tail -1)
echo $(( todo > arch ? todo + 1 : arch + 1 ))
```

### CSV Fields

**todo.csv:** `id` | `title` | `status` (idea→backlog→ready→active) | `category` | `project` | `created` | `due` | `leverage` | `notes` | `agent_id`

**task_archive.csv:** `id` | `title` | `status` | `category` | `project` | `created` | `due` | `leverage` | `notes` | `done_session` | `done_notes`

### Completing Planned Tasks

1. Move row from `todo.csv` to `task_archive.csv`
2. Set `done_session` to today's date
3. In Daily Note: "**TASK FINISHED #[ID]:** [title]"

### Spontaneous Work (Not From Todo)

Work that wasn't planned but is substantive enough for the archive.

1. Get last ID: `tail -1 tasks/task_archive.csv` → parse ID → increment → pad to 8 digits
2. Append directly to `task_archive.csv`:
   - `id`: new 8-digit ID
   - `title`: what was done
   - `status`: "done"
   - `category`: "human" or infer
   - `project`: project name
   - `created`: date it happened
   - `due`: (leave empty)
   - `leverage`: brief rationale if notable
   - `notes`: context / daily note link
   - `done_session`: same as created
   - `done_notes`: completion summary
3. In Daily Note: same format as planned tasks

### The Archive Heuristic

"Would this show up in a project changelog?" If yes → archive. If no → Daily Note only.

| Scenario | Archive? | Why |
|----------|----------|-----|
| 30-min bugfix that changes behavior | Yes | Substantive change |
| Quick answer to a question | No | Discussion only |
| New script in toolkit/ | Yes | New artifact |
| Research/exploration session | No | No lasting change |
| Refactored 3 files | Yes | Code changed |
| Decided NOT to do something | Maybe | If decision is significant, log rationale in Daily Note |

**Project history:** Use `/project-history` skill to filter archive by project.
