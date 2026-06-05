# Immunizations

*FHIR `Immunization` resource analogue. Tracks vaccination history, serological evidence of immunity, and pending actions.*

*Last updated: 2026-05-18.*

## Known status

### Hepatitis B — *not immune, vaccination pending*

Hepatitis Bs Antibody was Non-Reactive on the Innoquest GS1613 panel collected 2024-10-16 (see `labs/2024-10-16-innoquest-gs1613.md`). Hepatitis Bs Antigen was also Non-Reactive on the same panel, confirming no active infection. The combined result means Minh has neither been infected with Hep B nor mounted a protective antibody response (whether from prior vaccination or natural exposure).

This is the single clinically actionable finding from the 2024 general screen that has not yet been resolved. The priority is elevated by the fact that Minh's father has or has had Hep B (status currently uncertain — see [[history/family]]).

**Plan:**
- Schedule the three-dose Hep B vaccination series (standard schedule: 0, 1, 6 months — Engerix-B or equivalent).
- Post-series titer check of Hepatitis Bs Antibody at 1–2 months after the final dose to confirm seroconversion (target ≥10 mIU/mL).
- Update this file and [[problems]] when complete.

## Childhood and adult routine vaccinations — *records pending acquisition*

Childhood immunization records were administered in Singapore under the standard HPB schedule but the documented record has not yet been pulled into this chart. The Singapore HealthHub / HPB CHAS portal exports a full immunization history per NRIC; this is on the [[README]] "Pending acquisitions" list as a one-time document-acquisition task.

Until then, the working assumption for routine childhood vaccines (DTaP, MMR, polio, BCG, Hep B birth dose if applicable) is "presumed complete per Singapore HPB schedule" — but this assumption needs verification, especially given the Hep B antibody result, which raises the question of whether the Hep B birth dose was actually administered or whether the antibody titer has simply waned to undetectable.

## Adult / travel vaccinations

No current record of COVID-19 vaccinations, influenza vaccinations, or travel-specific vaccinations on file. To be populated as records are pulled.

## Pending acquisitions

- Singapore HealthHub / HPB CHAS portal export of full immunization history.
- Hep B vaccination series + post-series titer (see above).
- COVID-19 vaccination dates and doses.
- Influenza vaccination history.
- Travel vaccinations (yellow fever, typhoid, hepatitis A, JE, etc.) if any were administered for past international travel.

## Cross-references

- [[problems]] — Hep B susceptibility entry
- [[history/family]] — father's Hep B status (uncertain, affects surveillance priority)
- [[labs/2024-10-16-innoquest-gs1613]] — source of Hep B serology finding
