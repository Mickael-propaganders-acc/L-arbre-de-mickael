# Task #492: Deep Clean and Refactor ehoy Repo + Obsidian Vault

**Status:** done
**Assigned:** carnie (coordination) + human (decisions)
**Created:** 2026-03-05
**Due:** 2026-03-14 (pushed from 2026-03-08)

## Slack Thread
Channel: C08HLS8N831 | Thread: 1773188782.682499

---

## Objective

Full structural cleanup of the ehoy repo. The repo grew organically across Windows → Mac migration, Desktop → OpenClaw migration, and 3 months of agent work. Now it needs a deliberate pass to:
1. Consolidate duplicate/scattered content
2. Establish clear folder conventions
3. Remove stale artifacts
4. Make navigation intuitive for all agents (Claude Code, Desktop, Carnie, Peter)

---

## Completed Work

### Phase 0: Scratchpad Triage (2026-03-10, Carnie)
- [x] Scattered daily reviews (Jan 23 .md, Feb 5-8 .json) → carnie archive/headless-daily-reviews/
- [x] `daily-notes/2026-01-30.md` → `Obsidian Vault/Daily Notes/` (proper home)
- [x] `diary/2026-02-20-artistry-and-craft.md` → `Obsidian Vault/Personal/diary/` (was promised Feb 20, never moved)
- [x] `cpp-adaptation-changelog.md` removed (info already in Feb 19 Daily Note)
- [x] `liveweb-analysis/` → carnie archive
- [x] `migration/` → carnie archive
- [x] `test.b64` removed (test artifact)
- [x] Mar 10 due dates → pushed to Mar 14

**Commits:** ehoy `82fcb81`, `07c1388` | carnie `7f79f69`

### Phase 1: Structure Decisions (2026-03-10 late night, Carnie + Minh)
- [x] `references/` → `sources/` (1 file)
- [x] `.claude/SOUL.md` + `.claude/USER.md` → repo root (symlinks updated)
- [x] `.claude/reference/` → `architecture/` (16 files)
- [x] `.claude/diary/` → `diary/` at root (18 files)
- [x] Killed duplicate `Projects/side-projects/investing/` and `Projects/claude-preferences/`

### Phase 2: Vault Flatten (2026-03-11 early morning, Carnie)
- [x] Flattened `Obsidian Vault/` to repo root (245 files) — ehoy IS the vault
- [x] Merged `Notes/` into `Personal/` (health, fashion, relationships, People, research — 9 files)
- [x] `.claude/scratchpad/tasks/` → `tasks/task-files/` (40 files)
- [x] Updated all path references across 26 live files (claude.md, architecture docs, skills, scripts, cron)
- [x] Archived cold zone (What/, Who To/, How To/, Assets/, orphans) → `archive/obsidian-vault-legacy/`
- [x] Rewrote README.md with agent-first purpose statement
- [x] Created #510 (sort legacy archive), #509 (git history analyzer)
- [x] Fixed stale refs in carnie MEMORY.md + scripts/cleanup.md
- [x] Added `.obsidian/workspace.json` to `.gitignore`

**Commit chain:** `dce046a` → `2c38eda` → `3aa3a19` → `c8c4e40` → `145d3c3` → `d303629` → `15c751c` → `c9ac91a` → `ee65bec`

### Phase 3: MacBook + Obsidian Setup (2026-03-11 evening, Carnie via node)
- [x] `git pull --ff-only` on MacBook — 372 file changes pulled
- [x] Obsidian vault re-pointed: `~/Documents/Obsidian Vault` → `~/local/ehoy`
- [x] Obsidian Sync setup in progress (Minh doing GUI steps)

### Phase 4: Backlog Triage (2026-03-11, Carnie)
- [x] Archived #449 (vault vs ehoy distinction — done by refactor)
- [x] Archived #452 (split carnie.md bugfixes — done Mar 7)

---

## Phase 1: Repo Structure Audit (proposed)

### 1A. `.claude/` directory — what's standard vs custom

**Standard Claude Code convention:**
- `.claude/claude.md` (or `CLAUDE.md`) — agent instructions ✅
- `.claude/settings.json` — shared permissions ✅
- `.claude/settings.local.json` — local permissions ✅

**Custom ehoy additions (needs decision):**
- `.claude/SOUL.md` + `.claude/USER.md` — philosophy & user context
- `.claude/diary/` — 13 diary entries + questions.md
- `.claude/reference/` — 9 reference docs across 2 levels (platform-specific)
- `.claude/scratchpad/` — README + inbox/outbox + 37 task files
- `.claude/skills/` — 6 skills (standard Claude Code convention, keep as-is)

**Question:** Should we keep everything under `.claude/` or promote some to repo root?

**Proposal:** `.claude/skills/` and `.claude/settings*` are standard — keep them. Everything else could live at repo root for better visibility and cross-agent access. Specifically:
- `SOUL.md` + `USER.md` → already at root for OpenClaw agents (via symlink). Could canonicalize at root.
- `diary/` → move to root (or merge into Obsidian Vault/Personal/diary/)
- `reference/` → already a root `references/` dir with one file. MERGE `.claude/reference/` into root `references/` (or vice versa).
- `scratchpad/` → the name is Claude Code-specific. Could rename to something more universal.

### 1B. Root-level duplication

**Two `references` directories:**
- `references/` (root) — contains only `external-sources.csv`
- `.claude/reference/` — 9 platform/tool reference docs

**→ Decision needed:** Merge into one? Which name? (`reference/` vs `references/`)

**Two task locations:**
- `tasks/` (root) — `todo.csv`, `task-archive.csv`, `project_ids.csv`
- `.claude/scratchpad/tasks/` — 37 individual task files (detailed specs for agent execution)

**→ Decision needed:** These serve different purposes (CSV index vs detailed specs). Keep separate or combine? Could do `tasks/todo.csv` + `tasks/archive.csv` + `tasks/specs/` (moving scratchpad task files into tasks/).

**Stale root files:**
- `py311_packages.txt`, `py313_packages.txt` — Windows-era package lists. Archive?
- `requirements.txt` — still needed?
- `README.md` — references `maps/`, `data/`, `secrets/` directories that don't exist. Needs rewrite.

### 1C. Obsidian Vault cleanup

**Vault root orphans:**
- `Tags summary.md` — old tag index, likely stale
- `Untitled.base`, `Untitled.canvas` — empty Obsidian artifacts
- `Year In Review -2023.md` — could move to `Personal/`

**Daily Notes junk:**
- `October.md` — undated notes from ~Oct 2023, raw thoughts
- `Untitled.md`, `Untitled 1.md` — empty files
- `book.md` — short reading list
- `gpt5 key real.md` — old GPT-5 model download info (likely obsolete)

**→ Proposal:** Delete empty files. Archive October.md + book.md + gpt5 key. Move Year In Review.

**Duplicate folders:**
1. **Investing:** `Projects/side-projects/investing/` has old portfolio snapshots + script that are duplicated in `Personal/admin/ev-calculations/personal-finance/investing/` (which is the canonical location per MEMORY.md)
   - **→ Delete** `Projects/side-projects/investing/` (stale duplicate)

2. **Claude preferences:** Both `Projects/claude-preferences/` and `Projects/side-projects/claude-preferences/` exist
   - **→ Check** if either has unique content, then consolidate

**Stale/legacy folders:**
- `What/` — old Obsidian MOC (Map of Content) structure: "AI Hub", "EA", "Research" etc. Predates the Projects/Notes reorganization.
- `Who To/` — contact lists by category. Could merge into `Contacts/`.
- `How To/` — knowledge base entries (dating, AI tools, prompts, programming). Some may be outdated.

**→ These are lower priority but worth flagging.** The What/Who/How structure is from early Obsidian days and doesn't match the current Notes/Projects/Personal taxonomy.

### 1D. Agent coordination artifacts

**Inbox/outbox system (.claude/scratchpad/):**
- `carnie-inbox.md` + `carnie-outbox.md` — cross-agent messaging. Is this still used? Slack threads replaced this.
- **→ Decision needed:** Archive if superseded by Slack.

**37 task spec files:**
- Many reference completed or cancelled tasks
- Should audit against todo.csv status and archive completed ones

---

## Phase 2: Execute (after Minh's decisions)

Execution order:
1. Root-level consolidation (references, tasks structure)
2. .claude/ cleanup (promote files, archive stale)
3. Obsidian Vault dedup + orphan cleanup
4. README.md rewrite (accurate structure)
5. Update claude.md navigation tables to reflect new paths
6. Grep all docs for broken path references

---

## Progress Log

| Date | Agent | Update |
|------|-------|--------|
| 2026-03-10 17:40 | carnie | Phase 0 complete — scratchpad triage shipped |
| 2026-03-10 17:55 | carnie | Full repo audit complete, task file created with proposals |
| 2026-03-10 22:15 | carnie | Phase 0.5 — archived inbox/outbox + stale package lists |
| 2026-03-10 23:15 | carnie | Structural discussion w/ Minh — decisions on architecture, sources, diary, rules, vault org |
| 2026-03-10 23:40 | carnie | Changes 1+3+5 shipped: `references/`→`sources/`, SOUL+USER→root, `.claude/reference/`→`architecture/`. All internal refs updated across claude.md, skills, todo.csv, daily review prompt, carnie symlinks. Verification pass clean. |
| 2026-03-10 23:40 | carnie | Created #509 git-commit-history usage analyzer task |
| 2026-03-11 00:30 | carnie | diary/ moved to root (18 files). artistry entry moved back from vault to diary/. |
| 2026-03-11 01:00 | carnie | Obsidian Vault/ flattened to repo root (245 files). .obsidian/, Daily Notes/, Personal/, Projects/, Contacts/ now at top level. |
| 2026-03-11 01:30 | carnie | Notes/ merged into Personal/ — health, fashion, relationships, People, research (9 files). Two-category model: Personal + Projects. |
| 2026-03-11 02:00 | carnie | `.claude/scratchpad/tasks/` → `tasks/task-files/` (40 files). Tasks consolidated under tasks/. |
| 2026-03-11 02:30 | carnie | Full path reference update pass across 26 live files: claude.md, all architecture/ docs, skills, scripts/config.py, project_ids.csv, todo.csv, daily review prompt, cron jobs. |
| 2026-03-11 03:00 | carnie | Cold zone archived to `archive/obsidian-vault-legacy/` — What/, Who To/, How To/, Assets/, orphan files. Created #510 for sorting. |
| 2026-03-11 03:30 | carnie | README.md rewritten with agent-first purpose statement + current structure. |
| 2026-03-11 04:00 | carnie | Fixed stale refs in carnie MEMORY.md, scripts/cleanup.md. Peter-bot clean. .obsidian/workspace.json added to .gitignore. |
| 2026-03-11 04:30 | carnie | Marked #449 done. Commit chain: dce046a → 2c38eda → 3aa3a19 → c8c4e40 → 145d3c3 → d303629 → 15c751c → c9ac91a → ee65bec. |
| 2026-03-11 18:11 | carnie | MacBook node: `git pull` — 372 file changes pulled clean (fast-forward). |
| 2026-03-11 18:12 | carnie | Obsidian vault re-pointed: `/Users/minh/Documents/Obsidian Vault` → `/Users/minh/local/ehoy`. Obsidian launched with new vault. |
| 2026-03-11 18:51 | carnie | Backlog triage: identified 5 done / 8 quick wins / 4 blocked. Archived #449 + #452. |
| 2026-03-11 22:31 | carnie | **TASK FINISHED #492:** Deep clean and refactor ehoy repo + Obsidian Vault. Marked done and archived. |
