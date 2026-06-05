# Profile

*The patient one-pager. FHIR `Patient` resource analogue: demographics, anthropometrics, lifestyle constraints. Designed so a specialist meeting Minh for the first time can read this and have the baseline they would otherwise spend a 30-minute intake gathering.*

*Last updated: 2026-05-18.*

## Demographics

Minh Nguyen is a 26-year-old Vietnamese male, born 28 December 1999. He is right-handed and currently based in Singapore as of May 2026 (residence: Gem Residences, having moved indoors from the prior travel-heavy period). His preferred written name is Minh; legal documents carry "Nguyen Nhat Minh". Singapore I/C `S99746591` is on file for clinical records.

## Anthropometrics

Height is 177 cm (5'10"). Current weight is approximately 67 kg (147.8 lbs) as of the last measurement on 2026-03-12, giving a BMI of 21.4. This represents an unintentional drop from a previous 75 kg baseline (the figure carried in older documents), driven by reduced eating and reduced exercise during a chaotic travel period over the prior year. He is currently re-entering a building phase with home-gym weightlifting and a deliberate protein focus, so weight is expected to drift back upward.

### Weight log

*Append new measurements here. When this log grows beyond a handful of entries, promote to `vitals/body-stats.md` per the vitals convention.*

| Date | Weight (kg) | Weight (lbs) | Notes |
|---|---|---|---|
| 2026-03-12 | 67.0 | 147.8 | Latest measurement; down from 75 kg baseline (unintentional, travel-disrupted period). |

## Vital signs (baseline)

Resting heart rate and HRV are tracked continuously via Oura Ring and are summarised in `vitals/`. Blood pressure has *never been formally measured at rest* and is flagged in the [[problems]] pending-action list as a useful baseline to acquire (particularly relevant given maternal grandfather's stroke history). The last clinical assessment of vital signs occurred during the 2024-10-16 Innoquest general screen, but BP was not part of that panel.

## Blood type

ABO group A, Rh(D) positive (A+). Confirmed by Innoquest blood grouping panel on 2024-10-16. See `labs/2024-10-16-innoquest-gs1613.md`.

## Cognitive baseline

WAIS-IV administered at age 16 (Singapore, Drs. Tan Loy Yee Sherman + Dr Roger Ho's clinic context) gave FSIQ 131 (Very Superior, 98th percentile) with the following profile-shape: VCI 145 (99.9th percentile), PRI 127 (96th percentile), WMI 114 (82nd percentile), and PSI 105 (63rd percentile). The clinically meaningful feature is the 30–40-point gap between verbal-conceptual processing at the ceiling and the working-memory / processing-speed scores, which is the architectural correlate of the executive-function bottleneck that Concerta is treating. Full report archived at `ehoy-data/raw/health/Nguyen Nhat Minh WAIS TOVA CONNERS Report.pdf`.

## Dietary pattern

Omnivore with low and irregular vegetable intake, taken on irregular family-meal timing. Baseline assumption is no fish, which is why fish-oil supplementation runs at the full ~2 g EPA+DHA target. No alcohol, no tobacco, no vaping, no caffeine. The absence of caffeine is intentional context for the stimulant stack — Concerta and Vyvanse are the only sources of stimulation, so any L-theanine recommendations are calibrated against that single source rather than the typical coffee-co-administration profile.

## Sleep window (current baseline)

Settled at roughly 4am–11am over the most recent two-week window (post-travel). Total duration runs 7–7.5 hours typical; sleep architecture once asleep is consistently in the 70–95 range across Oura's deep/REM/efficiency/restfulness contributors. The bottleneck is *timing regularity*, not depth: Oura's `timing` contributor flags about 69% of nights as irregular bedtime (median score 15/100). See `vitals/2026-05-18-oura-sleep-baseline.md` for the detailed snapshot.

Functional consequence (as of early 2025 calibration): ~7h15 of sleep is functional ~80% of focused-day; <7h is sleepy-default; 7h–7.5h is roughly 50/50 for a 30%-sleepy day; 8h is always safe. Bias toward 8h; the 7–8h band is coin-flip net-positive.

## Exercise pattern

Target is gym three times per week with home-gym setup. Currently ramping back up after the travel-disrupted period. No running, swimming, or cycling currently sustained — these have historically been dropped during travel and not re-added.

## Substance history

Alcohol: never, by preference (taste). Tobacco / vaping: never, by preference. Cannabis: tried, not preferred. Psilocybin: two high-dose sessions (June 2025 in SF, March 2026 in Oregon), both ego-dissolution territory of roughly 12-hour duration with no atypical adverse effects. Caffeine: none current. Stimulants: prescribed (see [[medications]]).

## Sexual / reproductive history

Sexually inactive for approximately the last four years as of 2026-05-18. Last STI screen via the Innoquest GS1613 panel (2024-10-16) covered HIV, syphilis, and Hepatitis B/C serology — all non-reactive. No reproductive concerns currently being managed.

## Identifiers and contacts

- Singapore I/C: `S99746591`
- Primary contact email (clinical correspondence): `minh1228@gmail.com`
- Work email: `minh@hud.so`
- Current residence: Gem Residences, Singapore (post May 1, 2026)

## Cross-references

- [[problems]] — active problem list
- [[medications]] — current Rx
- [[supplements]] — OTC / nutraceutical stack
- [[history/medical]] · [[history/family]] · [[history/social]]
- [[labs/README]] — diagnostic results
- [[vitals/README]] — wearable + measured observations
- [[genomics/README]] — Nucleus Genomics + sequencing.com aggregation
- [[goals]] — care plan / optimisation priorities
