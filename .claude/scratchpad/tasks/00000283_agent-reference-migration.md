# Task #283: Agent Reference Structure Migration

## Prompt

Create `.claude/reference/` with platform-specific instruction files for different agent surfaces (Desktop, Claude Code, Clawdbot). Migrate relevant instructions from existing files.

### Structure to Create
```
.claude/reference/
  desktop.md    # conversation patterns, no-tools context
  code.md       # task workflow, filesystem, commits
  clawdbot.md   # heartbeat, groups, messaging, VPS architecture + debugging
```

Core/universal instructions stay in CLAUDE.md — these files are for **platform-specific** additions only.

### Phase 1: Scaffold + Clawdbot Docs ✅ DONE
1. Create `.claude/reference/` directory
2. Create `clawdbot.md` with comprehensive architecture docs

### Phase 2: Migrate Clawdbot Instructions
- Search `.claude/` files for clawdbot-specific references
- Move to `reference/clawdbot.md`
- Update source files to point to reference

### Phase 3: Create code.md
- Extract Claude Code specific patterns from CLAUDE.md
- Task workflow references
- Filesystem navigation patterns
- Commit conventions
- Tool selection guidance (Filesystem MCP vs other tools)
- Platform edge cases (Desktop vs Code context)

### Phase 4: Create desktop.md (First Pass)
- Search CPP and CLAUDE.md for desktop-specific instructions
- Move clearly standalone instructions (safe moves only)
- Flag ambiguous ones for second pass review

### Phase 5: Update CLAUDE.md
- Add reference loading instructions at top
- Pattern: each agent loads CLAUDE.md → then reference/{surface}.md

## Verification

- [x] `.claude/reference/` directory exists
- [x] `reference/clawdbot.md` exists with SSH command, config location, restart commands
- [x] `reference/code.md` exists with task workflow pointers
- [x] `reference/desktop.md` exists (can be minimal first pass)
- [x] CLAUDE.md has reference loading instructions
- [x] No duplicate instructions between CLAUDE.md and reference files

## Progress

### 2026-01-29 15:30 - Phase 1 Complete

**Created:**
- `.claude/reference/` directory
- `.claude/reference/clawdbot.md` (225 lines)

**clawdbot.md contents:**
- Architecture diagram (ehoy as Swarmlord, clawdbot as Carnifex)
- Connection details (GCP, Tailscale IPs, ports)
- SSH access patterns (gcloud vs direct)
- Config file structure with model configuration examples
- Gateway management commands (start/stop/restart/logs)
- Debugging section with common issues and fixes
- Node pairing instructions for Windows
- Key learnings from setup

**Context source:** Task #277 VPS setup + model config update (switched fallback to `anthropic/claude-opus-4-5`)

### 2026-01-29 15:42 - All Phases Complete

**Phase 2:** Updated CLAUDE.md `<clawdbot_integration>` to reference `reference/clawdbot.md`

**Phase 3:** Created `reference/code.md` (115 lines)
- Environment (native Windows, python works directly)
- Session start checklist
- Task workflow with file locations
- Safety rails
- Tool selection table
- Efficiency patterns
- Git workflow and safety
- Logging guidance

**Phase 4:** Created `reference/desktop.md` (80 lines)
- Environment (Linux container + MCP)
- Tool selection table
- Session logging format (Daily Notes)
- Task delegation workflow
- Platform edge cases (web/mobile)
- MCP availability table

**Phase 5:** Updated CLAUDE.md
- Added `<reference_loading>` section at top
- Simplified `<claude_code_specific>` to point to reference
- Simplified Runtime Environments table to point to references

**Files created:**
```
.claude/reference/
  clawdbot.md  (225 lines, 5.9KB)
  code.md      (115 lines, 3.2KB)
  desktop.md   (80 lines, 2.3KB)
```

### 2026-01-29 16:05 - Skills Migration Complete

**Renamed files:**
- `code.md` → `claude-code.md`
- `desktop.md` → `claude-desktop.md`

**Migrated to claude-desktop.md (80 → 146 lines):**
- First Action: State-Tool (from session-notes)
- Interface labels for signatures (from session-notes)
- Agent work consolidation format (from session-notes)
- Daily Review Desktop-only items (from daily-review)
- Compaction journal dump (from daily-review)
- Chat data access note (from daily-review)
- Form automation guidance (from fill-in-forms)

**Migrated to claude-code.md (115 → 217 lines):**
- Session ID capture (from agent-task-workflow)
- GroupChat coordination + commands (from groupchat-coordination)
- Call For Help + double-beep (from agent-task-workflow)
- Parallel agents / subagents guidance (from parallel-agents)
- Worktree setup (from parallel-agents)
- Interface labels (from session-notes)
- Automated daily review script (from daily-review)

**Updated CLAUDE.md paths** to use new filenames.

**Final files:**
```
.claude/reference/
  clawdbot.md       (225 lines)
  claude-code.md    (217 lines)
  claude-desktop.md (146 lines)
```

### 2026-01-29 16:20 - Skills Deduplication Complete

**Shortened skills files (replaced duplicates with pointers):**

| File | Before | After |
|------|--------|-------|
| session-notes/SKILL.md | 338 | 306 |
| daily-review/SKILL.md | 105 | 93 |
| fill-in-forms/SKILL.md | 51 | 35 |
| agent-task-workflow/SKILL.md | 197 | 175 |
| groupchat-coordination.md | 63 | 21 |
| parallel-agents.md | 46 | 18 |

All now point to reference files for full details.

**Task complete.**

---

*Claude Opus 4.5 via Code — 2026-01-29 16:20*

