# Task #522: Leverage/Done-When/Notes Format Standardization + Backfill

## Slack Thread

Thread: https://menhguin.slack.com/archives/C08HLS8N831/p1774386674614139
Channel: C08HLS8N831 | thread_ts: 1774386674.614139

## Context

Decided in #main thread 2026-03-24 during autoresearch pipeline design session. The leverage and notes fields in todo.csv are the primary context that the deep triage enrichment pipeline reads when reasoning about task priority. Dense, well-written leverage fields → better autonomous triage → less human steering needed.

## Format Spec

Full format reference: `.claude/skills/todo-task-manager/SKILL.md` (sections: Writing `leverage`, Writing `done-when`, Writing `notes`).

### `leverage` field — "Why does this matter?"

Dense prose. The sequence of events + why it matters. Include quotes from Minh where possible. It should be clear just from the text alone why Minh is doing something.

The name "leverage" is deliberate — it connotes "why this leads to other things," not just importance. Every task exists for a reason; leverage captures that reasoning chain.

**What good leverage looks like:**
- Explains the mechanism: how does completing this task change things?
- Captures the chain: what does it unlock, what's the cost of not doing it?
- Includes Minh's actual reasoning when available (quotes from Slack threads, conversations)
- Dense enough that a triage agent can reason about which metrics this touches WITHOUT hardcoded metric tags
- Not just "high" or "medium" — the reasoning itself implies priority

**Examples:**

Good: `Nancy asked for help on ZeroDayBench 2 weeks ago and we haven't delivered. Social debt compounds — she's one of the few research collaborators who actively engages. Also a forcing function to stay current on the benchmark landscape.`

Good: `Agents default to generic outputs in autonomous mode. The enrichment pipeline (metrics + recall) before execution is the fix — daily-review took 15 iterations to become useful, same pattern applies here. Without it the whole autoresearch thesis stalls.`

Bad: `high — important task`
Bad: `medium`
Bad: `Improves the system`

### `notes` field — "What you need to pick this up"

Operational context for the agent that executes this task:

- **State**: what's been tried, current status ("attempted Mar 15, hit CORS issue", "not started", "waiting on reply from X since Feb 17")
- **Dependencies**: what blocks/is blocked by ("blocked on #401", "unblocks #544 and #552")
- **Origin**: Slack thread ref or conversation that spawned this task, who brought it up
- **Key decisions**: approach decisions already made ("Minh wants osquery not agent-based", "use Playwright not Puppeteer")
- **People**: if someone is waiting or involved ("Nancy asked", "River mentioned in DM")

Not all fields needed for every task — just whatever's relevant. Dense prose, not structured tags.

### `done-when` field — "When am I done?"

New column added 2026-03-24. Two parts: end goal + next milestone (for ongoing tasks).
- One-shot tasks: just the end goal ("Nancy has the edited draft and confirms it's good")
- Ongoing tasks: "End goal: [ultimate success]. Next: [next meaningful checkpoint]."
- If unclear: leave empty and flag for scoping

See todo-task-manager SKILL.md for full format spec and examples.

## Backfill Plan

### Phase 1: Identify gaps
- Scan all tasks in todo.csv (active statuses: todo, in-progress, blocked, waiting)
- Flag tasks where leverage is empty, terse (≤2 words), or just a priority level without reasoning
- Flag tasks where done-when is empty (NEW — all tasks need this)
- Flag tasks where notes are empty and should have context

### Phase 2: Backfill from Slack logs
For each task needing leverage/notes:
1. Search Slack for the task ID (#NNN) or title keywords
2. Find the originating thread/conversation
3. Extract Minh's reasoning — especially his longer messages where he explains WHY
4. Write dense leverage prose that captures the reasoning chain
5. Fill notes with operational state (dependencies, decisions, blockers)

### Phase 3: Backfill from task files + daily notes
For tasks with existing task files in `tasks/task-files/`:
- Extract context from the Prompt and Progress sections
- For tasks discussed in `log/daily/` entries, pull the Problem/Solution/Rationale

### Verification

- [ ] Zero tasks with empty leverage (active statuses only — skip backlog/done if no context available)
- [ ] Zero tasks with ≤2 word leverage (active statuses only)
- [ ] Spot-check: read 10 random leverage fields and verify each one answers "why is Minh doing this?" clearly
- [ ] Notes field populated for any task that has dependencies, people involved, or prior attempts

## Parallelization

This is embarrassingly parallel — each task's backfill is independent. Subagents can each take a batch (e.g., 20 tasks) and work simultaneously. Only constraint: coordinate CSV writes (one agent writes at a time, or merge at the end).

## Progress

*(Agent fills this in during execution)*
