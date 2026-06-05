---
metric: ehoy-autonomy-and-understanding
description: How well agents model Minh's headspace and act autonomously from that model — autonomy and understanding are inextricably linked; you can't be autonomous without understanding intent
unit: Triage Alignment Score, Human Messages Per Task, Headspace Model Accuracy, Reactive Signal Integration
relevance: [autonomy, understanding, intent, headspace, triage, predictions, personalization, reactive-agents]
---

# Ehoy Autonomy and Understanding

**Core thesis:** Autonomy and understanding are not separate goals — they're the same thing at different time scales. Understanding is the model; autonomy is acting from that model without constant correction. The path to autonomy runs through building an increasingly accurate headspace model, not through getting better at following instructions.

## The Headspace Model Architecture

### Layer 1: Terminal Goals (Stable)
- Expanding human consciousness and civilization
- Starting a family
- These are the north stars — rarely change, guide everything else

### Layer 2: Active Strategic Fronts (Updates weekly)
The 3-5 active campaigns right now. As of Mar 31 2026:
- HUD platform features before Series A signals
- ICLR paper + travel logistics (leaving SF ~Apr 15, flying to Rio ~Apr 19)
- Agent infrastructure that compounds (this work — autonomy, headspace model, reactive signals)
- Personal life transitions (SF→SG, residency expiring Apr 19)

### Layer 3: Current Headspace (Updates daily)
What's actually on Minh's mind *today* — derived from:
- What he talked about in last 24-48h (Slack threads, messages)
- What emails came in (inbound pressure)
- What's on the calendar (scheduled commitments)
- What he worked on late at night (revealed preference via git/browser)
- What he's avoiding (overdue tasks he hasn't touched)

### Layer 4: Energy/Constraint State (Updates per-session)
- Execution mode vs exploration mode?
- High energy or depleted? (Oura readiness score, sleep debt)
- Pre-deadline crunch or post-refactor exhale?
- Focused (deep work) or interruptible (browsing, casual)?

## What We Measure

### Triage Alignment Score (Primary)
During triage, agent proposes ranked tasks. Minh picks. The alignment is the core metric.
- **Measurement:** NDCG — did the agent rank the chosen task highly?
- **Current state:** First autonomy run (#572) — 1/3 picks approved. Learning signal acquired.
- **Target:** 3/3 picks approved with rationale that matches Minh's own reasoning.

### Human Messages Per Completed Task
How much human input required for agent to complete work?
- **Manual baseline:** 10-20+ messages
- **Semi-auto target:** 3-5 messages
- **Auto target:** 0-1 messages (self-triage, Minh only approves)

### Headspace Model Accuracy
Does the agent's explicit model of Minh's priorities match Minh's revealed priorities?
- **Test:** Agent writes "here's my read of your current strategic fronts" → Minh corrects
- **Metric:** Correction rate over time. Fewer corrections = better model.
- **Log format:** `[HYPOTHESIS] Minh is focused on X because Y` → `[FEEDBACK] Correction: actually Z because W`

### Reactive Signal Integration
How many signal sources feed the headspace model? More signals = richer model = better predictions.

**Current (Mar 31 2026):**
- ✅ Slack history (what he's talking about)
- ✅ Calendar (what's scheduled)
- ✅ Oura ring (sleep, readiness, energy)
- ✅ Git activity (what he's committing)
- ✅ todo.csv + task files (declared priorities)
- ✅ Daily notes (synthesized context)
- ✅ Honcho cross-session (conversation patterns)

**In progress / next:**
- 🔄 Browser history / active tabs (revealed preference — daily export scripts exist, need access)
- 🔄 Peter's HUD workspace conversations (now fetched via SSH daily review Phase 1.5)
- 🔄 iMessage/Beeper (social context, who's he talking to)
- 🔄 Tab focus / app frontmost (attention state — Claude Code pattern)
- 🔄 Screen state / activity (idle detection)

### Delegation Threshold Optimization
Minh's framework: delegate when `P(success) × reversibility × (1/resource_cost)` is net positive.
- **Observation:** #572 (file renames) was good first pick — nearly 100% reversible, trivial cost, high P(success)
- **Application:** Find more tasks in this quadrant to expand autonomy surface

## From Cron to Ambient: The Architecture Evolution

### Current: Cron Agent
- Fires on schedule (daily review 00:00, autonomy trial 12:00)
- Does a thing, reports back
- Reactive to explicit triggers only

### Target: Ambient Agent
- Continuously maintains headspace model
- Polls signals every 15-30 min (Oura, browser exports, calendar, activity)
- Silent model updates — most signals don't trigger outbound messages
- Threshold-based messaging — only reach out when:
  - Something urgent appeared
  - Just woke up (good morning brief with day's priorities)
  - Idle >2h (gentle "here's what's on deck")
  - Deadline approaching + not started
  - Energy state shifted (Oura shows low readiness → suggest lighter tasks)

### The Claude Code Tab-Focus Pattern
Don't interrupt when focused. Batch for when they return.
- **Signals:** Terminal/IDE active = deep work, don't message
- **Signals:** Browser casual browsing = exploration mode, lighter touch OK
- **Signals:** Away from keyboard >30 min = queue everything for return

**Implementation on Mac Mini:**
- Check Behemoth SSH session activity
- Peekaboo for app frontmost detection
- Slack last-message time as proxy for "at keyboard"
- Oura wake time detection

## Iterative Improvement Mechanisms

### The Flywheel
1. Agent attempts headspace model → presents read of priorities
2. Minh corrects → corrections sharpen model
3. Corrections logged as `[FEEDBACK]` with reasoning
4. Next iteration starts from corrected model
5. Over time: corrections get smaller, model gets accurate
6. Autonomy emerges naturally from accurate model

### What to Log for Learning
- `[HYPOTHESIS]` — agent's guess about intent, priority, what happens next
- `[FEEDBACK]` — what actually happened, especially when different from hypothesis
- `[REASONING]` — Minh explaining why something matters (most valuable for future agents)
- `[FIX]` — debugging info with error strings (pattern-matchable)

### GEPA-Style Self-Evolution
Agents should evolve their own capabilities based on observed patterns:
- Notice recurring friction → propose skill improvement
- Track which hypotheses get confirmed vs corrected → calibrate confidence
- Surface meta-patterns: "Minh consistently prioritizes X over Y when Z condition holds"

## Measurement Framework (Bloom's Ladder)

| Level | Description | Current | Target |
|-------|-------------|---------|--------|
| 1. Remember | Recall stated preferences | ✅ | ✅ |
| 2. Understand | Explain why preferences exist | ✅ | ✅ |
| 3. Apply | Use preferences in routine situations | ✅ | ✅ |
| 4. Analyze | Break down complex situations | ✅ | ✅ |
| 5. Evaluate | Judge what matters in novel tradeoffs | 🔄 (1/3 picks) | ✅ (3/3 picks) |
| 6. Create | Generate accurate predictions about unseen futures | ❌ | 🔄 (occasional) |

Current: ~Level 4-5. Target: Consistent level 5, occasional level 6.

## Open Questions / Active Experiments

1. **What is the minimal set of signals for good headspace inference?** Do we need browser history or is Slack + calendar + Oura + git enough?

2. **How tight can the feedback loop be?** Daily review is 24h lag. Real-time signals (Oura wake detection, calendar 30-min warning) could be 10-30 min lag. What's the optimal? (Too tight = annoying, too loose = miss windows)

3. **Can we predict energy state from signal composition?** Oura readiness + sleep debt + time of day + calendar density → predict whether Minh is in "deep work" vs "logistics" vs "exploration" mode

4. **What's the right permission gradient for proactive messages?** Current: daily review posts to #automations, autonomy trial posts picks for approval. Next: proactive suggestions in DMs based on signal threshold. Later: autonomous execution with async notification.

## References

- Originated: Autonomy trial Run #1, Mar 31 2026
- Related threads: #main C08HLS8N831/1774928333902259 (semi-auto ehoy), #automations 1774983797.779419 (autonomy trial)
- Related goals: EV (decision quality), Health (energy state tracking)
