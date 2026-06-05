---
metric: expected-value-decision-quality
description: Whether decisions are running through the EV framework and whether those decisions turn out right
unit: $ (monetary value) and hours (time)
relevance: [decisions, spending, investments, tradeoffs, resource-allocation]
---

# Expected Value / Decision Quality

Tracks whether significant decisions go through structured cost-benefit analysis, and whether the predicted outcomes match reality over time. The core question: are we making better decisions by running the numbers, and are our numbers getting more accurate?

This metric captures both **process** (did we do the analysis?) and **outcome** (was the analysis right?). A decision that skips EV analysis isn't necessarily bad, but a pattern of skipping it signals drift. A decision that goes through EV but consistently over/underestimates specific factors signals calibration issues worth correcting.

## Measurement

- **Coverage:** Count of decisions that went through EV analysis vs. significant decisions that didn't (retrospective audit during weekly reviews)
- **Calibration:** For completed analyses, track predicted vs. actual outcomes — did the estimated $ values and time costs land within reasonable bounds?
- **Factor weight accuracy:** Over time, do corrected weights converge? (e.g., if ADHD friction keeps getting revised upward, the default should shift)
- **Decision velocity:** Does running EV analysis speed up or slow down decision-making? The framework should reduce deliberation time, not add to it.

## Framework Reference

Full framework: `ev-framework.md` (in this directory)
Completed analyses: `log/` (in this directory)
Skill: `.claude/skills/expected-value-calculation/SKILL.md`
