# Metrics ↔ Tasks Cross-Reference

*Generated 2026-03-21. Cross-references `metrics/metrics.md` against `tasks/todo.csv` (~140 active rows).*

---

## Active Metrics

### 1. Task Backlog Pressure (5/5 convergence)
**Direct tasks:** NONE — no task explicitly targets reducing backlog pressure as a system property.

**Indirect tasks:**
- #522 — Task system overhaul part 2 (leverage/notes format + legacy cleanup) — cleaning up the system reduces perceived backlog
- #523 — Flesh out category tagging system — better categorization makes triage faster
- #527 — Rewrite agent-task-workflow for autonomous task chaining — agents auto-completing tasks reduces backlog
- #513 — Decide how to handle exploratory items without cluttering main todo — reduces noise in the backlog
- #208 — Extract blockers from human tasks — surfaces what's actually stuck vs just aging

**Gap analysis:** 🔴 The #1 convergence metric has ZERO tasks that directly target it. No task says "build the system that tracks/manages/reduces backlog pressure." #404 (design personal productivity metric) is adjacent but broader. The metric itself was just created — but the structural problem (creation > completion) has no systemic fix in the pipeline. The triage purges are manual and reactive.

---

### 2. Task Velocity (4/5 convergence)
**Direct tasks:**
- #404 — Design personal productivity metric — explicitly about measuring productivity, velocity is a component
- #527 — Rewrite agent-task-workflow for autonomous task chaining — directly increases completion rate

**Indirect tasks:**
- #188 — Optimise token inputs to reduce context length bloat — faster sessions → more tasks per session
- #470 — Sort out memory read-write (Honcho + QMD + Supermemory) — better context → faster task pickup
- #245 — Research embedding retrieval for semantic search — better retrieval → faster task understanding
- #117 — Multi-agent + parallel-agent + overnight agent — multiplies throughput

**Gap analysis:** 🟡 Modest coverage. No task explicitly tracks the velocity ratio (created vs completed per day). #404 is close but hasn't been started and is overdue (due Mar 19).

---

### 3. Deep Work Session Duration (4/5 convergence)
**Direct tasks:** NONE

**Indirect tasks:**
- #494 — Explore Oura Ring features + add biological datapoints — correlating readiness with productivity enables predicting deep work capacity
- #517 — Fill daily review timeline gaps — would make deep work sessions visible in the timeline
- #414 — Upgrade supplement stack — physical optimization supports sustained focus

**Gap analysis:** 🔴 No task targets measuring, protecting, or increasing deep work sessions. This is purely observed/emergent — no system incentivizes or tracks it.

---

### 4. Sleep Timing Regularity (4/5 convergence)
**Direct tasks:**
- #494 — Explore Oura Ring features + add biological datapoints — directly includes sleep data integration and correlation with productivity

**Indirect tasks:**
- #517 — Fill daily review timeline gaps — Oura sleep is one of the data sources listed
- #414 — Upgrade supplement stack (Magnesium, L-theanine) — directly affects sleep quality
- #520 — Check out superpower.com for health optimization — biomarker tracking tangentially related

**Gap analysis:** 🟡 #494 covers data collection but no task targets the *behavioral intervention* — no bedtime reminder, no late-night session cutoff, no system to make the tradeoff visible in real-time.

---

### 5. Agent Autonomy Index (4/5 convergence)
**Direct tasks:**
- #527 — Rewrite agent-task-workflow for autonomous task chaining — THE keystone task for autonomy
- #470 — Sort out memory read-write (Honcho + QMD + Supermemory) — better memory = more autonomous decisions
- #498 — Explore Honcho/Hermes Agent — reasoning over logs enables autonomous pattern detection
- #526 — Auto-optimization pipeline for SOUL.md/USER.md/CLAUDE.md — agents self-improving their own instructions
- #345 — Set up OpenClaw auto-update hook — infrastructure self-maintenance
- #441 — Auto-crawl changelogs to detect obsolete workarounds — autonomous maintenance

**Indirect tasks:**
- #245 — Semantic search — enables autonomous context retrieval
- #117 — Multi-agent architecture — multiplies autonomous capacity
- #188 — Token optimization — longer sessions = more autonomous work per turn
- #412 — Research local model options (Moondream) — fallback autonomy when API is down
- #413 — Bump subagent maxChildrenPerAgent — increases parallel autonomous work
- #519 — Set up OpenClaw on Zo Computer — more autonomous compute
- #533 — Iterate on autoresearch skill — autonomous research loops

**Gap analysis:** 🟢 **MOST-COVERED METRIC — 6 direct, 7+ indirect tasks.** This is where the bulk of ehoy investment is going.

---

### 6. Infrastructure vs. Goal-Advancing Ratio (4/5 convergence)
**Direct tasks:**
- #404 — Design personal productivity metric — would make infra/goal ratio visible

**Indirect tasks (goal-advancing work):**
- #85 — Flesh out and unblock liveweb + moneybench (HUD) — actual job work
- #529 — HUD Homepage GEO/SEO — goal-advancing (HUD visibility)
- #531 — Help Nancy edit ZeroDayBench draft — goal-advancing (research)
- #70 — Write AI Research guide — goal-advancing (credibility/external)
- #69 — Create personal website — goal-advancing (presence)
- #465 — Research space stocks + write theses — goal-advancing (investing)
- #442 — Thesis-driven portfolio monitor — goal-advancing (investing)
- #46 — Scope interp project — goal-advancing (research)

**Indirect tasks (infrastructure):**
- #345, #441, #345, #188, #296, #418, #419, #429, #448 — all infrastructure

**Gap analysis:** 🟡 No task tracks the ratio itself. The insight from the metric definition — that infra feels productive and is always available while goal work requires energy — has no systemic countermeasure. A daily classification system isn't built.

---

### 7. Context Capture Density (4/5 convergence)
**Direct tasks:**
- #71 — Make logging more fun/natural/creative — directly improves capture quality
- #526 — Auto-optimization pipeline from Slack threads — extracts context from conversations into persistent files
- #517 — Fill daily review timeline gaps — expands what gets captured
- #450 — Backfill external links into external-sources.csv — centralizes references
- #265 — Backdate external_source for archived tasks — retroactive capture
- #257 — Backdate/document original sources of inspiration — citation cleanup
- #113 — Transfer deep research results to ehoy — context migration

**Indirect tasks:**
- #470 — Honcho/QMD/Supermemory memory stack — reasoning over captured context
- #498 — Honcho integration — formal logic over observations = better context utilization
- #419 — Migrate Carnie memory files to ehoy — consolidates scattered context
- #530 — Weekly location recap — captures offline context
- #347/352 — Write down Google Keep / EAG notes — captures ephemeral context

**Gap analysis:** 🟢 **SECOND-MOST-COVERED METRIC — 7 direct, 5+ indirect.** Heavy investment here. But note: most direct tasks are *backfill* (retroactive), not *pipeline improvement* (proactive). The #526 auto-optimization pipeline is the only forward-looking automated capture system.

---

### 8. Physical Activity Load (3/5 convergence)
**Direct tasks:**
- #494 — Explore Oura Ring features — includes activity data integration
- #53 — Connect with fitness trainer + find gym + book saunas — direct physical activity enablement

**Indirect tasks:**
- #414 — Upgrade supplement stack — supports physical performance
- #76 — Research fitness tracker integration (backlog) — data collection
- #453 — Research AI wearable options — activity tracking angle
- #520 — Check out superpower.com — health optimization platform

**Gap analysis:** 🟡 Data collection is covered (#494), but no task targets *increasing* activity. #53 is the only direct action item and has no due date. No accountability system (e.g., step alerts, sedentary day flags).

---

### 9. Social Obligation Decay (1/5 convergence, uniquely important)
**Direct tasks:**
- #251 — Pay Stephanie October backpay — THE exemplar task for this metric (36+ days overdue per metric definition)
- #64 — Respond to message backlog (2+ weeks) — social debt clearance
- #264 — Bug Jay for Stephanie updates — relationship maintenance

**Indirect tasks:**
- #281 — Follow up with conference contacts (Allen + AAAI) — social follow-up
- #348 — EAG follow-ups — social follow-up
- #406 — Follow up with River about OpenAI — social follow-up
- #528 — Meet Dylan's friend in Oregon — social
- #223 — Follow up with Vik on Moondream — research/social
- #224 — Follow up with Zihan on RAGEN — research/social
- #189 — Person CRM — would make social obligations trackable systemically
- #516 — O-1 visa check-ins with Plymouth — not social-personal but obligation-based

**Gap analysis:** 🟡 Tasks exist but they're individual fires, not a system. #189 (CRM) would be the systemic fix but it's been postponed repeatedly (due Mar 24, originally created Jan 8). The metric's non-linear cost function (social trust decays faster than technical debt) means the individual tasks matter more than having a tracking system — but the tasks themselves keep getting postponed.

---

### 10. Infrastructure Reliability (2/5 convergence)
**Direct tasks:**
- #345 — Set up OpenClaw auto-update hook — prevents version-related breakage
- #441 — Auto-crawl changelogs to detect obsolete workarounds — proactive maintenance
- #448 — Beeper setup + OpenClaw node fix — fixing specific reliability issue
- #356 — Fix HUD gateway + OpenClaw Codex integration — fixing specific reliability issue
- #429 — GCP VPS downsize + weekly backup snapshots — infrastructure resilience
- #493 — Fix credentials and 1Password workflow — credential reliability

**Indirect tasks:**
- #218 — Back up ehoy-data + cloud sync — data resilience
- #418 — Sync Carnie secrets to 1Password — credential portability
- #296 — Evaluate cloud hosting alternatives — infrastructure diversification
- #519 — Set up OpenClaw on Zo Computer — redundant compute

**Gap analysis:** 🟢 Well-covered by many specific fix tasks. But note: these are all *fixing individual things* — no task builds an automated reliability monitoring/alerting system. The metric suggests tracking failure count per day, but nothing implements that dashboard.

---

### 11. Late-Night Productivity Tradeoff (2/5 convergence)
**Direct tasks:** NONE

**Indirect tasks:**
- #494 — Oura Ring integration — provides the sleep score data needed to see the tradeoff
- #517 — Fill daily review timeline gaps — would capture late-night session timestamps
- #404 — Design personal productivity metric — adjacent

**Gap analysis:** 🔴 No task targets making the late-night tradeoff visible. This is entirely a *measurement* gap — the behavior is consistent (nearly all substantive work happens after 10pm) but the cost (next-day impairment) is never surfaced in real-time.

---

### 12. Engagement Onset Latency (1/5 convergence)
**Direct tasks:** NONE

**Indirect tasks:**
- #494 — Oura Ring integration — provides wake time data
- #517 — Fill daily review timeline gaps — would capture first-engagement timestamp

**Gap analysis:** 🔴 No task targets this. It's a pure leading indicator — by mid-afternoon, if engagement hasn't started, the day's trajectory is set. Could be trivially computed (Oura wake time − first Slack message) but nothing builds this.

---

## Proposed Metrics

### P1. Cross-Domain Connection Frequency
**Direct tasks:** NONE
**Indirect:** #514 (Sam Altman blog scrape — surface frameworks) is tangentially related, and #275 (min-p sampling research) is an *example* of cross-domain thinking, not a task that measures it.
**Gap:** 🔴 Completely untracked. Would need to tag [REASONING] entries by domain count.

### P2. Relational Investment Consistency
**Direct tasks:** NONE (as a *metric*)
**Indirect:** The social follow-up tasks (#64, #264, #281, #348, #406, #528) represent relational *actions* but nobody measures consistency of attention to the "start a family" terminal goal.
**Gap:** 🔴 Notably absent. The metric definition itself flags this: "the absence is notable."

### P3. First-Principles Reframe Rate
**Direct tasks:** NONE
**Indirect:** #468 (review BOTEC/EV system) involves reframing decisions, but doesn't track reframe frequency.
**Gap:** 🔴 Would require conversation analysis tooling.

### P4. Exploration Breadth Before Commitment
**Direct tasks:** NONE
**Indirect:** Many idea-status tasks represent exploration (#117, #518, #511, #538, #539, #540) but nothing measures breadth *before narrowing*.
**Gap:** 🔴 Structural pattern, not tracked.

---

## Summary Tables

### Investment Heatmap (tasks per metric)

| Metric | Direct | Indirect | Total | Status |
|--------|--------|----------|-------|--------|
| **5. Agent Autonomy Index** | 6 | 7+ | **13+** | 🟢 Over-invested? |
| **7. Context Capture Density** | 7 | 5+ | **12+** | 🟢 Well-covered (but retroactive-heavy) |
| **10. Infrastructure Reliability** | 6 | 4 | **10** | 🟢 Well-covered (but fix-by-fix, no monitoring system) |
| **9. Social Obligation Decay** | 3 | 8+ | **11** | 🟡 Many individual tasks, no system |
| **8. Physical Activity Load** | 2 | 4 | **6** | 🟡 Data-covered, action-gap |
| **4. Sleep Timing Regularity** | 1 | 3 | **4** | 🟡 Data yes, intervention no |
| **2. Task Velocity** | 2 | 4 | **6** | 🟡 Modest |
| **6. Infra vs. Goal Ratio** | 1 | 8+ | **9+** | 🟡 Lots of tasks on both sides, ratio itself untracked |
| **1. Task Backlog Pressure** | **0** | 5 | **5** | 🔴 #1 convergence, zero direct |
| **3. Deep Work Session Duration** | **0** | 3 | **3** | 🔴 Not targeted |
| **11. Late-Night Tradeoff** | **0** | 3 | **3** | 🔴 Not targeted |
| **12. Engagement Onset Latency** | **0** | 2 | **2** | 🔴 Not targeted |
| **P1. Cross-Domain Connection** | 0 | 0 | **0** | 🔴 Zero |
| **P2. Relational Investment** | 0 | 0 | **0** | 🔴 Zero |
| **P3. Reframe Rate** | 0 | 0 | **0** | 🔴 Zero |
| **P4. Exploration Breadth** | 0 | 0 | **0** | 🔴 Zero |

### Zero-Direct-Task Metrics (Under-invested)

1. **Task Backlog Pressure** — ironic: the most-convergent metric has no systemic fix
2. **Deep Work Session Duration** — the thing that produces breakthroughs isn't tracked or protected
3. **Late-Night Productivity Tradeoff** — the cost of the primary work pattern is invisible
4. **Engagement Onset Latency** — trivial to compute, nobody's building it
5. **All four proposed metrics** — by definition untracked, but P2 (Relational Investment) maps to a terminal goal

### High-Leverage Multi-Metric Tasks

These tasks improve 3+ metrics simultaneously:

| Task | Metrics Affected |
|------|-----------------|
| **#494** — Oura Ring integration | Sleep (#4), Activity (#8), Late-Night (#11), Engagement Latency (#12), Deep Work (#3 via correlation) |
| **#517** — Fill daily review timeline gaps | Context Capture (#7), Deep Work (#3), Late-Night (#11), Engagement Latency (#12), Infra/Goal Ratio (#6) |
| **#527** — Autonomous task chaining | Agent Autonomy (#5), Task Velocity (#2), Backlog Pressure (#1) |
| **#404** — Design personal productivity metric | Task Velocity (#2), Infra/Goal Ratio (#6), Deep Work (#3), Backlog Pressure (#1) |
| **#526** — Auto-optimization pipeline for SOUL/USER/CLAUDE | Context Capture (#7), Agent Autonomy (#5), Infra/Goal Ratio (#6) |
| **#470** — Memory stack (Honcho + QMD + Supermemory) | Agent Autonomy (#5), Context Capture (#7), Task Velocity (#2) |

**#494 is the single highest-leverage task** — it provides data infrastructure for 5 different metrics. #517 is second — it's the pipeline that makes multiple metrics computable.

---

### Orphan Tasks (No Clear Metric Mapping)

These active tasks don't map to any defined metric. This doesn't mean they're wrong — it might indicate missing metrics or that they serve goals outside the metric framework.

**Exploratory/Fun (probably fine as-is):**
- #75 — Claude hardware integrations
- #272 — Claude Connect dating app concept
- #336 — Link Carnie up via Bluetooth with Dyson Airwrap
- #521 — Add game assets to coding setup
- #541 — Newspaper-format agent dashboard ("The Foreman Dispatch")

**Administrative/Financial (probably need a metric or are just life maintenance):**
- #337 — Settle Worldcoin account recovery
- #411 — Prep and file personal taxes
- #466 — Review HUD reimbursements
- #463 — Subscription review + cancel M365
- #536 — Scope student discounts
- #299 — Clean up email accounts
- #340 — Research Chase alternatives

**HUD Work (covered by "goal-advancing" but not a standalone metric):**
- #85 — liveweb + moneybench
- #529 — HUD GEO/SEO
- #531 — ZeroDayBench draft
- #542 — Factory AI Missions evaluation
- #481–490 — All recruiting backlog tasks

**Research (goal-advancing, not independently tracked):**
- #46 — Scope interp project
- #275 — min-p sampling research
- #344 — Email Alec Radford
- #82 — Claude Code + LaTeX workflow

**Life Decisions (high-stakes, low-frequency):**
- #221 — Decide LOA vs finish SMU vs alternatives
- #516 — O-1 visa process

**Tool/Platform Evaluation (infrastructure, arguably covered by Agent Autonomy or Infra Reliability):**
- #511 — Evaluate Perplexity Computer
- #518 — Evaluate multi-agent IDE/TUI options
- #538 — Explore Vercel sandboxes
- #539 — Brooks' "design concept" pattern
- #540 — Evaluate taste-skill repo

---

## Key Findings

### 1. The Autonomy Paradox
Agent Autonomy (#5) has 13+ tasks targeting it — more than any other metric. But the *infrastructure reliability* that autonomy depends on (#10) is covered only by individual fix tasks, not by a monitoring system. You're building the car without building the dashboard.

### 2. The Backlog Pressure Paradox
The single most-convergent metric (5/5 analysts) — the one every daily review flags — has zero direct tasks. The system creates tasks faster than it completes them, and no task addresses *that structural dynamic*. The closest thing is #527 (autonomous task chaining, which increases completion rate) and #513 (handling exploratory items, which reduces creation noise).

### 3. The Health Metrics Data-Action Gap
Sleep (#4), Activity (#8), Late-Night Tradeoff (#11), and Engagement Latency (#12) all converge on #494 (Oura integration) for *data collection*. But data without intervention is just observation. No task builds: bedtime alerts, sedentary day nudges, late-night session cost reminders, or morning engagement triggers.

### 4. The Retroactive Context Trap
Context Capture (#7) looks well-covered with 12+ tasks — but most are *backfill* operations (#257, #265, #450, #113, #347, #352). Only #526 (auto-optimization pipeline) and #71 (make logging more fun) target the *forward pipeline*. The system is investing heavily in recovering past context but less in preventing future context loss.

### 5. The Relational Blind Spot
Terminal goal: "start a family." Proposed metric P2 (Relational Investment Consistency) has zero tasks. Social Obligation Decay (#9) has tasks but they're all *obligation clearance* (paying Stephanie, following up with contacts) — maintenance, not investment. No task targets proactive relational investment toward the terminal goal. This is the gap the metrics file itself flagged as "notable."

### 6. #404 Is Overdue and Keystone
Task #404 ("Design personal productivity metric") was due Mar 19, is still todo, and is the natural home for implementing metrics #1, #2, #3, #6, and #11. It's been postponed twice. If any single task should be unblocked, it's this one — it's the meta-task that would instantiate half the metric framework.
