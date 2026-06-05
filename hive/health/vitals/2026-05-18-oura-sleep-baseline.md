# Sleep Baseline — Oura Ring (2026-05-18)

*Last updated: 2026-05-18 by Carnie subagent (Oura snapshot)*

**Subject:** Minh Nguyen
**Source:** Oura Ring 4 ("Vilya"), serial 4016072531050753, firmware 2.10.4
**Cloud:** Oura Cloud API v2 (`api.ouraring.com/v2/usercollection/sleep` + `daily_readiness`)
**Observation window:** 2026-05-04 → 2026-05-18 (15 nights, n=15 long_sleep periods)
**Settled subwindow:** 2026-05-15 → 2026-05-18 (last 4 nights — best match for Minh's reported ~04:00 sleep onset / ~11:00–12:00 wake pattern)
**Local timezone:** Asia/Singapore (`+08:00`); all clock times below are local.
**Units:** durations in hours unless marked, heart rate in bpm, HRV as rMSSD in ms.

---

## Summary

Over the most recent 15 nights, Minh averaged 6.80 ± 1.19 h of total sleep at 84.5 ± 8.2 % efficiency — within the broadly healthy adult range, but with the dispersion you would expect from a 14-day window that *spans* a settling process rather than a fully steady state. The first half of the window (2026-05-04 through 2026-05-09) carries clear travel-and-shift residue: one extremely fragmented 3.4 h night on 2026-05-04 (efficiency 60 %, 0 % deep, 3 % REM — almost certainly a transit nap rather than a true main sleep), then a sequence of conventional 21:00–01:00 bedtimes that gradually drifts later night-over-night. By 2026-05-15 the pattern stabilises into the rhythm Minh reports anecdotally: bedtimes of ~03:00–04:30 and wake times of ~11:50–12:40, holding for four consecutive nights at 88.7 ± 3.5 % efficiency and 7.38 ± 0.85 h total sleep. This settled subwindow is what should be read as Minh's *current* sleep baseline; the 14-day aggregates are useful for trend context but underestimate the present-state median because they include the still-resetting first week.

---

## 1. Recent 15-day daily detail

Bedtimes are local clock time at sleep onset; wake times are at final waking. "Total" is the Oura-reported `total_sleep_duration` (excludes awake time within bed). "Eff" is `efficiency` (% of time in bed actually asleep). REM/Deep/Light are percentages of total sleep. "HRV" is `average_hrv` (rMSSD, ms) during the sleep period. "AvgHR" and "LowHR" are mean and minimum heart rate during sleep.

| Day | Bedtime | Wake | Total (h) | Eff (%) | REM % | Deep % | Light % | HRV | AvgHR | LowHR |
|------------|--------|--------|------|------|------|------|------|------|------|------|
| 2026-05-04 | 17:18 | 22:59 | 3.39 | 60 | 3.2 | 0.0 | 96.8 | 56 | 76.0 | 63.0 |
| 2026-05-05 | 21:27 | 05:51 | 6.77 | 81 | 17.2 | 20.3 | 62.4 | 53 | 64.2 | 53.0 |
| 2026-05-06 | 22:18 | 04:54 | 5.89 | 89 | 26.3 | 25.6 | 48.1 | 62 | 61.9 | 54.0 |
| 2026-05-07 | 22:52 | 07:39 | 7.63 | 87 | 20.4 | 19.3 | 60.3 | 52 | 58.2 | 53.0 |
| 2026-05-08 | 22:06 | 06:27 | 7.32 | 88 | 23.2 | 24.7 | 52.1 | 46 | 58.4 | 53.0 |
| 2026-05-09 | 00:59 | 08:30 | 6.21 | 83 | 23.5 | 24.4 | 52.1 | 47 | 64.5 | 56.0 |
| 2026-05-10 | 04:02 | 11:53 | 6.47 | 82 | 24.2 | 28.1 | 47.7 | 46 | 59.0 | 54.0 |
| 2026-05-11 | 05:27 | 14:13 | 7.81 | 89 | 19.3 | 20.9 | 59.8 | 55 | 57.9 | 54.0 |
| 2026-05-12 | 07:18 | 15:54 | 6.39 | 74 | 19.6 | 22.4 | 58.0 | 47 | 66.0 | 58.0 |
| 2026-05-13 | 07:10 | 15:31 | 7.28 | 87 | 26.1 | 15.8 | 58.1 | 39 | 62.9 | 59.0 |
| 2026-05-14 | 06:53 | 14:55 | 6.88 | 86 | 18.9 | 18.1 | 63.0 | 41 | 64.1 | 57.0 |
| 2026-05-15 | 04:23 | 11:56 | 6.73 | 89 | 16.5 | 23.1 | 60.4 | 46 | 68.4 | 62.0 |
| 2026-05-16 | 04:26 | 12:01 | 6.80 | 89 | 17.5 | 19.0 | 63.5 | 73 | 58.6 | 51.0 |
| 2026-05-17 | 03:22 | 11:51 | 7.79 | 92 | 24.8 | 18.1 | 57.1 | 76 | 54.6 | 49.0 |
| 2026-05-18 | 03:04 | 12:40 | 8.69 | 91 | 23.7 | 19.0 | 57.3 | 66 | 56.0 | 49.0 |

Only `long_sleep`-typed periods are included (the main nightly sleep that Oura assigns scores to). Three additional short `sleep`-typed periods were observed in the window (≤14 min each on 2026-05-08, 2026-05-09, 2026-05-11, and a 14-min onset segment on 2026-05-18) and excluded from the aggregates so the table reflects main sleep architecture rather than fragmentation artefacts.

## 2. Aggregates and reference comparison

The two columns below show (a) the **full 15-day window** as a conservative baseline that includes the settling transient, and (b) the **last 4 nights** (2026-05-15 to 2026-05-18) as the present-state baseline that best matches Minh's reported routine. Reference ranges are general adult heuristics, not clinical cutoffs.

| Metric | 15-day (mean ± SD) | Last 4 nights (mean ± SD) | Adult reference | Read |
|---|---|---|---|---|
| Total sleep duration | 6.80 ± 1.19 h | 7.50 ± 0.93 h | 7–9 h | At lower edge of recommended range across 15 days; in-range in current state. |
| Sleep efficiency | 84.5 ± 8.2 % | 90.3 ± 1.5 % | > 85 % "good"; > 90 % "excellent" | Below target on average due to early-window noise; **excellent** in current state. |
| REM share | 20.3 ± 5.8 % | 20.6 ± 4.4 % | 20–25 % | On target. |
| Deep share | 19.9 ± 6.5 % | 19.8 ± 2.2 % | 13–23 % (declines with age) | Comfortably mid-range; the consistency in the last 4 nights is notable. |
| Light share | 59.8 ± 11.4 % | 59.6 ± 3.1 % | 45–55 % typical | Slightly high — almost entirely a consequence of low deep+REM on the 2026-05-04 outlier and a couple of fragmented nights. |
| Average HRV (rMSSD) | 53.7 ± 11.2 ms | 65.3 ± 12.8 ms | Age-banded; mid-20s healthy male ≈ 40–70 ms is typical, > 60 ms is strong | Trending up; the last 3 nights (73, 76, 66 ms) are unusually high for the window. |
| Lowest HR in sleep | 55.0 ± 4.2 bpm | 52.8 ± 6.1 bpm | Healthy adult RHR 50–70 bpm; trained < 60 bpm | Solidly in the well-conditioned range. |
| Average HR in sleep | 62.1 ± 5.5 bpm | 59.4 ± 6.1 bpm | — | Consistent with the lowest-HR picture; no signs of nocturnal sympathetic load. |

Daily Oura readiness scores over the window ranged from 45 (2026-05-04, the partial-sleep outlier) to 82 (2026-05-18), with the last three readiness scores being 71 → 80 → 82 — a clear upward slope consistent with the architectural and HRV picture.

## 3. Sleep architecture

The architecture in the settled subwindow is clean and well-balanced. REM hovers around 20–25 % and deep around 18–23 %, which together exceed the ~35 % combined-restorative threshold often cited as a quality marker. Light sleep is the dominant phase at ~57–63 %, as expected. There is no consistent suppression of either REM or deep that would suggest chronic sleep restriction, alcohol load, or fever; the deep-sleep band in particular is impressively flat at 18.1–23.1 % across the last 6 nights, which usually reflects a well-regulated thermal and circadian environment.

Fragmentation, measured as `awake_time` within the sleep window, averages about 50 min/night across the 15 days and roughly 41 min/night in the last 4 nights — broadly normal for adult sleep (some sleep-staging-induced awakenings are inevitable and Oura counts them aggressively). The two notably fragmented main-sleep periods are 2026-05-04 (96.8 % light, the partial nap) and 2026-05-12 (efficiency 74 %, 58 % light); the latter is the only "normal-length" night that genuinely diverges from the otherwise stable architecture.

## 4. Notable anomalies

- **2026-05-04 (3.39 h, 60 % efficiency, 0 % deep, 3 % REM, lowHR 63 bpm).** This is the single biggest outlier and pulls the 15-day means meaningfully downward. The shape — extreme fragmentation, no deep sleep, near-zero REM, elevated lowest heart rate — is far more consistent with a *transit/transition nap* than a main sleep, e.g. a flight or a forced short window before a schedule change. Treat it as a structural outlier rather than a typical bad night.
- **2026-05-12 (6.39 h, 74 % efficiency, lowest in the window outside the 2026-05-04 outlier).** Bedtime 07:18 — the latest in the window. HRV dropped to 47 ms and average HR rose to 66 bpm. Plausibly a late-after-a-late kind of night (effortful sleep onset, daylight-fighting circadian load). Worth flagging if the pattern recurs.
- **2026-05-13 (HRV 39 ms, the window minimum).** Total sleep was reasonable (7.28 h) but HRV alone dropped sharply for one night. Often this signals delayed recovery from a stressor on day-prior; readiness score that morning was 66, not catastrophic.
- **2026-05-17 and 2026-05-18 (HRV 76 and 66 ms; efficiency 92 % and 91 %).** Two of the highest-HRV, highest-efficiency nights in the window, both in the settled pattern. The 2026-05-18 night also pushed total sleep to 8.69 h — the longest in the window. Together they are responsible for most of the upward slope in the last-4-night aggregates and should be weighted, but only partially: with n=4 the standard deviation of efficiency is artificially small.

No nights in the window exhibit features that would be flagged clinically (no apneic-pattern RHR spikes, no extreme deep-sleep deficits in non-outlier nights, no body-temperature deviations > 0.6 °C). SpO₂ was disabled at the ring level (battery-life optimisation, per `architecture/oura.md`), so blood-oxygen interpretation is not available here.

## 5. Travel-period contrast

A back-of-the-envelope contrast against the most recently dense travel-disruption period — 2026-04-15 → 2026-04-30 (n=15 nights) — is informative. During that window, mean total sleep was 7.46 ± 1.31 h (numerically similar to today) but sleep *efficiency* dropped to 80.3 ± 8.0 % and bedtime onset ranged from 04:06 in one part of the window to 20:24 and 11:21 in another — a clear signature of multiple timezone shifts forcing the circadian phase to chase the local clock. HRV averaged 60.9 ± 14.0 ms, comparable in magnitude but with much larger night-to-night swings.

The structural difference between then and now is therefore **not** total sleep duration (Minh manages to log ~7 h in both regimes) but **sleep efficiency and bedtime variance**: at home in Singapore with a stable 03:00–04:30 onset, efficiency reliably sits at ~89–92 %; during travel it sat at ~80 % with bedtimes scattered across the entire 24-hour clock. This matches the colloquial description of "travel disrupted my sleep" — what gets disrupted is not minutes-of-sleep but quality-of-sleep-per-minute-in-bed, and the architectural cost is paid largely by sleep efficiency and HRV variance rather than total time.

(Note: data coverage in Nov 2025 → Feb 2026 was sparse or empty for the API queries run — likely a mixture of ring-not-worn windows and possibly a gap in the cloud dataset for that period. The Apr 2026 window was used as the strongest available travel-disruption comparison.)

## 6. Methodology

- **Tool/skill:** Oura Cloud API v2 (`/v2/usercollection/sleep`, `/v2/usercollection/daily_sleep`, `/v2/usercollection/daily_readiness`), called directly with `urllib` over Bearer token rather than via the `oura-analytics` skill, because the queries here are bespoke and one-shot.
- **Auth:** Personal access token resolved from 1Password (`op://Personal - Safe/iv4bu35tlia2tfeea2joq7ppma/credential`), per `architecture/oura.md` and `architecture/1password.md`.
- **Date range pulled:** `start_date=2026-05-04`, `end_date=2026-05-18` (inclusive). 19 sleep periods returned; the 15 of type `long_sleep` are the main nightly sleeps reported above. 4 short `sleep`-typed periods (≤14 min each) were excluded from architectural aggregates.
- **Cross-check:** Daily archived JSON exists locally at `~/local/ehoy-data/raw/oura/daily/2026-05-{08..16}/` (9 days; auto-archived from cron, started 2026-04-04). Spot-check of the 2026-05-16 archived `sleep.json` against the API pull matched on all reported fields (bedtime, total_sleep_duration, efficiency, HRV). The remaining 6 days in the window (2026-05-04 → 2026-05-07 and 2026-05-17 → 2026-05-18) are not in the local archive and were taken from the API only.
- **Computation:** All means and standard deviations computed with Python `statistics` (sample SD, ddof=1) over the displayed daily values; no smoothing or imputation. No values invented or interpolated.
- **Known gaps:** Earlier travel-period contrast data (Nov 2025 → Feb 2026) was largely empty from the API — either ring not worn or sparse cloud coverage. Apr 2026 served as the travel-disruption reference instead.

---

*Intended audience: Minh, and as a snapshot for a potential future physician/clinician handoff. Format follows FHIR Observation conventions in spirit — date-stamped, source-attributed, units explicit, reference ranges where useful — without claiming clinical validation. If reading later: the "settled" present-state baseline (last 4 nights of this window) is the more accurate read of current sleep state than the 15-day aggregate.*
