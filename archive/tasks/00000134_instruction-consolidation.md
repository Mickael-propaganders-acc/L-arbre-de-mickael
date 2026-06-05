# Task #00000134: Instruction Doc Consolidation

## Prompt

Consolidate and restructure ehoy instruction documentation. Goals:
1. Reduce overlap between files
2. Improve modularity (changes to one process shouldn't require 4-file edits)
3. Better instruction-following (fix ambiguities, contradictions)
4. Clarify human vs agent readability
5. Propose structural changes if needed

Files to restructure:
- `.claude/CLAUDE.md`
- `.claude/commands/session-notes.md`
- `.claude/commands/agent-tasks-sop.md`
- `.claude/commands/daily-signoff.md`
- `.claude/commands/desktop-task-delegation.md`
- `.claude/commands/desktop-task-selection.md`
- `.claude/diary/README.md`
- `.claude/scratchpad/README.md`

Reference:
- CPP (Claude Personal Preferences) in system prompt
- `tasks/todo.csv` structure
- `Obsidian Vault/Daily Notes/2026-01-09.md` gold standard

Process: Audit first → Propose → Discuss → Implement (targeted edits)

## Verification

- [ ] No guidance duplicated across >1 file (source of truth principle)
- [ ] Each file has explicit audience marker (human/agent/both)
- [ ] All cross-references accurate (no stale `agent-sop.md` refs)
- [ ] CPP principles not duplicated into ehoy-specific files
- [ ] "When does X warrant a task ID" explicitly addressed

## Progress

### 2026-01-10 — Audit Complete

**Read all 8 files + CPP + supporting context.**

---

## AUDIT RESULTS

### File Scopes (Current)

| File | Current Scope | Audience | Issues |
|------|--------------|----------|--------|
| CLAUDE.md | Navigation, principles, escalation, CC-specific | Both | Duplicates CPP; has logging guidance that belongs in session-notes |
| session-notes.md | Logging protocol, task mgmt, formats | Desktop (mostly) | 290 lines; State-Tool + templates + task CSV + agent logging all here |
| agent-tasks-sop.md | Agent workflow, task files, verification | Agents | Clean but overlaps with delegation.md on task file format |
| daily-signoff.md | EOD checklist | Desktop | Short, focused, good |
| desktop-task-delegation.md | Creating tasks for agents | Desktop | Overlaps agent-sop on task format |
| desktop-task-selection.md | Picking tasks | Desktop | Clean, experimental label good |
| diary/README.md | Diary purpose | Claude | Very short, focused |
| scratchpad/README.md | Scratchpad purpose | Agents | Duplicates task file format from agent-sop |

---

### Overlap Analysis

#### 1. CLAUDE.md ↔ CPP (Most Significant)

**Duplicated content:**
- "Clarify before executing" / escalation rules → CPP has "ask liberally", "discretion framework"
- "Continuous improvement" → CPP's Mutual Adaptation section
- "External tools (MCPs)" → CPP's "Agent tooling evolves fast"
- "File editing approach" → generic guidance also in CPP
- Process design (layered progression) → CPP's tactical autonomy

**Proposed fix:** CLAUDE.md should be **ehoy-specific operational reference** (navigation, tools, commands), not principles. Principles live in CPP. Add one line: "For core philosophy → see CPP in system prompt."

#### 2. session-notes.md ↔ CLAUDE.md

**Duplicated:**
- "Run State-Tool first" mentioned in both
- "Log as you work" mentioned in both
- Logging philosophy repeated

**Proposed fix:** CLAUDE.md's "Session Logging" section should just link to session-notes.md, not duplicate content.

#### 3. session-notes.md ↔ CPP

**Duplicated:**
- "Context windows are limited; externalize aggressively" 
- "Direct quotes" guidance
- "mildly annoying > lost context"

**Proposed fix:** session-notes.md is operational. Remove philosophical justification (it's in CPP). Keep: formats, triggers, templates.

#### 4. Task File Format (3-way duplication)

Appears in:
- agent-tasks-sop.md (primary)
- desktop-task-delegation.md (template for creating)
- scratchpad/README.md (brief version)

**Proposed fix:** 
- agent-tasks-sop.md = canonical format definition
- desktop-task-delegation.md = link to agent-sop, add only "how to write good prompts/verification"
- scratchpad/README.md = remove format, just "see agent-tasks-sop.md for task file details"

#### 5. Agent Logging Location

- session-notes.md says "Agents: See agent-tasks-sop.md"
- agent-tasks-sop.md says "Log to scratchpad, not Daily Notes"
- Daily signoff says "Check scratchpad/tasks for today's progress"

**Status:** This is actually correct — just redundant. Could be cleaner.

---

### Ambiguity / Clarity Issues

1. **"When does something warrant a task ID?"**
   - session-notes.md says: "Would this show up in a project changelog?"
   - But this is still judgment-call territory
   - **Proposed:** Add explicit examples (spontaneous 30min fix = yes if substantial; quick question = no)

2. **Human vs Agent readability**
   - No files have explicit audience markers
   - **Proposed:** Add `*Audience: [Desktop/Agents/Both]*` to file headers

3. **Agent logging consolidation timing**
   - daily-signoff.md says "at signoff"
   - But when exactly? First entry in new note? End of day?
   - **Proposed:** Keep "first entry in new note triggers check" — it's pragmatic

4. **Stale references**
   - `agent-sop.md` was renamed to `agent-tasks-sop.md`
   - Need to verify all refs are updated (spot checked: looks OK)

5. **CPP has ehoy paths baked in**
   - `.claude/diary/`, `.claude/commands/session-notes.md` etc.
   - **Verdict:** Acceptable. CPP is specific to Minh anyway. Just note "paths assume ehoy root" (which it does).

---

### Structural Proposal

#### Option A: Consolidate by Actor (Recommended)

```
.claude/
├── CLAUDE.md              # Navigation hub only (tables, commands, external data)
├── DESKTOP.md             # NEW: All Desktop-specific (logging, signoff, delegation, selection)
├── AGENTS.md              # Merged: agent-tasks-sop + agent-specific from session-notes
├── commands/
│   └── [specialty commands only: claudesday, project-history, fill-in-forms]
├── diary/                 # Keep as-is
└── scratchpad/            # Keep as-is, remove format duplication
```

**Benefits:**
- Clear audience per file
- Reduces "which file do I check?" confusion
- Commands folder for specialty workflows only

**Tradeoffs:**
- DESKTOP.md would be long (~400 lines)
- Breaks existing command references

#### Option B: Keep Structure, Fix Content (Conservative)

Keep current file organization, but:
1. Strip principles from CLAUDE.md (link to CPP)
2. Strip philosophy from session-notes.md (keep operational)
3. Canonicalize task file format in agent-tasks-sop.md only
4. Add audience markers to all files
5. Add "when to create task ID" examples

**Benefits:**
- Less disruption
- Existing command references work
- Faster to implement

**Tradeoffs:**
- Still 8 files to check
- Slightly more cross-linking

---

### My Recommendation

**Option B (Conservative) for now.** Rationale:
- You just got this working yesterday (first successful CC task #83)
- System isn't broken, just redundant
- Radical restructure risks breaking refs mid-flow
- Can do Option A later if modularity issues persist

**Implementation order:**
1. CLAUDE.md: Strip duplicated principles, add CPP link
2. session-notes.md: Remove philosophy, keep formats
3. agent-tasks-sop.md: No changes (already canonical)
4. desktop-task-delegation.md: Remove task file format, link to agent-sop
5. scratchpad/README.md: Remove format, link to agent-sop
6. All files: Add audience markers
7. session-notes.md: Add "when to create task ID" examples

---

## Implementation Plan (Option A, Incremental)

Ordered from least to most disruptive. Each step is reviewable/rollbackable.

| Step | Change | Risk | Files Touched |
|------|--------|------|---------------|
| 1 | Add audience markers to all 8 files | None | All 8 |
| 2 | Strip philosophy from session-notes.md | Low | 1 |
| 3 | Strip duplicated principles from CLAUDE.md | Low | 1 |
| 4 | Canonicalize task file format (remove dupes) | Low | 2 |
| 5 | Add "when to create task ID" examples | None | 1 |
| 6 | Create DESKTOP.md (merge 4 Desktop files) | Medium | 5 |
| 7 | Create AGENTS.md (merge agent sources) | Medium | 3 |
| 8 | Slim CLAUDE.md to nav hub + delete old files + update refs | High | Many |

**Checkpoint after each step.** If something breaks, we know exactly what caused it.

---

## Step 1: Audience Markers

**Status:** ✅ DONE

Added `*Audience: X*` line after H1 header in all 8 files:
- CLAUDE.md → Both (Desktop + Code agents)
- session-notes.md → Desktop (primarily)
- agent-tasks-sop.md → Agents
- daily-signoff.md → Desktop
- desktop-task-delegation.md → Desktop
- desktop-task-selection.md → Desktop
- diary/README.md → Claude (personal observations)
- scratchpad/README.md → Agents

---

## Step 2: Strip Philosophy from session-notes.md

**Status:** SKIPPED (only 2 lines, not worth it)

---

## Step 3: Strip Duplicated Principles from CLAUDE.md

**Status:** ✅ DONE

Rewrote General Principles section:
- Made CPP link prominent (blockquote at top)
- Kept: Core workflow, File editing, Tool split (operational)
- Cut: "Minh's explicit requests first", "Continuous improvement", "Clarify before executing", "Navigation errors" (duplicate of above section), "External tools MCPs" — all in CPP

Net: -14 lines, cleaner separation between principles (CPP) and operations (CLAUDE.md)

---

## Step 4: Canonicalize Task File Format

**Status:** ✅ DONE

Changes:
- desktop-task-delegation.md: Removed 32-line Template section, added link to agent-tasks-sop.md
- scratchpad/README.md: Removed 21-line Format section, fixed stale ref (`agent-sop.md` → `agent-tasks-sop.md`)

Canonical format now lives only in agent-tasks-sop.md.

---

## Step 5: Add "When to Create Task ID" Examples

**Status:** ✅ DONE

Added examples table to session-notes.md under "The distinction" paragraph:
- 30-min bugfix → Yes
- Quick question → No
- New script → Yes
- Research session → No
- Refactored files → Yes
- Decided NOT to do something → Maybe (log rationale if significant)

---

## Steps 6-8: Cancelled

**Reason:** After discussion, realized the DESKTOP.md / AGENTS.md mega-merge was solving a problem that doesn't exist. File count isn't the issue — overlap was. Steps 1-5 addressed the actual problems.

---

## Future Reference: Subagents for Automation

Discovered Claude Code subagents during review. Key insight: **daily-signoff is a perfect subagent candidate**.

Subagents:
- Run in isolated context window (don't pollute main conversation)
- Can be tool-restricted (read-only for safety)
- Can use cheaper models (Haiku for structured summarization)
- Defined as markdown in `.claude/agents/`

**Created task #135** for daily-signoff subagent implementation.

Other ehoy processes that could become subagents:
- Task selection (read todo.csv, analyze leverage, recommend)
- Project history lookup (filter archive by project)
- Claudesday prep (aggregate week's notes, surface patterns)

---

## Task Complete

**Summary of changes:**
1. ✅ Audience markers added to all 8 files
2. ⏭️ Skipped (philosophy section too small)
3. ✅ CLAUDE.md principles stripped, CPP link made prominent (-14 lines)
4. ✅ Task file format canonicalized in agent-tasks-sop.md only (-53 lines total)
5. ✅ Task ID examples added to session-notes.md

**Net result:** Cleaner separation between principles (CPP), navigation (CLAUDE.md), and operations (command files). Single source of truth for task file format. Explicit audience markers throughout.
