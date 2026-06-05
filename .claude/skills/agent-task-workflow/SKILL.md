---
name: agent-task-workflow
description: "Full agent task loop — triage, create, execute, verify, complete. Operates on ehoy/tasks/todo.csv — ALWAYS load this skill before modifying todo.csv. Use when: adding tasks ('add new task', 'add this to ideas', 'add to todo', 'add this to [id]', 'new task idea', 'create a task for', 'delegate this', 'hand this off'), listing/triaging ('what tasks do we have due today/tmr/saturday', 'what's overdue', 'anything overdue from past week', 'what should I work on', 'triage', 'what's next', 'gimme something to do', 'gimme smth fun to do', 'let's knock some out', 'look at ehoy todo', 'is there anything due/urgent'), executing ('let's do task [number]', 'branching off to do task [X]', 'we will be doing tasks [X]'), managing ('push every task out a day', 'change due date', 'mark done', 'complete task'), or running autonomously in auto mode."
---

# Agent Task Workflow

Full operating loop: orient → scan → pick → create → execute → verify → complete → loop.

---

## Entry Points

Not every task needs the full loop. Pick your entry point:

| Situation | Start at |
|-----------|----------|
| Minh tells you to do something specific | **Step 4 (Execute)** — manual mode, skip triage |
| "What should I work on?" / triage / auto mode | **Step 1 (Orient)** — full loop |
| A todo.csv item has a task file ready | **Step 4 (Execute)** — read the task file |
| "Create a task for this" / "delegate this" | **Step 3 (Create)** |
| Just finished a task | Ask Minh if he wants to pick the next one, or auto-proceed to **Step 1** |
| Autoresearch / autonomous iteration | **Autoresearch section** below — auto mode + deep enrichment + hypothesis loop |

---

## Mode Selection

Determine mode before starting. It governs which steps you run and how much autonomy you take.

| Mode | Default for | Behavior |
|------|-------------|----------|
| **Manual** | `human` tasks, direct instructions ("just do X") | Execute exactly as specified. No hypothesis generation, no metric checking, no looping. |
| **Semi-auto** | `human+agent` tasks | Agent makes decisions, executes, verifies, iterates. Ask intermediately — corrections are training signal. Load metrics. Log [HYPOTHESIS] and [FEEDBACK]. |
| **Auto** | `agent` tasks | Full end-to-end. Same as semi-auto but agent-initiated, only surface when stuck or target met. |

**Overrides:** "Just do X" = manual regardless of `assigned-to`. "Figure this out" / "see what works" = semi-auto/auto regardless.

**Manual mode:** Skip all `(semi-auto/auto)` annotations below.

---

# The Loop

## Step 1: Orient

Read context to understand the current state before proposing tasks.

- **Tasks:** `grep` for overdue, due-today, and high-leverage items in `tasks/todo.csv`
- **Recent activity:** Check last 1-2 daily notes or recent Slack threads for what Minh has been focused on. Don't load full files — just enough to sense direction.
- **Time of day / energy cues:** If Minh says "braindead" or "quick wins" or it's late at night → favor easy, clearable tasks. If he's energized or it's a focused session → favor deep/strategic work.

### Deep Enrichment (semi-auto/auto only)

Default triage is fast — just list what's there. Activate deep enrichment when:
- Running experiments or autonomous task loops
- Minh explicitly asks: "prioritize these", "what should I work on", "deeper dive"
- Agent self-triaging in auto mode (must justify its picks)

**The enrichment pipeline:**

1. **Metrics scan** — Load `goals/` frontmatter. Identify which 1-3 metrics are relevant. Load those full METRIC.md files. Metrics are *inspiration and guidelines*, not rigid targets — they expand the search space of what "good" looks like.

2. **Recall — local memory first, then web** (see Data & Retrieval in `claude.md`):
   - **Honcho** (`memory_search` / `memory_get`): "What has Minh said about this domain? What did he try last time? What were his corrections?"
   - **Local files** (`grep` goals/, tasks/, log/): "What's the current state? Any prior autoresearch results in `tasks/autoresearch-results.jsonl`?"
   - **Exa** (`web_search`): "What have practitioners tried? What's the frontier?"

3. **Synthesize → Goals** — Convert metrics + recall into specific goals. The metrics advise and inspire; they don't prescribe.

4. **Novelty check** — "Has this been tried before?" (grep `autoresearch-results.jsonl`, check Honcho). If retreading, either have a strong reason or branch to something structurally different.

**Why this pipeline exists:** Autonomous execution is easy. *Informed* autonomous execution — Minh-specific, novel, grounded in what's been tried — is the hard part. This prevents generic mode collapse.

---

## Step 2: Scan & Pick (Triage)

### Score & Rank

For each candidate task, consider (roughly in weight order, adapt to context):

| Factor | Weight | Signal |
|--------|--------|--------|
| **Social urgency** | High | People waiting on Minh. Names in task description. Overdue social obligations. |
| **Minh's current interest** | High | What he's been talking about in recent threads. Novel > routine when energy is high. |
| **Quick-win clearability** | Medium-high | "Can I knock this out in 5 minutes?" High weight when energy is moderate. |
| **Metric impact** | Medium | Does this task directly move a metric in `goals/`? |
| **Blocks other tasks** | Medium | Completing this unblocks downstream work. Check `notes` for "depends on #X". |
| **Due date** | Medium-low | Matters for hard deadlines (flights, events) but routinely overridden by interest. |
| **Leverage rating** | Low-medium | The `leverage` field in todo.csv. Useful tiebreaker. |

**Key insight:** Minh's *stated* priority system (leverage > urgency) diverges from his *revealed* priority system (interest > social urgency > quick wins > leverage). Score based on revealed preferences.

### Propose Ranked List

Present 3-7 tasks:

```markdown
## Triage — [date]

**Reading the room:** [1-2 sentences on context — energy/focus/constraints]

### Recommended

1. **#ID — Task title** (assigned-to, due DATE)
   Why: [1 sentence — social urgency, metric impact, quick win, etc.]

2. **#ID — Task title** (assigned-to, due DATE)
   Why: [reason]

3. **#ID — Task title** (assigned-to, due DATE)
   Why: [reason]

### Also considered
- #ID — title (why not top: [reason])

### Flagged
- #ID — [X] days overdue, social obligation to [name] — worth clearing?
```

**"Reading the room"** is the agent's hypothesis about Minh's current state. If wrong, the correction is high-signal.

### After Minh Picks (or Auto Proceeds)

- **Semi-auto:** Minh picks from your list. Log the delta:
  - Picks your #1 → alignment confirmed
  - Picks your #3 → log why #1 and #2 were wrong (ask if unclear)
  - Creates an entirely different task → log that your list missed something (highest-signal correction)

- **Auto:** Pick #1 and proceed to Step 4. If Minh redirects mid-task → triage alignment failed, log correction.

Log triage alignment:
```
[FEEDBACK] Triage alignment: proposed [#A, #B, #C], Minh picked #B.
Delta: #A was deprioritized because [reason if known].
Pattern: [emerging pattern, e.g., "consistently picks social obligations over infrastructure"]
```

---

## Step 3: Create (When Needed)

Skip this step if a task file already exists or this is a quick oneshot.

### Add to todo.csv

1. Get next ID (see Reference: Get Next ID)
2. **Write leverage** — scan goals/, check values, write the reasoning chain (see Reference: Writing Prose Fields)
3. Write done-when with end goal (+ next milestone if ongoing)
4. **Fill the `origin` column** — if the task came from a specific message, put the permalink in the dedicated `origin` field (last column in todo.csv, last column in done.csv). Required for any task spawned by a Slack message, email, GitHub issue, or external conversation. See Writing Prose Fields → origin for format. Leave empty only for purely internal/agent-generated tasks (autoresearch, agent-initiated triage — use `Origin: ehoy/log/daily/YYYY-MM-DD.md` style file path if there is a logical anchor, otherwise leave empty).
5. Append row to `ehoy/tasks/todo.csv` (see CSV Edit Safety below)
6. **Paste the full entry in chat** for Minh to review
7. If it has a due date → set BOTH a cron reminder AND a Google Calendar event via the **remindme-custom** skill (Steps 2 + 3). Both are mandatory for due-date tasks — Slack cron is the working delivery, GCal is the phone-notification backup.
8. **Run dedup check** (see Reference: Dedup Check)

### Release Valve — Ask When Context is Missing

When creating a task, if `leverage` or `done-when` are missing critical context, **ask Minh directly** rather than creating a sparse task that can't be acted on autonomously.

Questions to ask:
- "Why does this matter to you?" (missing leverage — need the reasoning chain)
- "What does done look like?" (missing done-when — need exit condition)
- "Has anything been tried already?" (missing notes/state)

Use judgment — quick wins and obvious tasks don't need interrogation. But if a task spans a complex domain (health, investments, relationships) and the "why" or exit condition isn't clear, frontload the questions.

### Create Task File (for agent work)

**Always create a task file for agent work.** Benefits:
- Task-based logging (agent fills Progress section)
- Clear verification criteria
- Async handoff (agent can pick up without context)
- Audit trail for debugging

**Location:** `ehoy/tasks/task-files/{id}-{slug}/README.md` or `ehoy/tasks/task-files/{id}-{slug}.md`

**ID format:** Always 8-digit zero-padded (e.g. `00000597`, not `597`). This applies everywhere: CSV rows, task file names, folder names, and references in Slack/logs.

### Delegate to Another Agent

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

---

## Step 4: Execute

### First Action

0. **Mark task `in-progress`** in `ehoy/tasks/todo.csv`
1. **Pull latest:** `git pull --rebase origin main`
2. **Read your task file** in `ehoy/tasks/task-files/`
3. **Check Slack thread** if the task file has a `## Slack Thread` section — read for context, post your own updates there
4. **Announce:** Post `[STARTING] #{task_id}: {task title}` to the task's Slack thread

### Plan

1. **Break down the task** into explicit steps (foundations first, reversible before irreversible, validate assumptions early)
2. **Assess parallelism** — subagents for embarrassingly parallel or isolation-needing work; stay sequential for tight loops or shared state
3. **Ask clarifying questions** — surface ambiguities, propose your preferred approach
4. **Wait for confirmation** on complex/destructive/architectural tasks

### Metrics Loading (semi-auto/auto)

*(Skip if already loaded during Step 1 enrichment pipeline.)*

5. **Scan `goals/` frontmatter** — load only the 1-3 relevant METRIC.md files
6. **Read the task's `done-when` field** — this is your exit condition
7. **If resuming:** Read `tasks/autoresearch-results.jsonl` filtered by this task's ID
8. **Release valve:** When the metric is domain-obvious, propose a reasonable default and proceed

### Do the Work

1. Read CLAUDE.md for general principles
2. Read task file for specific instructions
3. **(semi-auto/auto)** State your hypothesis:
   ```
   [HYPOTHESIS]: I think doing X will improve metric Y because Z
   ```
4. Do the work
5. Append to Progress section as you go
6. Log milestones to Slack thread
7. Commit to main freely with descriptive messages, push to origin

### Progress Format

```markdown
### YYYY-MM-DD HH:MM
**Problem:** [What you're solving]
**Solution:** [What you did]
**Changes:** [Files modified]
```

---

## Step 5: Verify

1. Execute each check in the task file's Verification section
2. If ANY fail → debug, fix, re-run
3. If stuck after 3 attempts → invoke `beep-boop-call-your-human`
4. Only report success when ALL pass

### Feedback Logging (semi-auto/auto)

5. Log result vs hypothesis:
   ```
   [FEEDBACK]: Predicted X would improve Y. Result: [improved/unchanged/worse]. Delta: [measurement].
   ```
6. Log to `tasks/autoresearch-results.jsonl`:
   ```jsonl
   {"type":"result","experiment_id":"TASKID.N","task_id":"TASKID","commit":"SHORT_HASH","metric":VALUE,"status":"keep|discard|baseline","description":"[H] hypothesis — what was tried and result","timestamp":EPOCH}
   ```
7. Update the relevant metric's current value if measurable.

---

## Step 6: Complete

**Only mark done when Minh explicitly confirms.**

If work is done but not yet confirmed:
1. Write final verification results to Progress section
2. Report completion to Minh with summary
3. Leave task file and CSV row in place

Once Minh confirms:
1. Set status to `done` in todo.csv
2. Move row to `tasks/done/todo-done.csv` with `done-session` (today's date) and `done-notes`
3. Remove from todo.csv
4. Move task file to `tasks/done/task-files-done/`
5. Delete the associated cron job (`cron remove <id>`) AND GCal event (`gog calendar delete <calendarId> <eventId> --force`) if they still exist.
6. **Check for unblocked tasks:** Grep `tasks/todo.csv` for `blocked` tasks referencing this ID. Surface to Minh — do NOT auto-promote.
7. Desktop logs to daily note — don't touch `log/daily/` yourself

### Bulk Archive

```bash
grep ",done," ehoy/tasks/todo.csv   # find them
# For each: append to todo-done.csv with done_session + done_notes, then remove from todo.csv
# Also move matching task files: tasks/task-files/ → tasks/done/task-files-done/
```

### CSV Edit Safety

`todo.csv` is the highest-stakes file in ehoy — losing rows means losing reasoning/intent that's often irrecoverable. Two rules:

**1. Never use `'w'` / truncate mode.** Always append, or write to a temp file and `mv` atomically. The footgun: Python's `csv.DictWriter` (and similar) require all rows to conform to the declared schema. If even one pre-existing row has a stray unescaped comma or extra column (and several do — `#654`, `#668` as of 2026-05-18), the writer truncates the file then errors mid-write, silently destroying rows. *Witnessed failure: 2026-05-18, lost 17 rows; restored from git.*

Safe patterns:
- *Append-only:* `with open('tasks/todo.csv', 'a') as f: f.write(csv_writer_line)` — survives malformed pre-existing rows because it never reads them.
- *Atomic rewrite:* `csv.writer` to `tasks/todo.csv.tmp`, then `mv tasks/todo.csv.tmp tasks/todo.csv`. Use only when you genuinely need to rewrite the whole file (e.g. bulk status changes).
- Never `open(path, 'w')` directly on the live file.
- *Preserve line endings.* `todo.csv` uses CRLF (`\r\n`). Python text-mode I/O silently converts CRLF → LF on write, which produces a whole-file diff (every line shows as deleted-and-re-added) that buries any real change. For full rewrites, use binary mode: `open(path, 'rb')` → `data.split(b'\r\n')` → modify → `open(path, 'wb')` with `b'\r\n'.join(...)`. The diff-verification step (next) catches this if missed.

**2. Verify the diff matches intent after every commit.** Run `git diff HEAD~1 HEAD --stat tasks/todo.csv` (or full `git diff` for prose changes) and confirm the shape matches what you meant to do:
- Adding 1 task → expect ~1 net insertion at the bottom
- Marking 2 tasks done → expect 2 deletions from `todo.csv` + 2 insertions in `todo-done.csv`
- Mass status edit → row count should be conserved

If the diff shows unexpected deletions, unexpected insertions, or wildly more churn than expected (e.g. "40 deletions, 9 insertions" when you only added a row), *stop and investigate before pushing*. The cheap 5-second `git diff --stat` check catches truncation bugs, accidental file overwrites, line-ending normalisation, and quoted-field reflow before they propagate to remote. This generalises beyond CSV: *any commit whose shape doesn't match your stated intent deserves a second look.*

---

## Step 7: Loop (semi-auto/auto only)

**Manual mode: skip — you're done.**

- **Semi-auto:**
  - Metric improved? → Keep. Surface progress to Minh, ask if direction is right.
  - Not improved? → Discard/revert. Ask Minh for guidance.
  - More iterations possible? → Loop to Step 4 (new hypothesis).
  - Target met? → Step 6 (Complete).

- **Auto:**
  - Metric improved? → Keep. Loop to Step 4.
  - Not improved? → Discard. Try structurally different approach. Loop.
  - Stuck (3+ iterations, no progress)? → Report to Minh.
  - Target met? → Report to Minh → Step 6.

**Stopping heuristic:** Continue until results are satisfactory. No hardcoded iteration limits — calibrated through Minh's feedback over time.

---

# Autoresearch

Autoresearch = auto mode with mandatory deep enrichment, targeting a specific metric through iterative hypothesis testing. This is the autonomous research/improvement loop.

**When to use:** Agent-initiated experiments, metric optimization, "figure out how to improve X", benchmark grinding, any task where the approach isn't prescribed and iteration is expected.

### Kickoff

1. **Select target metric** — from `goals/` or the task's `done-when`. Must have a measurable current value and target.
2. **Run deep enrichment** (Step 1) — mandatory, not optional. Load metric, query Honcho for past attempts, check `autoresearch-results.jsonl` for what's been tried.
3. **Novelty check** — grep `autoresearch-results.jsonl` for this task ID. If prior iterations exist, review them. Don't retread unless iterating on a promising direction.

### The Loop

```
HYPOTHESIZE → EXECUTE → MEASURE → LOG → DECIDE → LOOP
```

4. **Hypothesize** — state what you think will work and why:
   ```
   [HYPOTHESIS]: I think doing X will improve metric Y because Z
   ```
5. **Execute** — implement the change (Step 4)
6. **Measure** — run verification, compare against baseline (Step 5)
7. **Log** — record to `tasks/autoresearch-results.jsonl`:
   ```jsonl
   {"type":"result","experiment_id":"TASKID.N","task_id":"TASKID","commit":"SHORT_HASH","metric":VALUE,"status":"keep|discard|baseline","description":"[H] hypothesis — what was tried and result","timestamp":EPOCH}
   ```
8. **Decide:**
   - Improved? → **Keep.** Commit stands. New hypothesis, loop to step 4.
   - No improvement? → **Discard.** Try structurally different approach. Loop.
   - Stuck (3+ iterations, no progress)? → Surface to Minh.
   - Target met? → Report to Minh → Step 6 (Complete).

### Anti-Patterns

- ❌ Running without checking what's been tried (retreading)
- ❌ Small variations on the same approach (local minima)
- ❌ Skipping the novelty check
- ❌ Generic approaches that don't use Minh-specific context from Honcho/metrics
- ❌ Not logging failed experiments (negative results are data)

### What Makes Good Autoresearch

The hard part isn't execution — it's generating *informed, novel* hypotheses. Each hypothesis should draw from:
- **Metrics context** — what does "good" look like for this domain?
- **Past attempts** — what's been tried and what worked/failed?
- **Minh's preferences** — Honcho search for relevant corrections/opinions
- **External research** — Exa search for practitioner approaches
- **Structural variety** — if last 2 attempts were similar, branch to something fundamentally different

---

# Autonomy & Escalation

**Default: keep going.** Frontload questions at the start, then run as far as possible.

**ALWAYS ask before:**
- Modifying secrets or credentials
- Destructive commands (delete, drop, truncate)
- Changing API contracts or database schemas
- Erasing git history (force push, reset --hard, rebase published history)
- Unclear scope or intent

**PROCEED without asking:**
- Reading files, running tests, formatting code
- Creating new files in expected locations
- Committing and pushing to main (announce each commit in Slack thread)
- Adding comments, updating docs

**Why commit-to-main is default:** Multi-agent, multi-device — GitHub is the shared bus, everything is reversible (`git revert`). For large production codebases, do a quick sanity check with Minh about auto-commit policy.

**Stop only when:**
- Explicit instruction to stop
- Blocker requiring someone else's response
- Destructive/irreversible action needs confirmation
- Tests fail unexpectedly, unfamiliar patterns, scope expansion
- Uncertain about Minh's intent

**When blocked:**
1. Continue unblocked parallel work
2. Write blocker to task file Progress section
3. Post to Slack thread
4. Invoke `beep-boop-call-your-human` for notification
5. Then stop on the blocked path

---

# Reference

## Files

```
ehoy/tasks/todo.csv                ← active tasks
ehoy/tasks/done/todo-done.csv      ← completed/cancelled tasks
ehoy/tasks/task-files/              ← scratchpad for active task files
ehoy/tasks/done/task-files-done/    ← task files for completed tasks
```

Always use `ehoy/` relative paths. Never absolute paths, never `workspace/tasks/`.

## Context-Aware CSV Operations

The CSV is large (~130KB, 400+ rows). **Don't load the full file into conversation context.**

**Targeted operations → inline (no subagent):**
1. `grep` for keywords, task IDs, or statuses
2. `read` with `offset` + `limit` for specific lines
3. `edit` for surgical changes

**Heavy operations → spawn subagent:**
- Full listing/triage, bulk edits, archiving, adding tasks (needs next-ID lookup), full reads (50+ lines)

Exception: if already inside a subagent, just do the work directly.

---

## CSV Schema

### todo.csv

```csv
id,created,due,status,assigned-to,agent-id,category,title,leverage,done-when,notes
```

### todo-done.csv (archive)

```csv
id,created,due,status,assigned-to,agent-id,category,title,leverage,done-when,notes,done-session,done-notes
```

### Fields

| Field | Format | Required | Description |
|-------|--------|----------|-------------|
| `id` | 8-digit zero-padded (e.g. `00000431`) | Yes | Sequential across both files |
| `title` | Free text | Yes | Brief task title |
| `status` | See status table | Yes | Current state |
| `assigned-to` | `human`, `agent`, `human+agent` | Yes | Who does this |
| `category` | `ehoy`, `work/hud`, `hive/finance`, etc. | Yes | Domain |
| `created` | `YYYY-MM-DD` | Yes | Creation date |
| `due` | `YYYY-MM-DD` | No | Deadline |
| `leverage` | Dense prose | Yes | Why this matters (see Writing Prose Fields) |
| `done-when` | Dense prose | Yes | Exit condition (see Writing Prose Fields) |
| `notes` | Dense prose | No | Operational context (see Writing Prose Fields) |
| `agent-id` | `carnie`, `peter`, etc. | No | Owning agent |
| `done-session` | `YYYY-MM-DD` | Archive only | When completed |
| `done-notes` | Free text | Archive only | Completion context / cancellation reason |

### Statuses

| Status | Meaning | Counts as overdue? |
|--------|---------|-------------------|
| `todo` | Ready to work on (default) | Yes |
| `in-progress` | Actively being worked on | Yes |
| `blocked` | Blocked by task or technical issue | Yes |
| `waiting` | On hold for external response | No |
| `ongoing` | Long-running, no hard deadline | No |
| `idea` | Future possibility | No |
| `backlog` | Optional / for reference | No |
| `done` | Completed or cancelled — move to archive | No |

`waiting` = nothing to do until external response. `blocked` = specific task/technical issue needs resolution.

Cancellations: Mark as `done`, explain in `done-notes`. No `cancelled` status.

Deprecated: `ready` (use `todo`), `active` (use `in-progress`).

### Agent Defaults

HUD / work tasks: `category` = `work/hud`, `agent-id` = owning agent.

---

## Writing Prose Fields

### `leverage` — "Why is Minh doing this?"

**Style: trigger → why Minh cares → what it unlocks.** Active voice. Name cause-and-effect chains. Write it like explaining to a smart friend.

**When creating, enrich by:** scanning `goals/` frontmatter, checking `USER.md`/`SOUL.md`, querying Honcho for past context.

Good:
```
Nancy asked for ZeroDayBench editing help two weeks ago and we haven't
delivered. She's one of the few active research collaborators — proactive
relational investment (not just obligation clearance) is a tracked metric
and a terminal goal. Delivering also forces a benchmark landscape review.
Letting this sit compounds social debt and risks the withdrawal pattern.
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

If the "why" isn't obvious, **ask Minh directly.**

### `done-when` — "When am I done?"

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
End goal: agents self-triage and execute without human steering.
Next: first semi-auto triage run completes without manual intervention.
```

Update next milestone when hit (keep end goal). When end goal is met, complete the task.

**For tasks where done-when is unclear:** Leave empty and flag — this signals the task needs scoping before autonomous work.

### `origin` — "Where this task came from"

*Dedicated CSV column (added 2026-04-28).* Holds a single permalink (or file path) pointing to the conversation/document that spawned the task. Makes every task traceable back to its source, which is critical for reconstructing intent later.

**Slack permalink format:** `https://menhguin.slack.com/archives/<channel_id>/p<ts_with_dots_removed>` — optionally append `?thread_ts=<thread_ts>` to preserve thread context. Example:
```
https://menhguin.slack.com/archives/C0ACD2BU01X/p1777384430645399?thread_ts=1777360608.210109
```
If message metadata is in your context (e.g. `message_id` and `chat_id` on inbound), construct the permalink directly — no API call needed. Otherwise use the Slack UI "Copy link" or the `message` tool.

**Other accepted origin forms:**
- File path: `ehoy/log/daily/YYYY-MM-DD.md` for daily-review-derived tasks
- GitHub URL: `https://github.com/<org>/<repo>/issues/<n>` for issue-derived tasks
- Email Message-ID or Gmail permalink for email-derived tasks

**Required for:** any task spawned by a Slack message, email, GitHub issue, or external conversation.
**Optional / leave empty for:** purely internal/agent-generated tasks (autoresearch, agent-initiated triage with no clear anchor).

**Backfill policy:** Existing rows have empty `origin` — acceptable. When you encounter an old task and the origin is recoverable from `notes` or daily-log search, opportunistically backfill it. Don't run bulk backfill jobs without checking with Minh first.

### `notes` — "What you need to pick this up"

- **State**: what's been tried, current status
- **Dependencies**: what blocks/is blocked by
- **Key decisions**: approach decisions already made
- **People**: who is waiting or involved
- **Re-trigger conditions**: for backlog/idea tasks, when to revisit

---

## Get Next ID

```bash
todo_max=$(grep -oE '^[0-9]{8}' ehoy/tasks/todo.csv 2>/dev/null | sort -n | tail -1)
arch_max=$(grep -oE '^[0-9]{8}' ehoy/tasks/done/todo-done.csv 2>/dev/null | sort -n | tail -1)
next=$(printf '%08d' $(( $(echo -e "${todo_max:-0}\n${arch_max:-0}" | sort -n | tail -1) + 1 )))
echo "Next ID: $next"
```

## Dedup Check

Required on every new task. Spawn a subagent to:
1. Scan `todo.csv` + `todo-done.csv` for similar titles, overlapping scope
2. **Identical match** → auto-merge (keep the one with more context)
3. **Closely related** → flag to Minh with both IDs
4. **No duplicates** → proceed silently

Skip if task was just split from or merged with another.

---

## Task File Template

**Location:** `ehoy/tasks/task-files/{id}-{slug}/README.md` or `ehoy/tasks/task-files/{id}-{slug}.md`
**ID format:** 8-digit zero-padded (e.g. `00000597-data-flow-catalog/README.md`)

```markdown
# Task #00000125: CRM Draft

## Slack Thread

Thread: https://menhguin.slack.com/archives/{channel_id}/p{timestamp_no_dots}
Channel: {channel_id} | thread_ts: {timestamp}

> **Creating agent:** Link the Slack message that kicked off this task.
> **Executing agent:** Read that linked message for additional context and
> post your own progress updates to the same thread.

## Prompt

[Detailed spec here]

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

**Verification in Progress section:**
```markdown
**Verification:**
✅ `grep -r "## Changelog" ...` — empty (passed)
✅ `tail -5 tasks/done/todo-done.csv` — shows migrations (passed)
**Done.**
```

---

## Delegation Reference

### Assigned-To → Mode

| Assigned-To | Who | Mode |
|-------------|-----|------|
| `human` | Minh | Manual |
| `agent` | CC/Carnie/Peter | Auto |
| `human+agent` | Both | Semi-auto |

**When in doubt:** If it requires judgment calls mid-execution, it's `human+agent`.

### Evaluate Leverage

- **High:** "Unlocks...", "Foundation for...", "Blocks..." — prioritize
- **Medium:** "Would help...", "Improves..." — good filler
- **Low:** "Nice-to-have", "Eventually..." — defer unless bored

**Leverage > priority.** "High priority" without leverage rationale = probably not actually high priority.

**Minh's blocking pattern:** "if we get X right, we can machine-gun Y" — look for these multipliers.

### Check Blockers

- "Depends on #X" → check if #X is done
- "Blocked by..." → skip unless resolved
- "Revisit when..." → check if condition met

### Parallelizability

**Safe:** Different project folders, greenfield, historical files, read-heavy.

**Danger:** Same CSV files, same config files, same README, any shared state.

---

## Managing Tasks

### Postpone

1. Update `due` field to new date
2. Append `Postponed from YYYY-MM-DD.` to `notes` (do NOT overwrite — append, so the count is preserved)
3. Update the associated cron job (`cron list` → find by task ID → `cron update`):
   - Bump `schedule.at` to the new datetime
   - Prefix `name` with `[×N]` where N = count of "Postponed from" occurrences in `notes` (1 for first postpone, 2 for second, etc.)
4. Update the associated GCal event (`gog calendar events list` → find by task ID in summary/description → `gog calendar events update`):
   - Bump `from`/`to` to the new datetime (+15min slot)
   - Prefix `summary` with `[×N]` to match the cron
5. Postpone count is derived, not stored: `notes.count("Postponed from")` is the source of truth. No new CSV column.

### List / Query

```bash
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
grep ",carnie$" ehoy/tasks/todo.csv
grep ",waiting," ehoy/tasks/todo.csv
```

### Daily Review Checklist

- List overdue tasks (`todo`, `in-progress`, `blocked`)
- List `waiting` tasks — flag stale ones
- Note progress on `ongoing` tasks
- Archive any `done` tasks still in todo.csv

---

## Common Mistakes

- ❌ Writing to `workspace/tasks/` instead of `ehoy/tasks/`
- ❌ Using low IDs without checking max across both files
- ❌ Using `cancelled` as a status (use `done` + `done-notes`)
- ❌ Rewriting full CSV without atomic write (temp file → mv)
- ❌ Loading entire CSV into main context (use subagents)
- ❌ Creating tasks without showing the entry in chat for review
- ❌ Sparse leverage ("medium", "high — important") — write the reasoning chain
- ❌ Missing done-when on tasks that need autonomous execution

---

## Quick Reference

| Phase | Action |
|-------|--------|
| Orient | Load context → Honcho search → "where's Minh's head at" |
| Scan & Pick | Score by revealed preferences → propose ranked list |
| Create | Task file + todo.csv row + dedup check |
| Execute | Mark in-progress → plan → do work → commit + push → Slack updates |
| Verify | Run all checks → log feedback (semi-auto/auto) |
| Complete | Minh confirms → archive CSV row + task file → check unblocked tasks |
| Loop | (semi-auto/auto) Re-triage or iterate if metric not met |
