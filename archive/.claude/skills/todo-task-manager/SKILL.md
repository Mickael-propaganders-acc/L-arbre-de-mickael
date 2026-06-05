---
name: todo-task-manager
description: "Manage tasks in ehoy/tasks/todo.csv — add, complete, list, postpone, archive. Use when: adding tasks, completing tasks, listing todos, archiving done tasks, checking overdue items, changing due dates, or any action involving the task list. Common phrasings: 'what tasks do we have due today/tmr/saturday?', 'is there anything due urgent today', 'what's overdue', 'let's see what we have overdue and knock it out', 'look at ehoy todo and tell me what I need to get done', 'gimme smth fun to do', 'add new task to ehoy todo', 'add to todo', 'create new task due thursday', 'push every task this weekend out a day', 'do quick triage'. Operates on ehoy/tasks/todo.csv (never workspace/tasks/)."
---

# Todo Task Manager

## Files

```
ehoy/tasks/todo.csv                ← active tasks
ehoy/tasks/done/todo-done.csv      ← completed/cancelled tasks
ehoy/tasks/task-files/              ← scratchpad for active task files
ehoy/tasks/done/task-files-done/    ← task files for completed tasks
```

Always use `ehoy/` relative paths. Never absolute paths, never `workspace/tasks/`.

---

## CSV Schema

### todo.csv

```csv
id,created,due,status,assigned-to,agent-id,category,title,leverage,done-when,notes
```

### todo-done.csv (archive)

Same as todo.csv, plus `done-session` and `done-notes`:

```csv
id,created,due,status,assigned-to,agent-id,category,title,leverage,done-when,notes,done-session,done-notes
```

### Fields

| Field | Format | Required | Description |
|-------|--------|----------|-------------|
| `id` | 8-digit zero-padded (e.g. `00000431`) | Yes | Sequential across both files |
| `title` | Free text | Yes | Brief task title |
| `status` | See status table below | Yes | Current state |
| `assigned-to` | `human`, `agent`, `human+agent` | Yes | Who does this |
| `category` | `ehoy`, `work/hud`, `hive/finance`, etc. | Yes | Which category |
| `created` | `YYYY-MM-DD` | Yes | Creation date |
| `due` | `YYYY-MM-DD` | No | Deadline |
| `leverage` | Dense prose | Yes | Why this matters — reasoning chain (see below) |
| `done-when` | Dense prose | Yes | Exit condition + end goal (see below) |
| `notes` | Dense prose | No | Operational context for execution (see below) |
| `agent-id` | `carnie`, `peter`, etc. | No | Owning agent |
| `done-session` | `YYYY-MM-DD` | Archive only | When completed |
| `done-notes` | Free text | Archive only | Completion context (also used for cancellation reasons) |

---

## Writing the Three Prose Fields

### `leverage` — "Why is Minh doing this?"

The reasoning chain for why this task exists and matters. An autonomous agent reading only this field should understand why Minh cares and what completing it unlocks.

**When creating a task, write leverage by:**
1. Scan `metrics/` frontmatter — which goals/values does this touch?
2. Check `USER.md` / `SOUL.md` for relevant terminal goals or patterns
3. Query Honcho for past decisions/context in this domain if available
4. Write the reasoning chain connecting this task to Minh's goals

**Style: trigger → why Minh cares → what it unlocks.** Active voice throughout. Name cause-and-effect chains. Connect to values/metrics without hardcoded tags — the reasoning itself implies which metrics matter. Write it like explaining to a smart friend why Minh is spending time on this.

Good:
```
Nancy asked for ZeroDayBench editing help two weeks ago and we haven't
delivered. She's one of the few active research collaborators — proactive
relational investment (not just obligation clearance) is a tracked metric
and a terminal goal. Delivering also forces a benchmark landscape review,
feeding the interpretability pipeline. Letting this sit compounds social
debt and risks the withdrawal pattern.
```

Good:
```
Agents produce generic outputs in autonomous mode because they lack
grounding in past decisions and external research. The enrichment pipeline
(metrics scan + Honcho recall + Exa search) before execution fixes this —
same pattern as daily-review, which took 15 iterations to become useful.
This directly targets agent autonomy and is prerequisite for the
autoresearch thesis: agents that generate novel, Minh-specific ideas
without constant steering.
```

Bad: `high — important task` / `medium` / `Improves the system`

If the "why" isn't obvious from context, **ask Minh directly** (see release valve below).

### `done-when` — "When am I done?"

Two parts: the **end goal** (what ultimate success looks like) and, for longer tasks, the **next milestone** (what the next meaningful checkpoint is).

**One-shot tasks** — just the end goal:
```
Nancy has the edited ZeroDayBench draft on Overleaf and confirms it's good.
```
```
3 supplement options with evidence links + dosing + interaction checks, reviewed by Minh.
```

**Ongoing/continuous tasks** (status: `ongoing`) — end goal + next milestone:
```
End goal: AI referral traffic consistently >15% of organic search.
Next: implement schema markup on 3 key pages, measure AI referral traffic after 2 weeks.
```
```
End goal: agents self-triage and execute without human steering on routine tasks.
Next: first semi-auto triage run completes without manual intervention on approach selection.
```

When a milestone is hit, update `done-when` with the next milestone (keep the end goal). When the end goal is met, complete the task.

**For tasks where done-when is unclear:** Leave empty and flag — this signals the task needs scoping before autonomous work.

### `notes` — "What you need to pick this up"

Operational context for the executing agent:

- **State**: what's been tried, current status ("attempted Mar 15, hit CORS issue", "waiting on reply from X since Feb 17")
- **Dependencies**: what blocks/is blocked by ("blocked on #401", "unblocks #544 and #552")
- **Origin**: Slack thread ref or conversation that spawned this, who brought it up
- **Key decisions**: approach decisions already made ("Minh wants osquery not agent-based")
- **People**: if someone is waiting or involved ("Nancy asked", "River mentioned in DM")

Not all needed for every task — just whatever's relevant. Dense prose, not structured tags.

---

## Creating Tasks

**If asked to create an accompanying task file** (the `.md` in `tasks/task-files/`), use the task file template and format from the **new-task-triage** skill. That skill owns the task file structure, prompt format, verification criteria, and delegation handoff templates.

### Process

1. Get next ID (see ID lookup below)
2. **Write leverage using the enrichment process** — scan metrics/, check values, write the reasoning chain
3. Write done-when with end goal (+ next milestone if ongoing)
4. Append row to `ehoy/tasks/todo.csv`
5. **Paste the full entry in chat** for Minh to review and correct (edit and push first, then show — don't block on approval, but always surface it)
6. If it has a due date → set a reminder via **remindme-custom** skill
7. **Run dedup check** (see below)

### Release valve — ask when context is missing

When creating a task, if `leverage` or `done-when` are missing critical context, **ask Minh directly** rather than creating a sparse task that can't be acted on autonomously.

Questions to ask:
- "Why does this matter to you?" (missing leverage — need the reasoning chain)
- "What does done look like?" (missing done-when — need exit condition)
- "Has anything been tried already?" (missing notes/state)

Use judgment — quick wins and obvious tasks don't need interrogation. But if a task spans a complex domain (health, investments, relationships) and the "why" or exit condition isn't clear, frontload the questions.

### Get Next ID

Always check both files — the highest ID might be in the archive.

```bash
todo_max=$(grep -oE '^[0-9]{8}' ehoy/tasks/todo.csv 2>/dev/null | sort -n | tail -1)
arch_max=$(grep -oE '^[0-9]{8}' ehoy/tasks/done/todo-done.csv 2>/dev/null | sort -n | tail -1)
next=$(printf '%08d' $(( $(echo -e "${todo_max:-0}\n${arch_max:-0}" | sort -n | tail -1) + 1 )))
echo "Next ID: $next"
```

### Dedup Check (required on every new task)

After adding, **always** spawn a subagent to check for duplicates/overlaps:

1. Load full `todo.csv` + `tasks/done/todo-done.csv` and scan for similar titles, overlapping scope, or closely related goals
2. Report:
   - **Identical match** — same intent and scope. Search Slack for context around the original. Auto-merge (keep the one with more context, archive the other).
   - **Closely related** — flag to Minh with both task IDs, titles, and one-line explanation. Let him decide.
   - **No duplicates** — proceed silently.

Skip dedup if the task was just split from or merged with another (relationship already documented).

---

## Context-Aware Execution

The task files are large (~130KB combined, 400+ rows). **Don't load the full CSV into main conversation context.**

### Targeted operations → inline (no subagent)

When you can identify specific task(s) without reading the whole file:
1. `grep` for keywords, task IDs, or statuses
2. `read` with `offset` + `limit` for just those lines
3. `edit` for surgical changes

Covers most single-task lookups, status updates, deadline changes, and quick edits.

### Heavy operations → spawn subagent

- Listing/triage (showing all tasks, filtering by multiple criteria, overdue scans)
- Bulk edits (updating many tasks at once)
- Archiving (moving done tasks to archive)
- Adding tasks (needs next-ID lookup across both files)
- Full reads (50+ lines into context)

Exception: if already inside a subagent, just do the work directly.

---

## Statuses

| Status | Meaning | Counts as overdue? |
|--------|---------|-------------------|
| `todo` | Ready to work on (default for new tasks) | Yes |
| `in-progress` | Actively being worked on | Yes |
| `blocked` | Blocked by a specific task or technical issue | Yes |
| `waiting` | On hold for external response (people, events, timelines) | No |
| `ongoing` | Long-running, no hard deadline (research, recurring work) | No |
| `idea` | Future possibility — promote to `todo` when ready | No |
| `backlog` | Optional / for reference — not important, kept for context | No |
| `done` | Completed or cancelled — move to archive | No |

**`waiting` vs `blocked`:** `waiting` = nothing to do until someone/something external responds. `blocked` = a specific task or technical issue needs resolution first.

**Cancellations:** Don't invent a `cancelled` status. Mark as `done` and explain in `done-notes` (e.g. "Cancelled: Obsolete — migrated to Mac").

**Deprecated statuses (do not use):** `ready` (replaced by `todo`), `active` (replaced by `in-progress`).

### Agent Defaults

When creating tasks related to HUD / work:
- `category` = `work/hud`
- `agent-id` = `peter` (or whichever agent is creating it)

---

## Managing Tasks

### Postpone

1. Update the `due` field to the new date
2. Append `Postponed from YYYY-MM-DD.` to the `notes` field

### List / Query

```bash
# All active (non-done)
head -1 ehoy/tasks/todo.csv && grep -v "^id," ehoy/tasks/todo.csv | column -t -s,

# Overdue
python3 -c "
import csv; from datetime import date
with open('ehoy/tasks/todo.csv') as f:
    for r in csv.DictReader(f):
        if r['due'] and r['status'] in ('todo','in-progress','blocked'):
            try:
                if date.fromisoformat(r['due']) < date.today():
                    print(f'  #{r[\"id\"]}: {r[\"title\"]} (due: {r[\"due\"]}, assigned: {r[\"assigned-to\"]})')
            except: pass
"

# Filter by agent / status
grep ",peter$" ehoy/tasks/todo.csv
grep ",carnie$" ehoy/tasks/todo.csv
grep ",waiting," ehoy/tasks/todo.csv
```

### Daily Review Checklist

- List overdue tasks (statuses that count: `todo`, `in-progress`, `blocked`)
- List `waiting` tasks separately — flag stale ones for follow-up
- Note progress on `ongoing` tasks
- Archive any `done` tasks still in todo.csv

---

## Completing Tasks

1. Set status to `done` in todo.csv
2. Move row to `tasks/done/todo-done.csv` with `done-session` (today's date) and `done-notes`
3. Remove from todo.csv
4. If a task file exists in `tasks/task-files/`, move to `tasks/done/task-files-done/`

### Bulk Archive

```bash
grep ",done," ehoy/tasks/todo.csv   # find them
# For each: append to todo-done.csv with done_session + done_notes, then remove from todo.csv
# Also move matching task files: tasks/task-files/ → tasks/done/task-files-done/
```

⚠️ Never rewrite full CSV in a script that might error — write to temp file first, then `mv` (atomic write).

---

## Common Mistakes

- ❌ Writing to `workspace/tasks/` instead of `ehoy/tasks/`
- ❌ Using low IDs without checking max across both files
- ❌ Using `cancelled` as a status (use `done` + explain in `done-notes`)
- ❌ Rewriting full CSV without atomic write (temp file → mv)
- ❌ Loading entire CSV into main conversation context (use subagents)
- ❌ Creating tasks without showing the entry in chat for review
- ❌ Sparse leverage ("medium", "high — important") — write the reasoning chain
- ❌ Missing done-when on tasks that need autonomous execution
