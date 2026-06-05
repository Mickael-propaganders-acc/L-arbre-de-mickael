---
name: new-task-triage
description: "Select what to work on next AND set up new tasks — read metrics, scan tasks, propose a ranked list, create task files, delegate. Use when: 'triage', 'what should I/we work on', 'pick tasks', 'what's high leverage', 'what's next', 'gimme something to do', 'gimme smth fun to do', 'let's knock some out', 'look at ehoy todo', 'what tasks do we have', 'is there anything due/urgent', 'do quick triage', 'what's overdue', 'create a task for', 'delegate this', 'hand this off', 'write a task file'. Also triggered by auto-mode agent-task-workflow when it needs to select the next task. For task EXECUTION after selection, hand off to agent-task-workflow."
---

# New Task Triage

Select the highest-leverage work to do right now, or create/delegate new tasks. Propose a ranked list. Minh picks (or the agent proceeds in auto mode).

Covers both task **selection** (what to work on) and task **creation** (setting up task files, writing prompts, delegation). For task **execution** after selection → `agent-task-workflow`.

---

## Context-Aware Execution

The task CSV is large (~140+ rows). **Don't load the full file into conversation context** unless doing a full triage sweep.

- **Quick triage** ("what's due today?", "gimme something to do"): Use targeted grep for status/due/category → read relevant rows → propose 3-5 options.
- **Full triage** ("triage the backlog", "what's overdue and let's clear them"): Spawn a subagent to read the full CSV and return a structured summary. See `todo-task-manager` skill for the pattern.

---

## Triage Depth: Default vs Deep

Triage has two modes. **Default runs unless a deep trigger is present.**

### Default Triage
Just list what's there. No metrics scan, no recall queries, no heavy reasoning. Fast.
- Grep tasks, show status, surface what's due/overdue
- Use when: "what's on my list?", "what do I have?", quick check-ins, showing task status

### Deep Triage (Gated)
Load metrics, query recall tools (Honcho, Exa, local search), reason about *why* things matter, predict Minh's actual priorities. This is where the enrichment pipeline runs.

**Triggers — activate deep triage when ANY of:**
- Running experiments or autonomous task loops (semi-auto/auto mode)
- Minh explicitly asks: "prioritize these", "what should I work on", "deeper dive", "reason about this"
- Reviewing the todo list with intent to decide priorities (not just listing)
- Agent self-triaging in auto mode (must justify its picks)

**The enrichment pipeline (deep triage only):**

1. **Metrics scan** — Load `metrics/` frontmatter. Identify which 1-3 metrics are relevant to the current task/experiment domain. Load those full METRIC.md files. Metrics are *inspiration and guidelines*, not rigid targets — they expand the search space of what "good" looks like and help generate non-obvious approaches.

2. **Recall — local memory first, then web** (see `architecture/memory-and-search/`):
   - **Honcho** (`memory_search` / `memory_get`): "What has Minh said about this domain? What did he try last time? What were his corrections?" This grounds reasoning in revealed preferences, not training-distribution defaults.
   - **Local files** (`grep` metrics/, tasks/, log/): "What's the current state? Any prior autoresearch results in `tasks/autoresearch-results.jsonl`?"
   - **Exa** (`web_search`): "What have practitioners tried? What's the frontier?" Use for external grounding — novel approaches, research, things Minh hasn't encountered yet.

3. **Synthesize → Goals** — Convert metrics + recall into specific goals for this task/experiment. The metrics advise and inspire; they don't prescribe. Sometimes the goal is obvious (improve load time). The enrichment pipeline adds depth when it's not — contextually informed, novel angles that a generic agent wouldn't surface.

4. **Novelty check** — Before committing to an approach, check: "Has this been tried before?" (grep `autoresearch-results.jsonl`, check Honcho for past experiments). If retreading, either have a strong reason (iterating on a promising direction) or branch to something structurally different.

**Why this pipeline exists:** Autonomous execution is easy. *Informed* autonomous execution — ideas that are Minh-specific, novel, and grounded in what's been tried — is the hard part. This prevents generic mode collapse and overfitting to obvious first answers.

---

## The Triage Process

### 1. Read Context

Before proposing tasks, understand the current state:

- **Tasks:** `grep` for overdue, due-today, and high-leverage items in `tasks/todo.csv`
- **Recent activity:** Check last 1-2 daily notes or recent Slack threads for what Minh has been focused on. Don't load full files — just enough to sense direction.
- **Time of day / energy cues:** If Minh says "braindead" or "quick wins" or it's late at night → favor easy, clearable tasks. If he's energized or it's a focused session → favor deep/strategic work.
- **(Deep triage only) Metrics + Recall:** Run the enrichment pipeline above.

### 2. Score & Rank

For each candidate task, consider these factors (roughly in order of weight, but adapt based on context):

| Factor | Weight | Signal |
|--------|--------|--------|
| **Social urgency** | High | People waiting on Minh. Names in task description. Overdue social obligations. |
| **Minh's current interest** | High | What he's been talking about in recent threads. What he just pivoted from. Novel > routine when energy is high. |
| **Quick-win clearability** | Medium-high | "Can I knock this out in 5 minutes?" High weight when energy is moderate or he asks for quick wins. |
| **Metric impact** | Medium | Does this task directly move a metric in `metrics/` toward its target? |
| **Blocks other tasks** | Medium | Completing this unblocks downstream work. Check `notes` field for "depends on #X" patterns. |
| **Due date** | Medium-low | Matters for hard deadlines (flights, events) but routinely overridden by interest and urgency. |
| **Leverage rating** | Low-medium | The `leverage` field in todo.csv. Useful tiebreaker but Minh doesn't optimize for it in practice. |

**Key insight:** Minh's *stated* priority system (leverage > urgency) diverges from his *revealed* priority system (interest > social urgency > quick wins > leverage). Score based on revealed preferences. Over time, as corrections accumulate, these weights will shift.

### 3. Propose Ranked List

Present 3-7 tasks in ranked order. For each:

```markdown
## Triage — [date]

**Reading the room:** [1-2 sentences on context — what you sense about energy/focus/constraints]

### Recommended

1. **#ID — Task title** (assigned-to, due DATE)
   Why: [1 sentence connecting to a factor above — social urgency, metric impact, quick win, etc.]

2. **#ID — Task title** (assigned-to, due DATE)
   Why: [reason]

3. **#ID — Task title** (assigned-to, due DATE)
   Why: [reason]

### Also considered
- #ID — title (why not top: [reason — blocked, low energy match, etc.])
- #ID — title (why not top: [reason])

### Flagged
- #ID — [X] days overdue, social obligation to [name] — worth clearing?
- Metric [X] has no active tasks targeting it — worth creating one?
```

**"Reading the room"** is important — it's the agent's hypothesis about Minh's current state and what kind of work fits. If wrong, the correction is high-signal.

### 4. Minh Picks (or Auto Proceeds)

- **Interactive triage (semi-auto):** Minh picks from your list. Log the delta:
  - If he picks your #1 → alignment confirmed
  - If he picks your #3 → log why #1 and #2 were wrong (ask if unclear)
  - If he creates an entirely different task → log that your list missed something important (highest-signal correction)
  - If he says "nah, let's do something else entirely" → your context read was off, log what you missed

- **Auto triage:** Agent picks #1 and proceeds to agent-task-workflow in auto mode. If the task completes and metric improves → triage was good. If Minh redirects mid-task → triage alignment failed, log correction.

### 5. Log Triage Alignment

After each triage session, append to the task file or daily progress:

```
[FEEDBACK] Triage alignment: proposed [#A, #B, #C], Minh picked #B.
Delta: #A was deprioritized because [reason if known].
Pattern: [any emerging pattern — e.g., "Minh consistently picks social obligations over infrastructure when both are overdue"]
```

Over time, these accumulate into a model of Minh's revealed prioritization function. The **Triage Alignment Score** is the primary metric for ehoy-understanding: what fraction of the time does the agent's #1 match Minh's actual pick?

---

## Mode-Specific Behavior

| Mode | Triage behavior |
|------|----------------|
| **Manual** | Minh tells you what to do. Skip triage entirely. |
| **Semi-auto** | Present ranked list. Minh picks. Log alignment. Hand off to agent-task-workflow. |
| **Auto** | Select highest-ranked task. Proceed to agent-task-workflow in auto mode. Log what you picked and why. Surface to Minh only if stuck or target met. |

---

## Relationship to Other Skills

| Skill | Relationship |
|-------|-------------|
| `agent-task-workflow` | Triage feeds INTO execution. After triage selects a task, agent-task-workflow handles pickup → execute → verify → loop. |
| `todo-task-manager` | Handles CSV operations (add, complete, archive, list). Triage reads the CSV and may add tasks via todo-task-manager. |
| `daily-review` | Daily review surfaces overdue tasks and flags. Triage uses that data to inform ranking. |

---

## Quick Reference

| Situation | Action |
|-----------|--------|
| "What should I work on?" | Full triage — read metrics + tasks + context → rank → present |
| "Gimme something quick" | Quick triage — grep for quick-win tasks → present 3 options |
| "What's overdue?" | Overdue scan — grep for past-due → sort by age → present |
| Auto mode needs next task | Read metrics → score against todo.csv → pick #1 → proceed |
| Minh picks something different | Log [FEEDBACK] with delta. This is the most valuable training signal. |
| "Create a task for this" | Create task file + add to todo.csv (see Task Creation below) |
| "Delegate this to CC/Carnie" | Create task file + write handoff prompt (see Delegation below) |

---

## Task Creation

**Always create a task file for agent work.** Benefits:
- Task-based logging (agent fills Progress section)
- Clear verification criteria
- Async handoff (agent can pick up without context)
- Audit trail for debugging

**Location:** `ehoy/tasks/task-files/{id}-{slug}.md`

**Naming:** 8-digit task ID + dash + descriptive slug (e.g., `00000125-crm-draft.md`)

### Task File Template

```markdown
# Task #00000125: CRM Draft

## Slack Thread

Thread: https://menhguin.slack.com/archives/{channel_id}/p{timestamp_no_dots}
Channel: {channel_id} | thread_ts: {timestamp}

> **Creating agent:** Fill in the channel and thread where this task was discussed or kicked off. The executing agent will read this thread at startup for context and post progress back to it. Use whatever channel/thread you're currently active in — don't hardcode #main.

## Prompt

[Desktop writes detailed spec here]

## Verification

- [ ] `python scripts/crm.py --test` passes
- [ ] New files exist in hive/ehoy/crm/

## Progress

### 2026-01-09 14:30
**Started:** Reading context files...
```

### Writing Good Prompts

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
- `hive/ehoy/README.md` — project context
```

### Writing Good Verification

**Ungameable = commands that objectively pass/fail.**

Good:
```markdown
- [ ] `Test-Path "hive/hud"` returns False
- [ ] `grep -r "## Changelog" hive/` returns empty
- [ ] `python scripts/test.py` exits 0
```

Bad:
```markdown
- [ ] Code looks clean
- [ ] Structure is correct
- [ ] Files are in the right place
```

**Cover both directions:** Old state removed AND new state exists.

---

## Delegation (Handoff to Another Agent)

After creating a task file, use this template to kick off CC/Carnie/Peter:

```
Task #{ID}: {brief title}

Read .claude/CLAUDE.md first, then invoke /agent-task-workflow.

Execute from:
ehoy/tasks/task-files/{filename}.md

[For phased tasks:]
Work through phases sequentially. Do not proceed to next phase until current phase verification passes.

[Key context or gotchas — 1-3 sentences max]

Log progress to the task file as you work. If stuck, call for help.
```

**Always provide a handoff prompt** when creating task files — even if task file is comprehensive, Minh needs copy-paste ready text for CC.

Post to the active Slack channel/thread: `Triaged #{id} → CC: {title}`

### Filter by Assigned-To

| Assigned-To | Who | Mode |
|-------------|-----|------|
| `human` | Minh | Manual — requires judgment, external interaction, or access agents don't have |
| `agent` | CC/Carnie/Peter | Auto — automatable, code-heavy, tedious-but-clear |
| `human+agent` | Both | Semi-auto — needs human judgment + agent execution |

**When in doubt:** If it requires judgment calls mid-execution, it's `human+agent`.

### Evaluate Leverage

Read the `leverage` field. Look for:
- **High:** "Unlocks...", "Foundation for...", "Blocks..." — prioritize
- **Medium:** "Would help...", "Improves..." — good filler
- **Low:** "Nice-to-have", "Eventually..." — defer unless bored

**Leverage > priority.** "High priority" without leverage rationale = probably not actually high priority.

**Minh's blocking pattern:** "if we get X right, we can machine-gun Y" — look for these multipliers.

### Check Blockers

Look for patterns in `leverage` and `notes`:
- "Depends on #X" → check if #X is done
- "Blocked by..." → skip unless blocker resolved
- "Revisit when..." → check if condition met

### Assess Parallelizability (for multi-agent)

**Safe to parallelize:**
- Different project folders
- Greenfield (new files)
- Historical files (past `log/daily/` notes)
- Read-heavy tasks

**Danger zones (don't parallelize):**
- Same CSV files (todo.csv, done/todo-done.csv)
- Same config files (CLAUDE.md, commands/)
- Same project README
- Any shared state

### CSV Operations

For adding tasks to todo.csv, updating statuses, and all CSV data operations → use `todo-task-manager` skill.
