# Task #00000578: Iterate on Bootstrap MDs

## Slack Thread

Thread: https://menhguin.slack.com/archives/C0ABMV03NJF/p1774915985669259
Channel: C0ABMV03NJF | thread_ts: 1774915985.669259

## Prompt

Review and improve AGENTS.md, SOUL.md, USER.md, TOOLS.md, and related bootstrap/workspace files. Capture recent learnings as reasoning-rich instructions, not bare rules.

**Read first:**
- `SOUL.md` — current philosophy
- `TOOLS.md` (symlinked from `CLAUDE.md`) — current operational instructions
- `AGENTS.md` — workspace-specific agent config

**Context:** Thread 1774915985.669259 in #carnie-the-carnifex (2026-03-30) surfaced several principles that aren't yet codified. Key reference — Minh's tweet (Feb 18, 2026, ❤️ 44):

> how I convey intent to autonomous AI agents:
> 1. frequently write 1-2 paragraphs of rationale (why > how)
> 2. when logging fixes, write Problem, Solution, Rationale
> 3. always make agents log direct quotes w/ no rephrasing
> 4. all instructions are recommendations subject to change

### Phase 1: Audit existing docs for violations

Scan SOUL.md, TOOLS.md, AGENTS.md for instructions that violate the principles below. Flag any "always do X" rules without reasoning, stale instructions without dates, or compressed rules stripped of context.

**Do not proceed to Phase 2 until Phase 1 audit is reviewed by Minh.**

### Phase 2: Draft additions

Add these 5 principles, placed in the right file based on scope (operational → TOOLS.md/AGENTS.md, philosophical/universal → SOUL.md):

**1. Documentation: Context Over Commands**
When documenting fixes, workarounds, or operational decisions: never write "always use [X]." Instead: "known bug/issue as of [date]: [Y] is broken due to [Z]. Applied fix: [X]."

Minh's 3 reasons:
1. If obsolete/not relevant, agent can exercise judgement or assuredly ignore — vs. blindly over-applying
2. When you *do* encounter it, you understand way more context around the mechanism and what was applied — way more helpful
3. Less chance of instruction conflict — explaining why and the context makes the agent less confused when rules seem to contradict

**2. Mode Collapse Prevention**
When editing skills, docs, or instructions: LLMs naturally compress toward clean rules stripped of reasoning. Preserve: why, when, what context, what it replaced. "DECIDED: X because Y, replacing Z" > "Always do X."

Minh's direct observation: "remember how whenever I tell you to edit a skill, I have to carefully tell you not to strip important reasoning?" — this is the primary failure mode.

**3. Cron Centralization**
Batch automated checks into daily/weekly/monthly digests. Minh: "Crons are things I create when I want you to remind me or do something later. They are by definition things I will forget. So I don't want 3 random crons a day that may overwhelm/be ignored versus one where I will always read and iterate on."

**4. Autonomous Loop Skepticism**
Minh's framework for what works: (1) one-shot tasks that shouldn't be replicated, (2) passive scripts/crons — deterministic, auditable, divided daily/weekly/monthly, (3) curated official skills, (4) Honcho for adaptive user modeling. Auto-improvement loops fail because every autonomous rewrite is lossy compression → mode collapse.

**5. Inference Over Instruction (Meta-Principle)**
Minh: "Note how I never tell you what to do but I let you infer to see if you can infer without the answer next time." If the agent can derive the reasoning, it generalizes. If following a rule, it misapplies when context shifts. Connected to tweet point #4: "all instructions are recommendations subject to change."

### Phase 3: Review existing instructions for consistency

Check that Phase 2 additions don't conflict with existing SOUL.md/TOOLS.md instructions. Resolve any tensions explicitly (document why one supersedes the other, don't silently override).

## Verification

- [ ] Each addition includes Minh's reasoning in his own words (direct quotes, not paraphrased)
- [ ] No new "always do X" rules without temporal scope or reasoning
- [ ] No existing instructions were silently deleted — any removals documented with rationale
- [ ] `grep -c "always" SOUL.md TOOLS.md AGENTS.md` — audit any "always" for appropriate context
- [ ] Phase 1 audit was reviewed by Minh before Phase 2 edits

## Progress

### 2026-03-30 18:30
**Created:** Task file from thread 1774915985.669259 in #carnie-the-carnifex. Scheduled for Sunday 2026-04-06 deep focus session.
