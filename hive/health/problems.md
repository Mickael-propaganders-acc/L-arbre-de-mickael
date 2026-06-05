# Active Problem List

*FHIR `Condition` resource analogue. Each entry has a status (active / monitoring / pending-action / resolved), an onset or first-noted date, and the canonical reference to deeper documentation. This is the chart's organising spine for chronic management — a specialist should be able to read this list in under a minute and know what we are tracking and why.*

*Last updated: 2026-05-18.*

## Active

### ADHD — combined presentation

**Onset / dx:** Approximately 2017–2018, by Dr Roger Ho at NUH Singapore (see [[history/medical]] and providers section in [[README]]).
**Status:** Active, medicated, functional.
**Current management:** Concerta (methylphenidate) 27 mg in the morning daily as the primary agent. Vyvanse (lisdexamfetamine) 50 mg PRN as a split-dose strategic reserve on sleep-deprived days, used because Vyvanse spares the headache that Concerta produces under sleep deprivation. See [[medications]] for full Rx detail and provider history.
**Notes for a specialist:** WAIS-IV profile shows a 30–40-point gap between verbal-conceptual processing (VCI 145) and working memory / processing speed (WMI 114, PSI 105). The executive-function bottleneck is the functional locus of the diagnosis, and the medication response targets exactly that gap. Both Concerta and Vyvanse are tolerated; both cause the expected sleep-onset delay and appetite suppression, which are pre-existing rather than novel side effects.

### Variable mood / depression — stress-reactive, non-persistent

**Onset:** Self-identified pattern, not formally diagnosed in current chart.
**Status:** Monitoring.
**Pattern:** Low mood and depressive symptoms appear roughly 30% of the time (Minh's self-report; the time-window granularity is not specified — reads as "a meaningful but minority share of his time" rather than a strict daily metric). Usually in response to identifiable stressors; symptoms are not persistent in the absence of stressors. There is no current pharmacological treatment for mood.
**Notes for a specialist:** Minh has explicitly tested and adopted scheduled emotional-recovery strategies (e.g. dedicated crying time per the research evidence on emotion regulation), which he reports reduced recovery time from months to weeks. He has also "prompt-injected himself to be more optimistic" as a deliberate cognitive reframe — i.e. he treats his own default-pessimism bias as a parameter rather than a fixed trait.

### Stress headaches — state-modulated, genetic load present

**Onset:** Long-standing pattern; rebaselined 2026-05-14.
**Status:** Monitoring. Currently well-controlled.
**Pattern:** Historically present on roughly 30% of days. Currently runs at <5% on calm days and ~20% on stress days, validated against Oura data on 2026-05-14 (see `tasks/task-files/00000667-nucleus-genomics-deepdive/oura-headache-crossref.md`).
**Genetic context:** Nucleus Genomics 2026-05-14 reports a migraine polygenic risk score of Z=+0.999 — real genetic load, but the *expression* is state-modulated via sleep, supplements (creatine + magnesium are the active levers), and mindset. The stimulant choice between Concerta and Vyvanse is itself a headache-management decision; see Medications.

### Sleep timing irregularity

**Onset:** Long-standing.
**Status:** Monitoring; identified as highest-EV non-supplement intervention.
**Pattern:** Sleep architecture (deep / REM / efficiency / restfulness) is consistently good once asleep. The bottleneck is bedtime regularity — Oura's `timing` contributor flags about 69% of nights as irregular (median score 15/100). Recent two-week settled baseline is approximately 4am–11am.
**Chronotype:** MCTQ assessment 2026-05-20 (Oura-derived, n=46 SF nights): MSFsc **08:11**, social jet lag **3.4 h**, category **extreme late** (~99th percentile of Roenneberg cohort). Soft DSPD criteria met but no formal diagnosis sought — functionally adapted via US-timezone remote work (midnight SG standup = morning PT). Full assessment: [[vitals/2026-05-20-mctq-chronotype]].
**Plan:** Pin bedtime within ±90 minutes. Sleep hygiene (consistent bedtime, no screens, cool room) outweighs sleep supplements. Magnesium bisglycinate evening covers both this problem and ADHD/cognition support. Melatonin reserved for travel/jet lag only — not routine. If phase-advance ever becomes a goal, highest-EV levers are morning bright light (10k lux, 30 min within 30 min of wake), fixed wake time even on free days, and low-dose (0.3–0.5 mg) melatonin 5–6 h before target bedtime.

### Hepatitis B susceptibility — pending vaccination

**Onset:** Identified 2024-10-16 (Innoquest GS1613 panel).
**Status:** Active problem, pending action.
**Finding:** Hepatitis Bs Antibody Non-Reactive — Minh is not immune to Hep B. Hepatitis Bs Antigen Non-Reactive confirms no active infection. Father has or has had Hep B (status currently uncertain — see [[history/family]]), which heightens the priority of completing the vaccination series.
**Plan:** Schedule the three-dose Hep B vaccination series. Post-series titer check at 1–2 months after the final dose to confirm seroconversion. Track completion in [[immunizations]] and update problem status to "resolved" once titer is Reactive.

### Hair concern — cosmetic, watching

**Onset:** Self-identified, not formally evaluated.
**Status:** Watching, no active treatment.
**Plan:** Not a priority at current age. If it becomes a real concern, escalate to a dermatologist for proper evaluation (minoxidil / finasteride decision belongs to a specialist, not a supplement stack). Hair Protect supplement was cut from the stack in the 2026-05-11 audit as low-evidence cosmetic spend.

## Resolved

### Stool occult blood — transient, resolved

**Onset:** Flagged 2024-10-16 (Innoquest GS1613, initial stool sample).
**Resolved:** 2026-04-20 (follow-up retest negative).
**Interpretation:** Treated as transient finding, not a chronic concern. No further surveillance unless re-flagged.

## Pending action items (acquisitions / labs)

These are open items that resolve into either a new chart entry or an update to an existing one. See README "Pending acquisitions" for the broader documents-to-acquire list.

- Hep B vaccination series (see above).
- Resting BP baseline measurement — never recorded. Clinic or home cuff (Omron M3 type).
- Bloodwork: 25-(OH)-D, B12, ferritin, RBC magnesium, total testosterone / LH / FSH / SHBG / estradiol (raised in supplement audit 2026-05-14).
- Genomics deep-dive completion (task #00000667): VCF/CRAM extraction for NOTCH3, HTRA1, COL4A1, COL4A2, CYP2D6, CYP2C19, CYP1A2, CES1, COMT, ALDH2, HFE, MTHFR, AR CAG repeat.
- Confirmation of father's Hep B status (active carrier vs cleared vs vaccinated) — affects Minh's surveillance pattern beyond just vaccination.

## Open patterns (worth tracking but not yet a problem)

- *Arousal vs energy.* Arguing online boosts energy (noticed 2026-04-13). Likely stimulation-seeking / arousal from debate activating dopaminergic circuits. Track whether net-positive (productive energy channelling) or net-negative (cortisol, sleep disruption).
- *Dental hygiene cadence.* Open question on brushing frequency (once vs twice daily). Research favours twice for clearing infections. Not currently a problem but worth landing on a default.
