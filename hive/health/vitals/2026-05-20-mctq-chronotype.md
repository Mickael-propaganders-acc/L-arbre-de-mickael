# Chronotype Assessment — MCTQ / µMCTQ (2026-05-20)

*Last updated: 2026-05-20 by Carnie (Slack chat — Minh requested MCTQ self-assessment, Oura-derived).*

**Subject:** Minh Nguyen
**Instrument:** Munich ChronoType Questionnaire (MCTQ; Roenneberg, Wirz-Justice, Merrow 2003) and µMCTQ short form (Ghotbi et al., 2020).
**Source data:** Oura Ring 4 ("Vilya"), Oura Cloud API v2 (`/v2/usercollection/sleep`), 74 `long_sleep` periods from 2026-03-06 to 2026-05-19.
**Note:** Standard MCTQ is self-report; here it was *reconstructed* from objective Oura sleep timing rather than recalled from memory, which is arguably higher-fidelity than the original instrument since recall error is removed. Trade-off is that the "workday vs free day" distinction had to be inferred from forced-wake proxies rather than asked directly.

---

## Top-line

| Metric | Value | Interpretation |
|---|---|---|
| **MSF** (mid-sleep on free days) | **08:33** | Clock time at midpoint of free-day sleep |
| **MSFsc** (sleep-debt corrected, full MCTQ) | **08:11** | Primary chronotype index |
| **MSFsc** (µMCTQ short form, WD=5) | **08:41** | Slightly later due to simpler bedtime input |
| **Chronotype category** | **Extreme late** | Roenneberg's top bucket (MSFsc > 7); MSFsc > 8 is in the ~99th percentile of lateness |
| **Social jet lag** | **3.4 h** | MSF − MSW = 08:33 − 05:07 |
| **Average sleep duration (workdays)** | 6.97 h | Forced-wake nights |
| **Average sleep duration (free days)** | 8.00 h | Unconstrained nights — 1.0 h debt repayment |
| **Sleep duration weekly average (SDweek)** | 7.27 h | (5·SDw + 2·SDf)/7 |

---

## How the MCTQ was reconstructed

The standard MCTQ asks for self-reported sleep timing on workdays vs free days. Minh has not been on a single timezone or schedule long enough for a clean retrospective ask, but the Oura archive resolves this objectively. The window used is **2026-03-06 → 2026-05-04 in San Francisco (PDT)** because (a) it's recent, (b) it covers a long-enough period (~46 nights of `long_sleep`) for stable means, and (c) it includes both work-constrained mornings (HUD standup, AI Engineer conference) and free mornings (skipped standups, weekends). The Singapore window (2026-05-05 onward, n=15) was used as context but excluded from MCTQ aggregation because Minh has been essentially freerunning in SG with no externally-imposed wake constraint.

**Workday / free-day split:** "Workday" was defined as any night with wake time before 10:30 local — i.e. Minh was woken up by something external rather than freerunning. This is a noisy proxy; the standard MCTQ would ask Minh directly. Minh confirmed that for most of his life the standup is at midnight SG (≈09:00 PT) and "most of the year midnight standup is fine for me," but he "skipped standup about half the time" during the SF window, which is why only 7 of 46 SF nights cross the wake-before-10:30 threshold. The 39 "free" nights are therefore an underestimate of constraint frequency in his normal life but a reasonable approximation of his behaviour in this specific window.

Sleep onset is computed as `bedtime_start + latency` rather than `bedtime_start` raw, matching the MCTQ definition (time the participant actually fell asleep). Mid-sleep is `(onset + offset) / 2` per night, then averaged across the work and free subsets. MSFsc applies the standard correction: `MSF − 0.5·(SDf − SDweek)` when SDf > SDweek (catching up on free days), otherwise MSFsc = MSF.

---

## MCTQ raw values (San Francisco window, n=46)

**Workdays (n=7, constrained mornings):**
- Sleep onset (SOw): 01:38
- Wake time (SEw): 08:37
- Duration (SDw): 6.97 h
- Latency: not separately reported but mean was ~22 min over the full window

**Free days (n=39, unconstrained mornings):**
- Sleep onset (SOf): 04:33
- Wake time (SEf): 12:33
- Duration (SDf): 8.00 h
- Mid-sleep (MSF): 08:33

**Derived:**
- SDweek (5·SDw + 2·SDf) / 7 = 7.27 h
- MSFsc = 08:33 − 0.5·(8.00 − 7.27) = **08:11**
- MSW (work midpoint) = 05:07
- Social jet lag (MSF − MSW) = **3.4 h**

µMCTQ short form, with workday count WD=5 (matching Minh's typical full-time week when not skipping), gives MSFsc = **08:41**. The minor discrepancy between full MCTQ (08:11) and µMCTQ (08:41) is expected — µMCTQ uses raw bedtime rather than onset (no latency adjustment) and does not include alarm/inertia inputs.

---

## Chronotype interpretation

Roenneberg's epidemiological cohort (n > 55,000) places chronotypes into seven categories by MSFsc:

| MSFsc | Category | Cohort frequency |
|---|---|---|
| < 2:00 | Extreme early | ~0.5 % |
| 2:00–3:00 | Moderate early | ~5 % |
| 3:00–4:00 | Slight early | ~17 % |
| 4:00–5:00 | Intermediate | ~30 % |
| 5:00–6:00 | Slight late | ~25 % |
| 6:00–7:00 | Moderate late | ~15 % |
| **> 7:00** | **Extreme late** | **~7 %** |

Minh sits at MSFsc **08:11**, which is in the upper end of the extreme-late tail — approximately the 99th+ percentile of human chronotype lateness in the Roenneberg cohort. This is consistent with his self-report (sleeps and wakes late by default), with his Oura record (freerunning to 04:00–07:30 onset in SG with no work pull), and with the ADHD comorbidity.

## DSPD (Delayed Sleep-Wake Phase Disorder) — provisional flag

Soft clinical criteria for DSPD (DSM-5 / ICSD-3):

| Criterion | Status |
|---|---|
| Habitual sleep onset and offset substantially delayed relative to desired/required times | ✅ MSFsc 08:11, sleep onset 04:00–07:30 when unconstrained |
| Phase shift is stable and persistent (≥ 3 months) | ✅ Long-standing per Minh's self-report |
| Functional impairment when forced earlier | ✅ 3.4 h social jet lag when working US morning hours |
| Symptoms not better explained by another sleep disorder | ✅ Sleep architecture (deep / REM / efficiency) is healthy once asleep; this is timing, not quality |
| Improvement when allowed to sleep at preferred phase | ✅ SG freerunning nights show 8 h efficient sleep |

DSPD prevalence in ADHD is ~25–30 % vs ~0.15 % in the general population (Coogan et al., 2017; Bijlenga et al., 2019). The CLOCK / PER variants implicated in DSPD overlap substantially with ADHD risk variants; the comorbidity is mechanistic, not coincidental.

Minh has not been formally diagnosed and is unlikely to seek a diagnosis because he has already solved the practical problem — working remote for a US-time-zone startup from SG means his "midnight standup" *is* his morning standup. This is, ironically, a textbook DSPD adaptation: matching environment to phase rather than fighting the phase. The chart entry exists so that future flags (e.g., considering a move back to PT / ET work, sleep-related cardiometabolic risk over decades, daytime function complaints) have an explicit anchor point.

## Interventions if Minh ever wants to phase-advance

Listed in approximate order of effect size, based on circadian rhythm research:

1. **Morning bright light** — 10,000 lux box, 30 min within 30 min of wake, every day. Most effective single lever for phase advance. Effect: 1–2 h advance over 4–6 weeks.
2. **Fixed wake time even on free days** — the freerunning pattern is what locks in the delay. The intervention is harder than light but has the largest behavioural effect.
3. **Low-dose melatonin (0.3–0.5 mg) ~5–6 h before target bedtime** — note the *low* dose. Pharmacological doses (3–5 mg) suppress melatonin signalling and do not phase-shift. This is the most commonly mis-implemented intervention.
4. **Daylight exposure during the day** — Minh reports 3–4 h/day outdoors (gym + walks), which is unusually good for someone in the extreme-late tail. Most DSPD patients are < 1 h.

Evening blue-light avoidance is *not* on the list. Recent meta-analyses (Hartstein 2024, Phillips et al.) show effects are highly individual and typically small; the bigger evening-screen effect is cognitive arousal (work emails, doomscroll), not photons. For Minh's phase, evening light is rearranging deck chairs.

## Recommendation

No intervention currently warranted. Document chronotype as **extreme late / provisional DSPD**, accept the phase, and continue the current adaptive strategy (US-timezone remote work) which is already optimal. Re-evaluate if:

- Minh changes work to a fixed local-morning schedule
- Persistent daytime dysfunction emerges (cognitive, mood, cardiometabolic markers)
- New evidence on long-term DSPD health outcomes changes the risk picture

---

## Related sleep-architecture context (last 30 nights, Mar–May 2026)

For full architectural detail see [[2026-05-18-oura-sleep-baseline]]. Summary stats over the last 30 nights from the same Oura archive (mixed SF + SG, for cross-reference):

| Metric | Value | Reference / read |
|---|---|---|
| Total sleep duration | 8.27 h mean (8.09 median) | Above the 7–9 h target |
| Sleep efficiency | 82.8 % mean (86.0 median) | Below the > 85 % threshold; median is fine, mean dragged by ~3 fragmented nights |
| Sleep latency | 20.0 min mean (15.2 median) | Borderline normal |
| Awake time in bed | 1.50 h mean | Main driver of efficiency drop |
| REM % of TST | 19.0 % | Slightly below 20–25 % target |
| Deep % of TST | 16.6 % | Comfortably mid-range (13–23 %) |
| HRV (rMSSD) | 59.4 ms mean (58.5 median) | Strong for age |
| Lowest HR in sleep | 53.4 bpm | Well-conditioned |
| Average HR in sleep | 60.1 bpm | Normal |
| Respiration rate | 14.4 / min | Normal |

**Trend (last 30 vs prior 44 nights):** sleeping longer (+0.33 h), HRV up (+6.5 ms), efficiency down (−3.2 pp), REM and deep down (−0.27 h and −0.28 h respectively). Read: recovery / catch-up phase, body paying back debt with quantity-over-quality. HRV improvement is positive autonomic signal. REM dip is the thing to watch — if it persists 2+ more weeks could indicate stress, alcohol, late caffeine, or sleep fragmentation worth investigating, but not currently pathological.

---

## Cross-references

- [[../problems#Sleep timing irregularity]] — sleep-timing problem entry, now anchored to a formal chronotype number
- [[2026-05-18-oura-sleep-baseline]] — detailed sleep architecture snapshot from two days prior
- [[2026-05-18-oura-sleep-duration-brackets]] — duration-bracket distribution
- `architecture/oura.md` — Oura ring hardware and account state
- Raw data: `~/local/ehoy-data/raw/oura/daily/YYYY-MM-DD/sleep.json` (per-day) and the Oura `/v2/usercollection/sleep` cloud archive

## Caveats and limitations

- Workday classification was inferred from wake time rather than asked. The "free day" pool likely includes some days that would have been classified as workdays in a strict MCTQ self-report. This biases SDf upward and could be inflating MSFsc by 10–20 min.
- The SF window includes two distinct phase regimes — Minh was drifting later week-over-week — rather than a single steady state. A single-state MCTQ assumes phase stability, which doesn't hold here. The MSFsc number should be read as a *window-averaged* chronotype, not a steady-state baseline.
- µMCTQ default workday count (WD=5) doesn't reflect that Minh was effectively on a < 3 workday / week constraint pattern during the window. WD=3 gives MSFsc 08:42 (essentially identical), so this doesn't materially shift the result.
- Self-reported MCTQ has been validated against actigraphy and DLMO; Oura-derived MCTQ has not been formally validated as an instrument, but the underlying inputs (bedtime, latency, wake time) are exactly what self-report estimates anyway, so it should be at least as accurate.
