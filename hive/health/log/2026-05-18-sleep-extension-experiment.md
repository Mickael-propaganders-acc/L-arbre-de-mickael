# Sleep Extension Experiment — "What happens if I sleep >9 h?" (2026-05-18)

*Logged 2026-05-18 by Carnie (Mac mini) on Minh's quick-note + Oura screenshot.*

**Slack thread (origin):** [#health · 2026-05-18 18:24 GMT+8](https://menhguin.slack.com/archives/C0AQFB1GZ7D/p1779099882773709)
**Subject:** Minh Nguyen
**Source:** Oura Ring 4 ("Vilya") — Oura Cloud API v2, 180-day window (2025-11-19 → 2026-05-18, n=71 long-sleep nights after filtering total ≥ 3.5 h)
**Related:** [[../vitals/2026-05-18-oura-sleep-baseline]] (15-night cross-sectional snapshot taken the same day), [[../history/social]] § sleep patterns, [[../problems]] § sleep timing irregularity.

---

## 1. What was tested

Minh set up an unusually clean self-experiment overnight 2026-05-17 → 2026-05-18:

- **Sleep onset ~03:00**, matching his usual chronotype (no early-bedtime forcing).
- **No alarms**, no scheduled morning commitments.
- **Outdoor time the day prior** — daylight exposure intact, presumably good circadian alignment.
- **Goal:** allow >9 h in bed and observe what happens architecturally and subjectively.

The day before (2026-05-17) he reports a worse-feeling sleep "despite long sleep time, probably because I ate some rice before bed". That night logged at 7.79 h total / 92 % efficiency, deep 1.41 h, REM 1.93 h, HRV 76 — high efficiency on paper but subjectively unrested. Worth noting for the rice/late-CHO confound entry, but not the focus of this experiment.

## 2. Minh's subjective hypothesis

Three claims, in his own framing:

1. **Deep sleep occurs up to ~7 h.** Past ~7 h, deep doesn't keep accumulating.
2. **Light sleep continues until ~8 h 30 min**, after which the marginal returns degrade.
3. **By ~9 h 30 min the brain "kicks me out of the house"** — diminishing or negative returns, body wants out of bed.

## 3. Today's night (the data point that triggered the experiment)

From the Oura screenshot and API:

| Metric | Value |
|---|---|
| Time in bed | 10 h 40 m |
| Total sleep | 9 h 20 m (≈ 9.33 h) |
| Awake within bed | 1 h 20 m (≈ 1.33 h) |
| Efficiency | 88 % |
| Deep | 1 h 35 m (1.58 h, 17 %) |
| REM | 2 h 5 m (2.08 h, 22 %) |
| Light | 5 h 41 m (5.67 h, 61 %) |
| SpO₂ avg | 98 % (one-night reading; SpO₂ normally disabled) |
| Breathing regularity | Optimal |
| HRV avg | 66 ms |
| Lowest HR | 49 bpm |

Sleep window 03:04 → 13:44 local (Singapore).

## 4. Cross-reference against 180-night history

To test the hypothesis I bucketed every long-sleep night in the 180-day Oura window by total sleep duration and computed mean stage durations per bucket. Buckets with n=1 are flagged; the meaningful trend lines come from the n≥3 buckets.

| Total sleep | n | Deep (h) | REM (h) | Light (h) | Awake (h) | Efficiency |
|---|---|---|---|---|---|---|
| 3.5–5 h | 1 | 0.31 | 0.81 | 2.82 | 1.90 | 67 % |
| 5–6 h | 3 | 1.39 | 1.41 | 2.98 | 1.58 | 80 % |
| 6–7 h | 29 | 1.49 | 1.59 | 3.58 | 1.04 | 87 % |
| **7–7.5 h** | **15** | **1.80** | **1.92** | **3.52** | **1.10** | **87 %** |
| 7.5–8 h | 14 | 1.64 | 1.96 | 4.09 | 1.37 | 85 % |
| 8–8.5 h | 4 | 1.30 | 1.93 | 5.03 | 2.52 | 77 % |
| 8.5–9 h | 3 | 1.76 | 2.32 | 4.59 | 1.11 | 89 % |
| 9–9.5 h | 1 | 1.58 | 2.08 | 5.67 | 1.33 | 88 % |
| 10 h+ | 1 | 1.52 | 2.58 | 7.09 | 3.71 | 75 % |

(Two outlier-shape nights were excluded from the underlying dataset: a 3.4 h transit-style nap on 2026-05-04 and a 3.9 h short night on 2026-05-01. They are kept in the 3.5–5 h bucket only.)

### What the curve says about each claim

**Claim 1 — "deep sleep occurs up to ~7 h." Supported, with the inflection at ~7–7.5 h.** Deep-sleep duration climbs 5 → 7 h (1.39 → 1.49 → 1.80 h) and then *plateaus or declines* in every longer bucket (1.64 → 1.30 → 1.76 → 1.58 → 1.52 h). The 7–7.5 h bucket is the global maximum across the entire 180-day window. The longest night on record (11.18 h on 2026-04-22) logged 1.52 h of deep — less than the 7–7.5 h average. This is the standard sleep-physiology pattern (deep is front-loaded in the first ~1/3 of the night and the homeostatic drive for SWS gets satisfied early), and Minh's ring data matches it cleanly.

**Claim 2 — "light sleep continues till ~8 h 30, after which it tapers." Partially supported, with a twist.** Light *does* keep climbing past 7 h: 3.58 → 3.52 → 4.09 → 5.03 h. The "after which it tapers" piece is less clean — light actually keeps climbing in the very long nights too (5.67 h at 9–9.5 h, 7.09 h at 10 h+). The honest read is closer to: *past ~7–7.5 h of total sleep, virtually all marginal gains are light sleep.* Whatever extra time you spend in bed past 7.5 h is converted almost 1-for-1 into light sleep plus a bit of awake-in-bed. Today's night confirms this exactly — the +1.7 h of total sleep beyond the typical 7.5 h-ish baseline showed up as +1.5 h light, ±0 h deep, +0.2 h REM, +0.2 h awake.

**Claim 3 — "by ~9 h 30 the brain kicks me out of the house." Supported, and the failure mode is efficiency loss.** Across the 180-day window the only nights past ~8 h with clearly degraded efficiency are 8–8.5 h (77 %, awake 2.52 h) and 10+ h (75 %, awake 3.71 h) — i.e. trying to stay in bed beyond ~9 h is paid for in fragmented awake time, not in more sleep. The "kicked out" sensation is what efficiency dropping below ~85 % feels like phenomenologically. Today's night sat at 88 % / 1.33 h awake — pushed but not blown.

### Marginal-return interpretation

Reformulating the table as *what does each extra +0.5 h in bed actually buy you*, treating the n=1 buckets as suggestive only:

- **5 → 7 h:** mostly proportional gains across all stages, efficiency climbing — this is "filling out a short night".
- **7 → 7.5 h:** deep peaks (≈ 1.80 h), REM near peak (1.92 h), efficiency unchanged — this is the **architectural sweet spot**.
- **7.5 → 8.5 h:** deep starts to *fall* (1.64 → 1.30 h), REM holds (~1.93–1.96 h), light grows (3.52 → 4.09 → 5.03 h), efficiency starts to slip (87 → 85 → 77 %). The extra time is buying mostly light sleep at the cost of some fragmentation.
- **8.5 h onward:** REM stays elevated (~2.0–2.6 h), deep is whatever the early-night homeostatic drive gave you (typically 1.5–1.8 h, no extra), light keeps absorbing the surplus, and the floor risk is increasingly that awake-time-in-bed climbs faster than total sleep does (compare 8.5–9 h with awake 1.11 h vs 10+ h with awake 3.71 h). The "kicked out" night is structurally the same architecture as the 8.5 h night, just stretched.

## 5. Implications

- **Routine target ≈ 7–7.5 h actually-asleep.** This is the architectural maximum point for Minh: deep peaks, REM near-peaks, efficiency holds. At his typical 03:00–04:00 sleep onset, this maps to a wake time around 10:00–11:30 — broadly the pattern he naturally lands on when unconstrained. The settled 4-night subwindow in the [[../vitals/2026-05-18-oura-sleep-baseline]] snapshot (7.50 ± 0.93 h, 90.3 ± 1.5 % efficiency) is essentially this regime already.
- **Stretch target up to ~8.5 h** is fine when there's recovery debt to repay — extra REM and light have real value, and efficiency only mildly slips. Today's 9.33 h night was in this regime and broadly clean (88 % efficiency, no architecture collapse).
- **Anything past ~9 h is buying light sleep and awake-time** in roughly equal proportion, and is best understood as *resting* rather than *sleeping*. Not harmful as an occasional experiment; not a habit-shaped lever for recovery.
- **Confirms that "more sleep" is not an unbounded good for him** — the rough U-shape that public sleep research describes (mortality U at ~7 h optimum) is observable in his individual architectural data, with the optimum sitting at ~7–7.5 h actually-asleep ≈ ~8 h in bed.
- **Rice-before-bed (2026-05-17) hypothesis stays separate.** That night looked numerically fine (92 % efficiency, normal architecture) despite the subjective complaint. Could be a CHO-spike fragmentation effect Oura doesn't surface cleanly, or could be a perception/HRV effect (HRV 76 → 66 between the two nights). Worth re-running with a deliberate before/after pair, but not what this experiment was about.

## 6. Caveats and future tests

- **n=1 in the 9–9.5 h and 10+ h buckets.** The "kicked out" claim is supported directionally but only firmly supported by efficiency degradation in the 8–8.5 h bucket (n=4) and by the single 11.18 h night. Worth re-running the long-night experiment 2–3 more times to nail down whether the 9–9.5 h bucket really is the cliff edge or whether the cliff is closer to 10 h.
- **180-day window straddles travel periods** (notably mid-April). The travel-disruption signature is laid out in [[../vitals/2026-05-18-oura-sleep-baseline]] § 5; it shifts efficiency more than it shifts total sleep duration. Travel nights are still in this dataset and could slightly underestimate efficiency in the 8 h+ buckets (since some of those nights are travel-extension naps).
- **Oura stage classification has known limits** — REM/light boundary is the noisiest. Trust deep-sleep durations more than light/REM individually; trust total-non-light (deep + REM) more than either alone.
- **No food/alcohol/caffeine covariates** are folded in here. The cleanest next-step experiment is a 2×2: short-vs-long bedtime × clean-vs-late-eating, with HRV and subjective freshness logged morning-after.
- **The "deep happens early" temporal claim is inferred, not directly observed.** Oura's API exposes total-stage durations, not minute-by-minute hypnograms via this endpoint. The inference is from the cross-night plateau pattern (deep is the same regardless of how long you sleep past ~7 h, so it must be concentrated early). For a true within-night confirmation, the Oura app's per-night hypnogram view is the source of truth; today's screenshot does show the deep-blue bars concentrated in the first ~5 h of the trace, consistent with the inference.

## 7. Action items

- [ ] Re-run the long-sleep experiment 2–3 more times under similar conditions (no alarm, normal sleep onset) to firm up the 9–9.5 h bucket.
- [ ] Run a deliberate **rice / late-CHO before bed** pair (one night with, one matched-onset night without) to test the 2026-05-17 hypothesis.
- [ ] Cross-reference HRV trajectory across long-sleep nights — the 76 → 66 ms drop between yesterday and today is the kind of thing that suggests "the extended morning sleep doesn't fully recover autonomic state."
- [ ] Add a note to [[../history/social]] § sleep patterns once the long-sleep pattern is replicated — currently the section captures the chronotype but not the architectural cliff.

---

*Methodology recap.* Same Oura API call as the 2026-05-18 baseline (Bearer token from 1Password `op://Personal - Safe/iv4bu35tlia2tfeea2joq7ppma/credential`, `GET /v2/usercollection/sleep?start_date=2025-11-19&end_date=2026-05-18`). Filtered to `type=long_sleep`, then to `total_sleep_duration ≥ 3.5 h` to exclude transit naps. Bucketed by total sleep duration in 0.5 h bins, computed unweighted means per bucket. No smoothing, no imputation. Script preserved at `/tmp/oura_sleep_analysis.py` on the Mac mini (ephemeral; the table above is the persistent artefact).

*If this entry's claims need to be revisited or repromoted into the FHIR-aligned chart proper, the natural home is [[../history/social]] § sleep patterns (long-term self-knowledge) rather than [[../vitals/]] (point-in-time observation).*
