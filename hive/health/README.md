# Health

The personal medical chart. Physical and mental health, biohacking, exercise, nutrition, sleep, and medical history.

This folder is organised to mirror **FHIR resource categories** (the data model behind every modern EHR) so that a future specialist physician — or any agent reading the chart cold — can navigate it in the same way they navigate a clinical record. The benefit is concrete: when Minh eventually hands this chart (or a subset of it) to a specialist consult, the structure already matches the sections that specialist looks for in their own EHR (Patient, Conditions, MedicationStatement, AllergyIntolerance, Immunization, Observation, DiagnosticReport, FamilyMemberHistory, CarePlan). The cost of following the convention is a one-time reorganisation; the recurring benefit is "I can't believe you already have all this in exactly the format I want".

**Default for future additions:** FHIR placement is the sensible default unless Minh specifies otherwise. When new health data lands — lab reports, new diagnoses, additional family-history detail, imaging results, etc. — file it under the FHIR-aligned home for that data type rather than inventing a new location. The Index table below maps each FHIR resource category to its file home. If a new data type doesn't obviously fit any existing slot, surface the gap to Minh rather than guessing; he can either map it to an existing resource or authorise a new file. The goal is that the chart's structure stays predictable and scattered-information drift gets prevented at write-time rather than cleaned up after the fact.

*Last updated: 2026-05-18.*

## Index

| File / folder | FHIR analogue | Purpose |
|---|---|---|
| [[profile]] | `Patient` | Demographics, anthropometrics, dietary / lifestyle constraints. The one-pager. |
| [[problems]] | `Condition` (list) | Active problem list with status (active / monitoring / pending-action / resolved). The chart's organising spine. |
| [[medications]] | `MedicationStatement` | Current prescription medications + provider history. |
| [[supplements]] | `MedicationStatement` (OTC / nutraceutical) | OTC + nutraceutical hub. Stack, evidence tiers, BOTEC, audit checklist. Includes the Creatine deep-dive section. |
| [[allergies]] | `AllergyIntolerance` | NKDA on current record. Standard slot — absence is information. |
| [[immunizations]] | `Immunization` | Vaccination history and serological immunity status. Hep B vaccination action item lives here. |
| [[history/medical]] | `Condition` (resolved) + `Procedure` | Past diagnoses and surgical / procedural history (wisdom teeth, dental, etc.). |
| [[history/family]] | `FamilyMemberHistory` | Heritable conditions and family disease patterns. |
| [[history/social]] | `Observation` (social-history) | Diet, exercise, substances, sleep patterns, sexual / reproductive history. |
| [[labs/README]] | `DiagnosticReport` (LAB) | Chronological clinical lab results (bloodwork, urinalysis, etc.). |
| [[vitals/README]] | `Observation` (vital-signs / activity) | Wearable-derived and continuously-measured observations. Oura Ring snapshots. |
| [[genomics/README]] | FHIR Genomics IG (`MolecularSequence` + `Observation` for variants) | Nucleus Genomics + sequencing.com aggregation. |
| [[goals]] | `CarePlan` | Optimisation priorities (locked priority order, re-rank annually). |
| [[best-practices]] | (documentation craft) | Content-quality conventions for *how* to write inside each FHIR section. Distilled from a concierge-physician documentation best-practices report (Exa Deep Research, 2026-05-18). Includes a chart audit listing where current entries already follow conventions and where the gaps are. |
| `research/` | (annotated bibliography) | Dated research deep-dives & external reference archives. |
| `log/` | (patient self-report diary) | Dated personal experience logs (psilocybin sessions, etc.). |

## Providers

**Dr Roger Ho — ADHD (primary prescriber)**
Currently at NUH Singapore. Moving to Hong Kong mid-2026 with a weekend clinic in HK after the move. Correspondence runs through his HKU email with personal cc. Initial ADHD diagnosis ~2017–2018.

**Dr Lee — Psychological Wellness Centre Singapore (Vyvanse prescriber)**
Added in mid-2025 via Asuka's referral. First appointment 18 June 2025; follow-ups continuing at roughly quarterly cadence. Patient Service Associate: Joanne Wong (`joanne@psychwellnesscentre.com`).

## Upcoming appointments

*(Add new dated items as they appear. Past appointments live in daily logs or `log/`.)*

- *No future appointments currently tracked.*

## Data sources

### Raw archives (in `ehoy-data/raw/`)

| Source | Path | Notes |
|---|---|---|
| **Nucleus Genomics — full report (PDF)** | `ehoy-data/raw/nucleus-genomics/2026-05-14-Nguyen-M-i65xuap4-37bb9e.pdf` | 30x WGS, 26-page clinical report. Disease + PRS + carrier sections. Raw VCF / CRAM / FASTQ / CNV / SV / 23andMe files not yet downloaded — see deep-dive task #00000667. |
| **Neuropsych assessment (WAIS-IV / TOVA / Conners)** | `ehoy-data/raw/health/Nguyen Nhat Minh WAIS TOVA CONNERS Report.pdf` | Age-16 baseline. FSIQ 131, VCI 145 / WMI 114 (30-pt split → executive function bottleneck). Used as ground truth across SOUL.md, USER.md, and the chart. |
| **Innoquest General Screen GS1613 (2024-10-16)** | `ehoy-data/raw/health/2024-10-16-innosight/` | Manual transcription + iOS screen-scan PDF. Full transcript duplicated into [[labs/2024-10-16-innoquest-gs1613]] for at-hand chart reading. |

### Processed outputs (in `ehoy-data/processed/`)

| Source | Path | Notes |
|---|---|---|
| Daily reviews (incl. Oura Day Context blocks) | `ehoy-data/processed/daily-reviews/` | Per-day digest; Oura sleep / readiness / activity rolled in. |
| Research reports (Claude / Exa / etc.) | `ehoy-data/processed/research-reports/` | Health-relevant reports filed under `claude/` or `exa/` by date. |

### Live data tools (no on-disk archive)

| Source | How to reach | Notes |
|---|---|---|
| **Oura Ring** | `oura-analytics` skill (API). HA sensors provide 18 real-time scalar gauges. Daily JSON archives at `ehoy-data/raw/oura/daily/YYYY-MM-DD/` (job started 2026-04-04; some gaps for earlier May — verify cron coverage). | Cloud retention indefinite while account active. |
| Gmail / Calendar (medical correspondence, appointments) | `gog` skill | Provider emails (Dr Ho, Dr Lee, etc.), appointment reminders, lab notifications. |
| Honcho (cross-session memory of past health discussions) | `honcho_search_*` tools | Pre-search before assuming preferences or repeating past decisions. |

### Active tasks linked to health data

| Task ID | What | Files |
|---|---|---|
| **#00000667** | Nucleus Genomics deep-dive (raw VCF/CRAM extraction: NOTCH3, HTRA1, COL4A1, COL4A2, CYP2D6, CYP2C19, CYP1A2, CES1, COMT, ALDH2, HFE, MTHFR, AR CAG repeat; Promethease upload; counselor decision; Asuka preconception screening). | `tasks/task-files/00000667-nucleus-genomics-deepdive/` — including `oura-headache-crossref.md` (validates the headache-frequency claim against Oura data). Due 2026-05-21. |

### Sister-doc pointers (outside `hive/health/`)

- `goals/health/METRIC.md` — health as a measurable metric for the daily-review pipeline (Oura signals: timing regularity, activity load, stress/recovery, sleep quality).
- `architecture/oura.md` — Oura ring hardware/account state, battery, integration points.
- `architecture/ehoy-data.md` — overall ehoy-data repo structure; `raw/health/` mapped to `hive/health/` there.

## Pending acquisitions

These are documents and measurements that would meaningfully fill gaps in the chart. Most are one-time acquisitions; once captured, they retire to their respective sections.

- **Singapore HealthHub / HPB CHAS portal export** of full childhood and adult immunization history. One-time, lands in [[immunizations]].
- **Hep B vaccination series** (three doses, standard 0 / 1 / 6 month schedule) **plus post-series antibody titer** at 1–2 months after the final dose. Action item, not just a record acquisition. Resolves the [[problems]] Hep B susceptibility entry.
- **Confirmation of father's Hep B status** — active carrier vs cleared vs vaccinated. Affects Minh's own surveillance pattern beyond just completing vaccination. Conversation with parents, not a clinical request.
- **Resting blood pressure baseline** — never measured. Either at the next clinic visit or via a home cuff (Omron M3-type). Lands in [[vitals/README]] as an observation entry.
- **Next dental exam summary** — current chart entry is sparse. Log on next visit; date, provider, findings, fillings or extractions if any. Updates [[history/medical]].
- **Next vision exam with exact Rx** — current entry is "slight myopia, uncorrected, exact Rx not recorded". Capture refraction on next visit.
- **Annual physical results going forward** — file each into `labs/YYYY-MM-DD-<provider>.md` per the lab convention.
- **Mom's ADHD diagnostic notes** if accessible — adds family-history granularity (medication response patterns, comorbidities). Conversation with mom.
- **Wisdom-teeth extraction anaesthesia detail** — local vs general, any adverse reaction. Standard pre-op question; capture from prior dental provider if records are retrievable. Updates [[history/medical]].
- **Body composition baseline** (DEXA or InBody) — aspirational, useful as a one-time anchor. Not urgent.
- **Genomics raw downloads** (VCF, CRAM, FASTQ, CNV, SV, 23andMe) from Nucleus dashboard — tracked under task #00000667.
- **Pharmacy / supplement receipts** — currently parsed into `supplements.md` BOTEC tables from order PDFs (LAC, iHerb); raw scans optional but useful for an audit-trail if a future clinician asks about exact products and dosing dates.

## Resources

- [Asuka's biohack Notion (original)](https://www.notion.so/asukaredpanda/biohack-1173fbc8e4ce802e92deee7839e143a5) · [duplicated/public version](https://www.notion.so/biohack-35c1ae0080c280ac8caee8b760f68398) · local archive + Minh-specific eval: [[research/asuka-biohack-notion-archive]] (note: archived content is BasedBiohacker's stack, not Asuka's personal one).

## History

For project history, use `.claude/commands/project-history.md` command.
