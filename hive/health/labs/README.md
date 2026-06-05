# Labs

*FHIR `DiagnosticReport` (category: LAB) analogue. Chronological clinical laboratory results — bloodwork, urinalysis, stool studies, microbiology, serology. Wearable-derived and continuously-measured observations live in [[../vitals/README]] instead.*

*Last updated: 2026-05-18.*

## Index by date

| Date | Provider / lab | Panel | Notable findings | File |
|---|---|---|---|---|
| 2024-10-16 | Unihealth 24hrs / Innoquest Diagnostics | GS1613 General Screen (lipids, diabetes, liver, kidney, bone/joint, thyroid, full haematology + ABO/Rh, hepatitis serology, retroviral, STD, EBV, tumour markers, urinalysis, stool occult blood) | Hep Bs Ab Non-Reactive (immunity gap — see [[../immunizations]]); stool occult blood initially positive, *resolved on 2026-04-20 retest*. All other parameters within reference range. Blood type A+. | [[2024-10-16-innoquest-gs1613]] |

## Pending / scheduled labs

These are flagged from the supplement audit (2026-05-11 R2 plan) and the genomics deep-dive task #00000667 as the highest-EV outstanding labwork:

- **25-(OH)-D** — confirm current D3 dosing (~2000 IU/day combined) is hitting target serum levels.
- **Total testosterone, LH, FSH, SHBG, estradiol** — baseline endocrine panel raised in 2026-05-14 supplement thread.
- **B12, ferritin, RBC magnesium** — never tested; flagged in [[../goals]] as "Open diagnostics (highest-EV, do once)".
- **Lipid panel, fasting glucose, HbA1c, CRP** — annual rerun cadence; last done 2024-10-16.

Approximate cost in Singapore: S$80–150 at Mt Elizabeth / Raffles. Plan is to bundle these into a single bloodwork session rather than ordering piecemeal.

## Cross-references

- [[../vitals/README]] — wearable + continuously-measured observations
- [[../genomics/README]] — genomic / molecular diagnostics (separately categorised under FHIR Genomics IG)
- [[../immunizations]] — vaccination and serological immunity status
- [[../problems]] — active problem list (Hep B susceptibility lives here as a pending-action problem)
- `ehoy-data/raw/health/` — original lab PDFs and source documents
