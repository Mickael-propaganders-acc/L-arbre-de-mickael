# Vitals

*FHIR `Observation` (category: vital-signs / activity) analogue. Wearable-derived and continuously-measured observations — sleep architecture, heart rate, HRV, activity, resting BP when measured. Discrete clinical lab results live in [[../labs/README]] instead.*

*Last updated: 2026-05-18.*

## Index

| Date | Observation | Source | File |
|---|---|---|---|
| 2026-05-18 | Sleep baseline snapshot (15-night window) | Oura Ring 4, Oura Cloud API v2 | [[2026-05-18-oura-sleep-baseline]] |
| 2026-05-20 | MCTQ / µMCTQ chronotype assessment (Oura-derived, 74 nights) | Oura Ring 4, Oura Cloud API v2 | [[2026-05-20-mctq-chronotype]] |

## Live data tools

The Oura Ring is the primary continuous-vitals source. Daily JSON archives are written to `ehoy-data/raw/oura/daily/YYYY-MM-DD/` (archive job started 2026-04-04, with some gaps for earlier May days — worth verifying the cron coverage). Home Assistant exposes 18 real-time Oura sensor entities for current-state cross-check. See `architecture/oura.md` for hardware, account, and integration details.

## Notable gaps

- **Resting blood pressure has never been measured at rest.** This is the single highest-yield "five-second" measurement currently missing from the chart and is flagged in [[../problems]] and [[../README]] pending-acquisitions. Particularly relevant given maternal grandfather's stroke history (see [[../history/family]]).
- **SpO₂ is disabled at the Oura ring level** for battery optimisation, so oxygen-saturation interpretation is not currently possible from wearable data.
- **Body composition (DEXA, InBody, or equivalent)** has never been measured. Aspirational, not urgent at current age — useful as a one-time baseline.

## Cross-references

- [[../labs/README]] — discrete clinical lab results
- [[../profile]] — anthropometrics + cognitive baseline
- [[../problems]] — sleep timing irregularity entry references the Oura snapshot
- `architecture/oura.md` — Oura ring hardware/account state, battery, integration points
