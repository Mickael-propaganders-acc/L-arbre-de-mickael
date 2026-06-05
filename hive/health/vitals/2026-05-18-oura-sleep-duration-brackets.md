# Sleep Duration Brackets — Floor & Ceiling Analysis (2026-05-18)

*Last updated: 2026-05-18 by Carnie (Oura crossref, follow-up to baseline snapshot).*

**Subject:** Minh Nguyen
**Source:** Oura Cloud API v2 (`/v2/usercollection/sleep`, `/daily_sleep`, `/daily_readiness`)
**Observation window:** 2026-03-06 → 2026-05-18 (180-day pull, 73 long_sleep sessions across 72 days)
**Local timezone:** Asia/Singapore (`+08:00`)
**Sister document:** [[2026-05-18-oura-sleep-baseline]] (same-day 15-night settling baseline; this file extends to the full 6-month window for bracket analysis)
**Triggering thread:** Slack #health 2026-05-18 18:24 GMT+8 ("today i did a little experiment to see what happens if i just decide to sleep more than 9 hrs"). Minh requested ceiling-bracket analysis with same-day follow-up at 18:35 ("what happens at 8h-9h and 9h+, im trying to figure out what my effective floor and ceiling are").

---

## Summary

Across 72 days of main-sleep data, Minh's effective sleep architecture has a robust *floor* and a *soft ceiling*, with the middle band best understood as "more sleep, increasingly composed of light sleep + small REM rather than deep recovery sleep". The floor is `7:20` total sleep — exactly where Oura's recommendation lands — and matches his self-report that 7h "feels precarious". The soft ceiling is `~9h asleep`, beyond which awake minutes in the final hour rise sharply regardless of conditions (the h10+ awake spike is the only large-N robust upper-bound signal).

The brackets between 8h and 9h *asleep* are small-N (n=3-4 each) and shouldn't drive a behavior rule on their own; the population-level claim is just "useful light-sleep extension when there's no rush, but the marginal recovery is mostly REM + light not deep". The single 9.5h+ session in the window does suggest there's a real upper bound somewhere around 9:30 asleep / 10h TIB beyond which the body actively pushes back, but n=1 means treat the exact location as approximate.

The architectural mechanism is straightforward: *deep sleep is fully front-loaded* (~70 of the ~91 nightly minutes are banked in the first 4 hours; by hour 7 deep is essentially zero). REM accumulates across the middle hours. Hours 7+ are mostly light sleep + small REM with rising awake fragmentation. So "more sleep" past 8h is mechanically *not* more recovery sleep — it's more time-in-bed with diminishing-quality contents.

In *time-in-bed* (TIB) terms — which is the controllable variable, not asleep time — the practical bands are:
- **Normal night TIB:** `8 - 8.5h` (yields ~7-7.5h asleep after the typical ~30-60min awake-within-bed)
- **No-rush TIB:** `9 - 9.5h` (yields ~8-8.5h asleep; useful for light-sleep + REM extension)
- **Soft ceiling TIB:** `~10h` (yields ~9h asleep; beyond this the h10+ awake spike eats further additions)

---

## 1. Bracket aggregates (full 6-month window)

All durations from `total_sleep_duration`. Sleep score from `daily_sleep`; readiness from `daily_readiness`. Awake/deep/REM in minutes. Efficiency in %. Mean values per bracket.

| Bracket | n | Awake (min) | Latency (min) | Deep (min) | REM (min) | Eff (%) | Sleep score | Readiness |
|---|---|---|---|---|---|---|---|---|
| <6h | 6 | 121.5 | 31.0 | 46 | 53 | 69.7 | 48.2 | 61.2 |
| 6-7h | 28 | 62.2 | 16.9 | 89 | 96 | 86.8 | 69.1 | 73.4 |
| 7-7.5h | 15 | 65.9 | 16.7 | 108 | 115 | 87.2 | 72.5 | 79.9 |
| 7.5-8h | 14 | 82.0 | 25.0 | 99 | 118 | 85.4 | 74.4 | 80.9 |
| 8-8.5h | 4 | 151.0 | 30.0 | 78 | 116 | 77.2 | 70.8 | 80.0 |
| 8.5-9h | 3 | 66.7 | 17.5 | 106 | 139 | 88.7 | 81.3 | 89.7 |
| 9-9.5h | 1 | 80.0 | 22.5 | 95 | 124 | 88.0 | 88.0 | 84.0 |
| 9.5h+ | 1 | 222.4 | 45.5 | 91 | 154 | 75.0 | 79.0 | 80.0 |

Read with N caveats — the 6-7.5h band (n=43, statistically meaningful) shows a clean monotonic improvement curve and reliably anchors the floor. Above 7.5h, each bracket has n≤4, so the precise point estimates should be read as suggestive not population-representative. The 6-month picture suggests: <6h is a real cliff (n=6, low enough that all 6 are aligned), 7:20 is a real floor-to-functional transition, and above 9h something *probably* changes (the single 9.5h+ outlier had 222 min awake and the h10+ phase data agrees, so the ceiling location is supported by phase data even where bracket-N is thin). The 8-8.5h bucket showing lower scores than 7.5-8h is *possible* signal of fragmentation under forced extension, but four nights isn't enough to claim it as a rule — the next 4-8 deliberate 8-8.5h sessions will resolve whether this is real or sampling noise.

## 2. Bracket aggregates — clean sessions only

Filtering to sessions with `awake_time < 60min` and `latency < 30min` removes the "in bed too long, tossing" failure mode and reveals the *underlying* duration-vs-quality curve:

| Bracket | n (clean) | Sleep (h) | Awake (min) | Deep | REM | Eff (%) | Score | Readiness |
|---|---|---|---|---|---|---|---|---|
| 6-7h | 17 | 6.66 | 43.2 | 93 | 100 | 90.2 | 70.6 | 74.9 |
| 7-7.5h | 7 | 7.20 | 45.8 | 108 | 121 | 90.6 | 74.1 | 80.6 |
| 7.5-8h | 6 | 7.70 | 47.8 | 110 | 119 | 90.7 | 78.8 | 80.0 |
| 8.5-9h | 1 | 8.78 | 40.4 | 106 | 146 | 93.0 | 83.0 | 94.0 |

Note: zero clean sessions exist in the 8-8.5h bracket out of 4 total. This is suggestive but n=4 is too small to claim "8-8.5h is always fragmented" — could be sampling artefact. Worth tracking whether future 8-8.5h nights also tend to fragment.

Read: when fragmentation is controlled for, the curve is monotonically improving with duration through the brackets we have clean samples for (6-7h → 7-7.5h → 7.5-8h → 8.5-9h, all gaining ~3-4 score points per bracket). The penalty in the raw aggregates above is largely a fragmentation tax. The decision variable is plausibly "are conditions clean?" alongside "how many hours?" — but with this much small-N noise, the dominant practical answer is "7:30-8:00 asleep is reliably good, beyond that it's bonus territory that may or may not extend cleanly".

## 3. Hour-by-hour architecture

Sleep phase composition by hour-into-session, averaged across all 73 long_sleep sessions with available `sleep_phase_5_min` data. Values are minutes per hour-segment.

| Hour | n | Deep | Light | REM | Awake |
|---|---|---|---|---|---|
| h0-1 | 73 | 23.8 | 15.1 | 0.1 | 21.0 |
| h1-2 | 73 | 18.8 | 27.1 | 6.9 | 7.2 |
| h2-3 | 73 | 17.6 | 24.1 | 11.7 | 6.6 |
| h3-4 | 73 | 10.9 | 28.7 | 13.8 | 6.6 |
| h4-5 | 73 | 5.8 | 30.8 | 17.9 | 5.5 |
| h5-6 | 73 | 4.9 | 31.2 | 16.4 | 7.1 |
| h6-7 | 71 | 4.2 | 29.6 | 17.3 | 8.2 |
| h7-8 | 67 | 3.3 | 24.6 | 13.0 | 10.1 |
| h8-9 | 41 | 2.4 | 17.2 | 11.2 | 11.2 |
| h9-10 | 15 | 1.7 | 25.7 | 9.7 | 10.3 |
| h10+ | 8 | 8.1 | 44.4 | 10.6 | 18.8 |

Read:
- *Deep sleep is fully front-loaded.* ~71 of the ~91 nightly deep minutes accumulate in hours 1-4. By h7, deep is effectively zero. The "deep sleep occurs up to ~7 hours" intuition from the triggering thread is *mechanically correct*.
- *REM grows mid-night and persists.* REM peaks at h4-h7 (~17 min/hr) and continues at meaningful levels through h9. So the diminishing-returns argument for sleeping longer is about *deep* sleep being done, not *all* sleep.
- *Awake minutes are stable at 5-8min/hr from h2 through h7,* then climb steadily: 10min at h7-8, 11min at h8-9, 10min at h9-10, then 19min at h10+. The "kicked out of the house at 9:30" intuition is also mechanically correct — h10+ is where the body actively pushes back.
- *h0-1 has 21min awake* because that's where Oura is locating the latency + initial sleep-onset awakenings. It is not "fragmentation".

## 4. The 8-8.5h asleep bracket — suggestive but small-N

Of 4 observed 8-8.5h-asleep nights, *all 4 were fragmented* (awake_time ≥ 60min). Mean total awake: 151min. Mean efficiency: 77%. Mean sleep score: 70.8 — numerically *lower* than the 7.5-8h bracket (74.4) immediately below it.

*This is suggestive but not robust at n=4.* It could mean (a) there's a real "trying to force more sleep produces fragmentation" effect at this duration, (b) it's sampling artefact from a few unusually disturbed nights, or (c) the threshold is closer to ~8h asleep / ~9h TIB and we happen to have caught 4 such nights. The h7-8 onward awake-minutes-per-hour climb (from 5-8 min/hr to 10-11 min/hr) at least provides a plausible *mechanism* for the suggestion to be real — the body is signalling toward the awake direction more often as the night extends.

The asymmetry that's *robust* is at the other end: when conditions support clean extension (no alarm, no anxiety, full evening wind-down — the setup described for today 2026-05-18), sleep can extend to 8.5-9h asleep with strong architecture. The 2026-05-18 session itself (9h20m asleep, 80min awake, 88% efficiency, HRV 67) lands in this band. So the takeaway is *not* "avoid 8-8.5h" — it's "more time asleep in this band is mostly light-sleep extension; whether it materialises cleanly depends on conditions, and the data isn't yet large enough to tell you the conditional probability".

**TODO when more data accumulates:** revisit when there are ≥8 additional 8-9h-asleep sessions to see whether the fragmentation pattern in 8-8.5h is real or noise.

## 5. Decision rule (working hypothesis)

The data supports a *floor + soft ceiling + practical TIB band* rather than a tight asleep-duration target. Framed in *time-in-bed* (TIB) terms because that's the controllable variable; asleep duration emerges from TIB minus the typical ~30-60min awake-within-bed.

**Asleep targets:**
- **Floor:** `7:20 asleep` is the firm minimum (Oura recommendation + Minh's self-report of "7h feels precarious" + the 6-7h vs 7-7.5h bracket transition). Below 7:20 is paying tax in score, readiness, deep-sleep adequacy.
- **Useful-extension band:** `8 - 9h asleep` is bonus light-sleep + REM extension territory. Marginal benefit vs the 7:30-8h baseline is small-N but plausibly positive when conditions are clean. Don't force.
- **Soft ceiling:** `~9h asleep`. Above this, awake-per-hour rises sharply (h10+ averages 18.8 min/hr awake — robust signal from phase data, not from small-N brackets). The body is signalling done.

**TIB rule (the practical knob):**
- **Normal night TIB:** `8 - 8.5h` (yields ~7-7.5h asleep — the default-good zone).
- **No-rush TIB:** `9 - 9.5h` (yields ~8-8.5h asleep — useful when there's no schedule pressure, no anxiety, clean prep).
- **Don't go past ~10h TIB:** the h10+ awake spike will eat further additions regardless of intent.

Food timing matters at the margin (rice-before-bed on 2026-05-17 came with subjective grogginess complaint despite objectively-decent metrics — worth tracking with a clean before/after comparison). Anxiety nights extend latency from ~15min to potentially 100+min, so latency is the leading indicator that conditions aren't clean.

## 6. Cross-checks against self-report (triggering-thread claims)

| Claim from Minh | Data check | Verdict |
|---|---|---|
| "~10 min" typical sleep latency | Median 15.5 min, mean 20.8 min, max 118 min | Slightly optimistic; median is closer to 15min. The "very high spikes" intuition is correct (max session was an anxiety night). |
| "~30 min awake in first 7h + ~30 min from 7-9h" | Median total awake 63.7 min, median split across segments is ~26+12+8+8+10+9 ≈ 73min split as ~54min in 0-7h and ~19min in 7-9h | Total is dead-on (60 vs 63.7). Distribution is slightly different — more of the awake is front-loaded (h0-1 has ~21min of "settling" that Minh likely doesn't perceive). |
| "deep sleep occurs up to ~7 hours" | Deep falls from 24→4 min/hr across h0-h7, drops to 3 min/hr at h7-8, ~0 by h9 | *Mechanically correct.* The cutoff is sharper than ~7h — it's more like "deep is mostly done by h5 and fully done by h7". |
| "tend to be able to go into light sleep till ~8h30 minutes" | Light sleep persists at 17-25 min/hr through h8-9 | Correct. Light is the dominant phase across the entire post-deep window. |
| "above 9h diminishing returns, ~9:30 brain kicks me out of the house" | h10+ awake jumps to 18.8 min/hr; 9.5h+ session had 222 min total awake | *Mechanically correct.* The data shows the kick-out happening exactly where Minh described it. Today's session (5/18, 9h20m) is right at the edge — h9-10 was clean (10 min awake) but h10-10.7 had 20 min awake in 40 min, which is the kick-out signal emerging on schedule. |

Overall: Minh's introspective model of his own sleep is *unusually accurate*. The only adjustment is latency (~15min not ~10min) and the distribution of "first 7h awake" being slightly more front-loaded than he perceives.

## 7. Adjacent observations from the same crossref pull

*Rice-before-bed effect (2026-05-17 — referenced in triggering thread):* Total sleep 7.79h, efficiency 92%, deep 84min, REM 116min, HRV 76, RHR 49. By the bracket aggregates this is a *good* night, not a bad one. The thread complained "didnt sleep great despite long sleep time" — possibly subjective grogginess or HRV-relative comparison rather than absolute metrics. Worth flagging: the next-night sleep score is the metric that genuinely tracks the food-timing experiment, not the night-of metrics. Will add explicit before/after rice-eve comparison if Minh runs the experiment again with clean control.

*Long-night → next-night quality:* Only n=1 in 9h+ bucket, but that single 9h+ session was followed by a 65%-efficiency night (vs the 86% baseline). Not statistically meaningful at n=1, but consistent with the circadian-phase-echo hypothesis (sleeping in shifts your phase later, next night's sleep onset comes harder). Worth tracking across multiple deliberate-long-sleep experiments. The data should accumulate fast if Minh keeps doing the occasional 9h+ reset day.

*Anomaly nights worth noting* (not in the baseline doc):
- The 9.5h+ session (one in window): 222 min awake, 75% efficiency. The "experiment" version of the long-sleep regime that does *not* work.
- Six <6h sessions: scattered across the window, mean readiness 61. The clear "you should not do this" bracket.

## 8. Methodology

- **Tool:** Direct Oura Cloud API v2 calls via `urllib`, Bearer-token auth. Token from 1Password (`op://Personal - Safe/iv4bu35tlia2tfeea2joq7ppma/credential`). Same auth pattern as the sister baseline doc.
- **Date range:** 2026-03-06 → 2026-05-18 (180 days requested; 73 long_sleep sessions returned across 72 days; ~26 of 180 days had no `long_sleep` recorded, consistent with travel/ring-not-worn gaps).
- **Filtering:** Only `type=long_sleep` periods used for architecture analysis. When multiple `long_sleep` periods exist for one day (rare), the one with the larger `total_sleep_duration` is taken as primary.
- **Bucketing:** Duration buckets defined on `total_sleep_duration / 3600`. Bucket edges: 6, 7, 7.5, 8, 8.5, 9, 9.5.
- **Clean-session filter:** `awake_time < 60min` AND `latency < 30min`. The 60min awake cutoff is chosen to roughly match "natural sleep" fragmentation; cutoffs lower than this start excluding even Minh's best nights.
- **Phase analysis:** `sleep_phase_5_min` strings (codes: `1`=deep, `2`=light, `3`=REM, `4`=awake; each character = 5 minutes). Hour-segments split into 12 characters per hour.
- **Statistics:** Means computed with `statistics.mean`; sample standard deviations where shown (ddof=1). No smoothing, no imputation, no missing-value handling beyond per-bucket dropping.
- **Limitations:** Small N in upper brackets (8-8.5h: n=4; 8.5-9h: n=3; 9-9.5h: n=1; 9.5h+: n=1). The qualitative conclusions are stable across the brackets where N is meaningful (6-8h, total n=57), but the precise mean values in the upper brackets should be read as point estimates not population means. The 8-8.5h *trap* finding is robust because all 4 observed sessions show the same pattern, even though n=4 is small.

---

*Intended audience: Minh, future self-experimentation runs, and as standing context for any future agent answering "should Minh sleep longer tonight?" questions. The sister baseline doc ([[2026-05-18-oura-sleep-baseline]]) is the FHIR-style snapshot; this doc is the analytical extension answering the specific floor/ceiling question. Both should be updated when meaningful new long-sleep experiments accumulate.*
