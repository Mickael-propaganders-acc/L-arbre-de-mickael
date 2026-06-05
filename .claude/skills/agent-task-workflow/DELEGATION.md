# Task Selection & Delegation (Desktop)

*For Desktop when creating/delegating tasks. Agents executing tasks should use SKILL.md instead.*

---

*Trigger: "summon", "pick tasks", "what should I/CC work on", "delegate this", "create a task for CC", "hand this off", "what's high leverage", "identify parallel tasks", "triage the backlog"*

> **Experimental:** This workflow is new. Actively ask for feedback after presenting recommendations — Minh's priorities and time vary day-to-day.

## 1. Load Current State

```
Read:
- tasks/todo.csv — active task pool
- tasks/task_archive.csv — recent completions (for context)
- Today's Daily Note — what's already in progress
- .claude/scratchpad/tasks/ — any active task files
- Latest daily review — ehoy-data/claude/claude-code-daily-reviews/*.md (most recent)
```

**Daily review context:** CC headless runs nightly (~23:00). Check for overdue tasks, tasks due today/tomorrow, and flagged anomalies.

## 2. Filter by Category

| Category | Who | Notes |
|----------|-----|-------|
| `human` | Minh | Requires judgment, external interaction, or access CC doesn't have |
| `agent` | CC | Automatable, code-heavy, tedious-but-clear |
| `docs` | Either | Writing/editing — Desktop for drafting, CC for bulk updates |
| `infra` | CC usually | System improvements, scripts, refactoring |

**When in doubt:** If it requires judgment calls mid-execution, it's human.

## 3. Evaluate Leverage

Read the `leverage` field. Look for:
- **High:** "Unlocks...", "Foundation for...", "Blocks..." — prioritize
- **Medium:** "Would help...", "Improves..." — good filler
- **Low:** "Nice-to-have", "Eventually..." — defer unless bored

**Leverage > priority.** "High priority" without leverage rationale = probably not actually high priority.

**Minh's blocking pattern:** "if we get X right, we can machine-gun Y" — look for these multipliers.

## 4. Check Blockers

Look for patterns in `leverage` and `notes`:
- "Depends on #X" → check if #X is done
- "Blocked by..." → skip unless blocker resolved
- "Revisit when..." → check if condition met

## 5. Assess Parallelizability (for multi-agent)

**Safe to parallelize:**
- Different project folders
- Greenfield (new files)
- Historical files (past Daily Notes)
- Read-heavy tasks

**Danger zones (don't parallelize):**
- Same CSV files (todo.csv, task_archive.csv)
- Same config files (CLAUDE.md, commands/)
- Same project README
- Any shared state

## 6. Present Options

Format:
```markdown
## Recommended Tasks

### For CC (parallel-safe):
| # | Task | Leverage | Touches |
|---|------|----------|---------|
| 126 | Back-archive done tasks | System hygiene | CSV files |
| 118 | Citation backfill | Historical docs | Old Daily Notes |

### For Minh:
| # | Task | Leverage | Why human |
|---|------|----------|-----------|
| 127 | Feb travel plans | Personal decision | Requires judgment |

### Blocked (skip for now):
| # | Task | Blocked by |
|---|------|------------|
| 73 | Bio flywheel | #39 (about-me bio) |
```

## 7. Create Task Files

**Always create a task file for agent work.** Benefits:
- Task-based logging (agent fills Progress section)
- Clear verification criteria
- Async handoff (agent can pick up without context)
- Audit trail for debugging

**Location:** `.claude/scratchpad/tasks/{id}_{slug}.md`

**Naming:** 8-digit task ID + descriptive slug (e.g., `00000125_crm-draft.md`)

**Template:**
```markdown
# Task #00000125: CRM Draft

## Prompt

[Desktop writes detailed spec here]

## Verification

- [ ] `python toolkit/crm.py --test` passes
- [ ] New files exist in Projects/ehoy/crm/

## Progress

### 2026-01-09 14:30
**Started:** Reading context files...
```

## 8. Writing Good Prompts

**More detail = better.** Agents can't read your mind. Include:
- Explicit file paths
- Expected input/output formats
- Edge cases to handle
- What NOT to touch

**Tables for mappings:**
```markdown
| From | To |
|------|-----|
| `old/path` | `new/path` |
```

**Phases for sequential work:**
```markdown
### Phase 1: {Name}
{spec}

**Do not proceed to Phase 2 until Phase 1 verification passes.**

### Phase 2: {Name}
{spec}
```

**Context pointers:**
```markdown
**Read first:**
- `.claude/CLAUDE.md` — general principles
- `Projects/ehoy/README.md` — project context
```

## 9. Writing Good Verification

**Ungameable = commands that objectively pass/fail.**

Good:
```markdown
- [ ] `Test-Path "Obsidian Vault/Projects/hud"` returns False
- [ ] `grep -r "## Changelog" Projects/` returns empty
- [ ] `python toolkit/test.py` exits 0
```

Bad:
```markdown
- [ ] Code looks clean
- [ ] Structure is correct
- [ ] Files are in the right place
```

**Cover both directions:** Old state removed AND new state exists.

## 10. Handoff

After creating task file, use this template to kick off CC:

```
Task #{ID}: {brief title}

Read .claude/CLAUDE.md first, then invoke /agent-task-workflow.

Execute from:
.claude/scratchpad/tasks/{filename}.md

[For phased tasks:]
Work through phases sequentially. Do not proceed to next phase until current phase verification passes.

[Key context or gotchas — 1-3 sentences max]

Log progress to the task file as you work. If stuck, call for help.
```

**Always provide a handoff prompt** when creating task files — even if task file is comprehensive, Minh needs copy-paste ready text for CC.

## 11. Post to Slack

After creating task files and handing off, post to Slack `#main` (C08HLS8N831):
```
Summoned CC for #{id}: {title}
```

**Note:** Human orchestrates which agent runs. Agents read shared state (Slack thread + task files) and post progress back to the thread.

## todo.csv Coordination

**Fields:** `id,title,status,category,project,created,due,leverage,notes,external_source,agent_id`

1. **Task already exists** → Update status to `active`, add task file path to notes
2. **New task** → Add to todo.csv with `category: agent`, then create task file
3. **On completion** → Mark status as `done`, then run `python toolkit/task_manager.py --archive`

---

## Quick Reference

| Step | Action |
|------|--------|
| 1 | Load state (todo.csv, DN, scratchpad, daily review) |
| 2 | Filter by category (human/agent) |
| 3 | Evaluate leverage |
| 4 | Check blockers |
| 5 | Assess parallelizability |
| 6 | Present options to Minh |
| 7 | Create task files |
| 8 | Write handoff prompts |
| 9 | Post to Slack `#main` |
