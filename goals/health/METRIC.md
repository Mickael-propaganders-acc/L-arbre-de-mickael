---
metric: health
description: Human biological substrate — sleep quality/timing, physical activity, HRV, stress-to-recovery ratio
unit: Oura scores (0-100), hours, bpm, ms
relevance: [sleep, exercise, oura, biometrics, energy, recovery, medication]
---

# Health

Tracks the biological foundation that enables everything else. "How to not lose" — the universal substrate. Currently low-touch (Oura data pulled into daily review), but eventually the platform for health experiments and correlation tracking.

## What We Measure

### Sleep Timing Regularity
Bedtime consistency — Minh's chronic weak point. Sleep quality is generally fine; the schedule drifts relentlessly later.
- **Primary signal:** Bedtime hour (24h clock), 7-day rolling average
- **Secondary:** Oura timing score (0-100) — note: doesn't adapt to chronotype, will always be red for late sleepers
- **Flag:** Consecutive nights past 3am. Three in a row = pattern, not accident.

### Physical Activity Load
Daily movement and exercise. Correlates with next-day energy and cognitive capacity.
- **Primary signal:** Oura activity score (0-100)
- **Secondary:** Step count, active calories
- **Flag:** Days below 5,000 steps or below activity score 50 = sedentary. Track consecutive sedentary days as compounding risk.

### Stress-to-Recovery Ratio
Physiological stress load versus recovery capacity — leading indicator of burnout risk.
- **Signal:** Oura stress classification (hours of high stress vs hours of recovery)
- **Flag:** Anything above 3:1 stress-to-recovery ratio. Track 3-day rolling average.

### Sleep Quality (Baseline)
Overall sleep health — less variable than timing but worth tracking for degradation.
- **Signal:** Oura sleep score, HRV (avg + trend), resting HR
- **Flag:** Sleep score < 70 or readiness < 75

## Data Source
Oura Ring API via `oura-analytics` skill. Data pulled into daily review Day Context section.

## Future
Health experiments (supplements, exercise protocols, sleep interventions) can use the autoresearch loop in agent-task-workflow semi-auto mode — Oura data as the metric, interventions as the experiments.
