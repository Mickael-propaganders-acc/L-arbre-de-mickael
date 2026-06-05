# Metrics

Seed metrics for ehoy semi-auto. Each metric has a default quantification heuristic — treat as a starting suggestion, not a rigid formula. Agents should use common sense for edge cases and reasonable interpretations.

Generated 2026-03-21 from cross-referencing 5 independent analysts (4 reading daily notes Feb–Mar, 1 reading SOUL.md + USER.md only). Metrics ordered by convergence strength (how many independent analysts proposed them).

---

## Active

### 1. Task Backlog Pressure
**Convergence: 5/5 analysts**

How much unresolved work is piling up, weighted by how far behind each task is.

**Quantification:** Count of overdue tasks (due < today, status ∈ {todo, ready}) from `tasks/todo.csv`. Also compute sum of days overdue across all overdue tasks as a "debt load" number. Track daily. Severity tiers: 1–7 days (yellow), 8–30 days (orange), 30+ days (red). Flag when total count crosses 30 or any single task exceeds 30 days.

**Why it matters:** Every daily review from Feb through Mar flags growing overdue counts (20 → 28 → 39 → 56). Minh does periodic purges (Feb 24: 23 cleared, Mar 11: 21 cleared) but the backlog rebounds within days. The structural issue — tasks created faster than completed — hasn't resolved. This is the most consistently flagged problem across the entire dataset.

**Signals:** `tasks/todo.csv` due dates, daily review overdue counts, triage thread frequency.

---

### 2. Task Velocity
**Convergence: 4/5 analysts**

Whether the task backlog is growing or shrinking — the flow rate through the system.

**Quantification:** `(tasks completed + archived per day) − (tasks created per day)`. Track as 7-day rolling average. Positive = net progress. Negative for 3+ consecutive days = flag. Weight "idea" status tasks lighter than "todo" since ideas are low-commitment. Measurable from git diffs on `tasks/todo.csv` + `tasks/done/todo-done.csv`.

**Why it matters:** Feb–Mar pattern shows creation consistently outpacing completion (e.g., Mar 10: 1 completed vs 7 created = net −6), punctuated by massive triage purges. Tracking the ratio makes the accumulation visible before it becomes a crisis.

**Signals:** todo.csv changes, daily review task snapshot.

---

### 3. Deep Work Session Duration
**Convergence: 4/5 analysts**

Length and frequency of sustained, focused work sessions — where Minh's most consequential outputs emerge.

**Quantification:** A "deep work session" = ≥2 hours continuous engagement in a single thread/campaign (Slack thread timestamps, gap < 30 min). Track: longest session per day, total deep work hours per day, count of deep sessions. Agent can adapt the 2-hour threshold for shorter but demonstrably intense sessions (e.g., a 90-min philosophy extraction that produced a full skill). Can correlate with Oura readiness for energy-productivity patterns.

**Why it matters:** All major outputs (EV skill, navigation architecture, repo refactors, relationship analyses) emerged from marathon sessions (5–12 hours). Distributed sprints produce maintenance; deep sessions produce breakthroughs. Mar 2: "123-message thread spanning 16:49 to past midnight — single longest productive session in recent ehoy history."

**Signals:** Slack thread timestamps, git commit clustering, campaign duration in daily reviews.

---

### 4. Sleep Timing Regularity
**Convergence: 4/5 analysts**

Bedtime consistency — Minh's chronic weak point per Oura data. Sleep quality is fine; the schedule drifts relentlessly later.

**Quantification:** Bedtime hour (24h clock) as primary signal, Oura timing score (0-100) as secondary. Track 7-day rolling average of bedtime hour. Flag consecutive nights past 3am. Note: Oura's timing score doesn't adapt to chronotype and will always be red for late sleepers — the raw bedtime + its variance is more actionable than the score.

**Why it matters:** Mar 18: 3:14am bedtime (timing 4/100). Mar 19: 4:02am (timing 1/100). "Third consecutive night of 3am+ bedtime. Sleep score decent (76) but regularity deteriorating." The late-night sessions produce great output but compound sleep debt. This metric makes the tradeoff visible.

**Signals:** Oura sleep data (bedtime, timing score), last Slack message timestamp as proxy.

---

### 5. Agent Autonomy Index
**Convergence: 4/5 analysts**

How much work agents complete without Minh's direct involvement — proxy for system maturity and progress toward the semi-auto vision.

**Quantification:** Ratio of agent-initiated actions (autonomous commits, cron deliveries, proactive posts, self-triaged tasks) to human-initiated interactions per day. Also track: successful cron delivery rate, sub-agent completion rate, tasks where Minh only provided direction (1–2 messages) vs tasks requiring step-by-step driving. Rising ratio = system is working. Track alongside `assigned-to` field distribution in todo.csv (human → human+agent → agent progression per domain).

**Why it matters:** SOUL.md: "Remove him as bottleneck on execution; preserve his role as bottleneck on direction." Mar 16 diary: "Three late-night SKILL.md commits — autonomously upgrading the daily review... The fact that this kind of autonomous improvement is now happening without your direction is the ehoy thesis working." But gateway instability (8 restarts on Feb 17, timestamp bugs Mar 8) keeps pulling autonomy back.

**Signals:** Git commit authorship, Slack message initiator, cron success/failure logs, task `assigned-to` field trends.

---

### 6. Infrastructure vs. Goal-Advancing Ratio
**Convergence: 4/5 analysts**

What fraction of time goes to infrastructure/maintenance versus work that directly advances stated goals (HUD, research, investing, personal growth).

**Quantification:** Classify each campaign/thread as "infrastructure" (gateway fixes, migrations, cron debugging, repo cleanup, task triage, formatting fixes) or "goal-advancing" (HUD work, research, investing, relationship investment, health optimization, creative output). Default: count campaigns per category per day. Flag days where infra exceeds 80%. Feb 21 building philosophy explicitly warns: "it's very easy to just spend a day undisciplined vibe coding and have to spend all your time maintaining the clutter."

**Why it matters:** Feb 15–22 was ~85% infrastructure. Goal-advancing work appears in bursts (Feb 24: Anthropic deal sourcing; Feb 27: HUD job listing; Mar 2–4: EV skill). The risk: infrastructure work is always available and feels productive, while goal-advancing work requires energy and direction. This metric makes the balance visible.

**Signals:** Daily review campaign tags ([FIX] vs [REASONING]), task categories, git activity by repo.

---

### 7. Context Capture Density
**Convergence: 4/5 analysts**

How much decision-relevant reasoning gets externalized to persistent, searchable files versus lost in ephemeral conversation.

**Quantification:** Count per day: (a) decision-logged events (entries capturing *why*, not just *what*), (b) full quotes preserved in daily reviews, (c) external references logged to `external-sources.csv`, (d) diary entries written. Not just word count — count entries with rationale. Flag days with high Slack activity but low commit/note output (context loss risk). Feb 7: "If logging tries to skimp to preserve tokens, the entire system is doomed to fail."

**Why it matters:** USER.md: "Weaker in working memory. He uses you to compensate." SOUL.md: "Ground truth logs of intent should always be permanently logged... because once lost they are extremely hard to restore." The semi-auto vision depends entirely on corrections and reasoning being captured. If they're not, the flywheel stalls. This is the metric that measures whether the training signal pipeline is working.

**Signals:** Daily review quote count, external-sources.csv entries, diary section length, git commits with rationale in messages.

---

### 8. Physical Activity Load
**Convergence: 3/5 analysts**

Daily movement and exercise, which correlates with energy, mood, and ability to tackle demanding tasks.

**Quantification:** Oura activity score (0–100) as primary, step count as secondary. Flag days below 5,000 steps or below activity score 50 as sedentary. Track consecutive sedentary days as compounding risk factor. Correlate with next-day deep work duration and engagement onset latency for the real insight.

**Why it matters:** Mar 18: 2,435 steps, activity 48. Mar 19: 3,526 steps, activity 50 — "Two consecutive sedentary days", classified as "stressful" by Oura. When he surfaces after the Mar 19 gap: "blergh push both these out to saturday, im too braindead for high level arch stuff." USER.md frames health as "how to not lose" — the universal foundation.

**Signals:** Oura activity data, step count, active calories.

---

### 9. Social Obligation Decay
**Convergence: 1/5 analysts (but uniquely important)**

Interpersonal commitments aging without resolution — erodes trust on a non-linear curve.

**Quantification:** Identify tasks with social counterparties (names in task description). Track days overdue for each. Flag any social task > 14 days overdue. Cost function is non-linear — social trust degrades faster than technical debt. Distinct from general overdue count because the consequences are relational, not just operational.

**Why it matters:** #251 (Stephanie backpay) was 36+ days overdue across the entire Mar 11–19 window — flagged as "most socially urgent" repeatedly. Mar 16 diary: "the kind of thing that erodes social trust per unit of delay in a way that's hard to recover from later." USER.md describes the "giving asymmetry" — Minh gives extensively but this only works if commitments are honored. Only one analyst caught this, but it maps directly to a stated terminal goal.

**Signals:** todo.csv tasks containing personal names, due dates, overdue age.

---

### 10. Infrastructure Reliability
**Convergence: 2/5 analysts**

How often automated systems malfunction — crons, daily reviews, reminders, agent deliveries.

**Quantification:** Count infrastructure failures per day, categorized: broken output, double-post, wrong timing, delivery failure, agent unresponsive. Source: Slack #automations complaints (😠 emoji, "why did you post two reviews?"), cron delivery error logs. Flag when failures > 1/day over a week. Also track: whether the same failure class recurs (recurrence flag) — the Feb 12 cron delivery format bug happened 3 times before being documented.

**Why it matters:** Mar 2–9: daily review broke in a new way almost every single day (double-posts, wrong timestamps, format errors, DST drift). Each failure consumes Minh's attention and erodes trust in the system. The semi-auto vision requires reliable infrastructure — you can't iterate on metrics if the measurement system itself is broken.

**Signals:** Cron delivery logs, Slack #automations error messages, daily review coverage gaps.

---

### 11. Late-Night Productivity Tradeoff
**Convergence: 2/5 analysts**

Frequency and quality of post-10pm deep work sessions — Minh's characteristic pattern that produces great output but compounds sleep debt.

**Quantification:** Count of Slack messages sent 10pm–4am, weighted by thread length. Track whether the session produced a [REASONING] tag, completed task, or new framework. Dual-edged: track alongside next-day sleep score and next-day engagement onset latency to measure the actual tradeoff. The point isn't to eliminate late nights — it's to make the cost visible so the tradeoff is conscious.

**Why it matters:** Nearly every day's substantive work in the Mar 11–19 window happened after 10pm. Mar 11: 22:33–23:58 task knockdown sprint. Mar 13: 19:36–23:57 skill docs rewrite. Mar 19: 22:44–23:59 repo restructuring philosophy. These sessions are genuine output — but the 4am bedtime → 1/100 timing score → "braindead" next day cycle is real.

**Signals:** Slack message timestamps, Oura sleep data, next-day engagement onset.

---

### 12. Engagement Onset Latency
**Convergence: 1/5 analysts (but highly actionable)**

Time from waking to first system engagement — correlates with energy state and day productivity.

**Quantification:** `(first Slack message timestamp) − (Oura wake time)`, in hours. Short latency (< 2h) predicts high-energy productive day. Long latency (> 6h) predicts recovery/low-output day. Track alongside total Slack messages and deep work hours to confirm correlation.

**Why it matters:** Mar 18: woke 11:59, first Slack 12:04 (< 10min) → active, productive day. Mar 19: woke 12:21, first Slack 22:44 (10.5h latency) → "too braindead for high level arch stuff." Mar 17: woke ~12:00, first Slack 19:35 (7.5h) → trip transition day. This is a leading indicator — by mid-afternoon, if engagement hasn't started, the day's trajectory is set.

**Signals:** Oura wake time, first Slack message timestamp.

---

## Proposed (Philosophical — Stated Values Not Yet Tracked)

These emerged from SOUL.md/USER.md analysis but DON'T appear in daily activity data — making the gap itself the interesting signal.

### P1. Cross-Domain Connection Frequency
How often unrelated domains get linked in a single insight. USER.md: "If lunar mass drivers connect to attachment theory connect to AI funding dynamics, you see it immediately." Trackable via [REASONING] tags that reference 2+ distinct domains. Not yet measured.

### P2. Relational Investment Consistency
Whether the "start a family" terminal goal gets consistent attention vs multi-day gaps. USER.md: "The love for civilization and the love for her are the same capacity pointed at different scales." Trackable via messaging patterns, calendar events tagged personal/social. Not yet measured — and the absence is notable.

### P3. First-Principles Reframe Rate
How often problems get reframed before execution. SOUL.md: "The enemy's gate is down — reframe before executing." Trackable via conversation patterns ("the real goal is...", "wait, what are we actually trying to achieve?"). Not yet measured.

### P4. Exploration Breadth Before Commitment
How many alternatives are considered before narrowing on new projects. USER.md: "Unsupervised breadth first — sweep the option space." Trackable via task file "options considered" sections, web search diversity. Not yet measured.

---

## Rejected Candidates (Across All Analysts)

- **Streak counting (consecutive productive days)** — gamification creates perverse incentives; a rest day shouldn't feel like failure
- **Message count as productivity proxy** — volume ≠ value; a 2-message philosophical insight beats 50 logistics messages
- **Triage frequency as standalone metric** — subsumed by task velocity; triage is the mechanism, not the outcome
- **Financial portfolio return** — too noisy on daily/weekly timescales and not directly agent-actionable; thesis-tracking (#442) is the right abstraction
- **Token usage / API cost** — optimizing for tokens is Goodhart's Law waiting to happen; optimize for output quality instead
- **Calendar event count** — misleading; fewer meetings can mean more deep work OR more isolation; direction matters, not count
- **Travel logistics execution** — too seasonal/episodic to be a standing metric; covered by task backlog pressure when travel tasks exist
- **IRL activity coverage (gap hours)** — measuring "what we don't see" is inherently unreliable and creates surveillance vibes; better to improve capture tools (#320) than measure the gap
- **Email response time** — Minh doesn't prioritize email; tracking it would create false urgency
- **Philosophy thread count** — subsumed by novel insight generation + context capture density; counting threads incentivizes splitting conversations

---

*Generated by cross-referencing 5 independent metric analysts. Next step: crossref with todo.csv for task-metric alignment, then Minh audits.*
