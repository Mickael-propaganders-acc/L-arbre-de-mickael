# Chart Documentation — Best Practices

*The content-quality companion to the FHIR-aligned chart structure. Distilled from a concierge-physician documentation best-practices report (Exa Deep Research, 2026-05-18) and adapted to Minh's chart conventions. Full report: `ehoy-data/processed/research-reports/exa/2026-05-18-concierge-physician-chart-documentation-best-practices.md`.*

*Purpose.* The FHIR-aligned folder structure (set in `README.md`) answers *where data lives*. This file answers *how data should be written* inside each file so that a future specialist physician, a covering colleague, or a future agent reading the chart cold can extract maximum signal. The aim is the reaction "this person was clearly cared for by someone who knew what they were doing" — applied to a self-managed chart.

*Status.* This file is the standing reference; the conventions below should be applied to *new* additions and to refactor passes when Minh explicitly authorises them. Per the entropy heuristic in `claude.md`, applying these conventions retroactively across existing entries is a structural-character change and requires Minh in the loop. The "Chart audit" section at the bottom of this file maps where the current chart already follows each convention and where the gaps are, so a future refactor pass can be scoped concretely.

*Last updated: 2026-05-18.*

---

## 1. Problem-list discipline (POMR)

The chart's organising spine. Follow the Lawrence Weed Problem-Oriented Medical Record (POMR) tradition: every clinically meaningful problem gets its own entry, with status, onset, and explicit cross-links to the supporting data.

**Conventions to apply:**

1. *Diagnosis-first, status-tagged, onset-dated.* Each entry leads with the most precise diagnosis available (or symptom if diagnosis is pending), followed by a status (active / monitoring / pending-action / resolved) and an onset date (exact when known, otherwise approximate — "childhood", "approximately 2017–2018"). Avoid vague labels like "fatigue NOS" — be as specific as the evidence supports.
2. *Standard codes when relevant.* For problems with a clear ICD-10 or SNOMED CT match, record the code. ICD-10 supports billing semantics; SNOMED CT supports clinical specificity. Both is ideal; either is better than neither. For uncoded entries (e.g. self-identified patterns under monitoring), this is fine — note that they are uncoded by design.
3. *Each problem carries its own S/O/A/P snapshot.* Subjective findings, objective measurements, an Assessment line that *shows reasoning* (not just the diagnosis), and a Plan with named actions and timing. Bury problem-specific reasoning in the problem entry, not in encounter notes elsewhere.
4. *Reconcile, don't delete.* Resolved problems get marked "Resolved | ResolvedDate: YYYY-MM-DD" rather than removed, so the history is preserved for medicolegal continuity. The 2024 occult-blood-positive entry in [[problems]] is the canonical example — it's flagged "Resolved" with the resolution date rather than disappeared.
5. *Split composite problems.* Two distinct natural histories or two distinct treatment plans means two entries. "Type 2 diabetes" and "diabetic neuropathy" should be separate; "stress headaches" and "sleep-timing irregularity" should be separate (and currently are).

**Anti-patterns:** stale problems never archived; vague single-word labels; missing onset dates; duplicated synonym entries; free-text-only lists with no status or cross-link.

## 2. SOAP note craft (Subjective / Objective / Assessment / Plan)

When an encounter or significant new finding lands, the entry should follow SOAP discipline rather than collapsing into "patient said X, I did Y".

**Conventions to apply:**

1. *Subjective leads with a one-line chief complaint*, ideally a direct patient quote when it adds diagnostic value. The history of present illness follows the OLDCARTS structure (Onset, Location, Duration, Character, Aggravating/relieving factors, Timing, Severity). Review of systems should be focused on the relevant problem, not exhaustive.
2. *Objective contains measured values, not qualitative shorthand.* Avoid "vitals WNL" or "exam unremarkable" — record the actual numbers, the date and time, and the device or measurement context when relevant (cuff size, device model, fasting state).
3. *Assessment lines must show reasoning.* The format that works: primary working diagnosis + confidence level + the S/O findings that support it; followed by the differential with brief rationales for why each was included or excluded. "Probable medial meniscal strain (moderate confidence) — medial joint-line tenderness, pain at terminal flexion; DDX: MCL sprain (less likely — no laxity), fracture (ruled out by x-ray)" is the shape. A bare diagnosis is documentation theatre; a reasoned diagnosis is medicine.
4. *Plans must be SMART.* Specific, Measurable, Actionable, Realistic, Time-bound. Each plan item names the responsible party, the timeframe, the expected measurement of success, and the contingency.
5. *Red flags and rule-out logic.* Explicitly document which diagnoses were considered and deprioritised; explicitly state the red-flag symptoms that would trigger escalation. This is essential for the chart's value during handoff and for Minh's own future re-reading.

**Anti-patterns:** unsupported confident statements; Plans written as wish lists ("consider PT, maybe MRI"); Assessment lines that restate the chief complaint as the diagnosis.

## 3. Medication notes that age well

Medications need to survive five years of re-reading and still be unambiguous.

**Conventions to apply:**

1. *One-line metadata header per agent.* Name, dose, route, frequency, start date, stop date (if any), prescriber, indication. The current Concerta and Vyvanse entries in [[medications]] follow this in prose but should evolve toward the canonical header format as the list grows.
2. *Rationale + selection reasoning.* Why this agent over alternatives — efficacy, safety, comorbidities, patient preference, cost. The Vyvanse entry's "chosen specifically because it does not trigger the sleep-deprivation headache Concerta produces" line is the right shape; every prescription should have an equivalent justification.
3. *Response, tolerance, interactions, reassessment.* Efficacy notes (subjective + objective), side effects observed, drug–drug or drug–supplement interactions flagged, and the next planned reassessment. Therapeutic drug monitoring schedule belongs here too if relevant.
4. *Failed trials are first-class data.* What was tried and why it was discontinued is often more useful than what's currently working. Even when (as in Minh's case) there are no failed trials per se, the slot should exist; future entries to it will save time. For example: "Concerta 18 mg trialled briefly before settling on 27 mg — insufficient duration; no adverse effects to report" — if any such history exists, capture it.
5. *PGx-aware prescribing notes.* When pharmacogenomic results affect choice or dose, the genotype → phenotype → action chain belongs in the medication entry, not buried in a separate genomics file. Task #00000667 will produce CYP2D6 / CYP2C19 / CYP1A2 / CES1 / COMT phenotypes — when those land, layer them into [[medications]] alongside the current Concerta and Vyvanse entries.

**Anti-patterns:** ambiguous dosing schedules; missing start dates; no rationale; no monitoring plan; failed-trial history living in someone's memory rather than the chart.

## 4. Family history beyond the boilerplate (pedigree-quality)

The current [[history/family]] is solid in scope but light on the metadata that makes family history actually useful for risk stratification.

**Conventions to apply:**

1. *Three-generation pedigree completeness.* Grandparents, parents, siblings, children (when applicable). For each relative: current age (A&W) or age at death (d.), and for each condition, the age at diagnosis. The current chart has this for some entries (maternal grandfather "strokes in his late 60s"; maternal cousin "died of Marfan in her mid-20s") but is missing it for others (mother's anemia onset; father's hepatitis B onset; parents' current ages).
2. *Flag early-onset and bilateral cancers explicitly.* "Breast cancer, maternal aunt, Dx 38" is more useful than "family history of cancer". Early-onset disease in a relative changes the patient's surveillance prior.
3. *Source attribution for each entry.* "Patient report", "medical records obtained", "verbal from parent" — so a future reviewer knows the reliability of each branch. Currently the chart treats all entries as patient-reported by default; making this explicit costs little and adds calibration.
4. *Consanguinity and ancestry.* Document consanguineous relationships when present (degree of relatedness). Use geographic origin (Vietnamese, in Minh's case) rather than subjective race labels — geographic origin maps cleanly to known population-specific carrier risks.
5. *Convert pedigree into actionable surveillance.* The pattern is "given [family-history fact], do [specific surveillance action] starting at [age]". For example, given maternal grandfather's strokes in his late 60s, the implied surveillance is BP baseline + lipid panel + eventual stress test / ECG by mid-30s — and this conversion should be explicit, not implied. The current chart does this informally in the [[problems]] "Family-history-derived screening priorities" footer; tightening it into per-relative surveillance recommendations is a future refactor.

**Anti-patterns:** "family history of cancer" without type or age; missing current ages; failing to note consanguinity; pedigree captured but never converted into screening action.

## 5. Social history that drives clinical decisions

The current [[history/social]] is already strong here — it quantifies substances, notes occupation, and links lifestyle to care plan elements. The marginal improvements:

**Conventions to apply:**

1. *Quantify and contextualise.* "Alcohol: 3–4 drinks/week, mostly weekends, last drink 2026-05-14" beats "occasional alcohol use". For Minh this is mostly easy because most substances are "none" — but the quantitative framing should be the default even for negatives ("Alcohol: none, by preference; never").
2. *Cover all clinically-relevant domains.* Tobacco, alcohol, recreational drugs, diet pattern + allergies, exercise type/frequency/intensity, sleep duration + quality, occupation hazards and hours, sexual / reproductive, caregiving, housing stability, financial barriers to care. Current chart covers most of these; "financial barriers to care" is N/A given Minh's context but the slot should be acknowledged.
3. *Trauma-informed, non-judgmental phrasing for sensitive items.* The convention used in [[medications]] for the "Sensitive history" line ("relevant facts will be supplied in person") is exactly right.
4. *Link social factors to care actions.* When an SDoH item changes the plan, document the change. "Travel-disrupted exercise pattern → re-entering building phase with home-gym setup" is the kind of link that should be made explicit.
5. *Timestamp updates.* Social history changes — new housing, new job, substance pattern shifts — should be dated, so future reviewers see recent stressors or protections. The current chart has dates on most entries but should standardise.

**Anti-patterns:** "denies substance use" without quantification; stigmatising language; social findings recorded but not connected to the care plan.

## 6. Lab and diagnostic interpretation

Currently [[labs/2024-10-16-innoquest-gs1613]] is a transcribed lab report. As more labs land, the interpretation discipline below should be applied from the second lab onward.

**Conventions to apply:**

1. *Trends, not snapshots.* Display the most recent value alongside recent prior values with date stamps and state the trend explicitly: "TSH: 4.8 (2026-02-01) → 3.2 (2026-05-01) — downward trend after levothyroxine dose increase". A single-value report should still note "first measurement; no trend yet established".
2. *Annotate reference vs functional optimal ranges.* The standard lab reference range is the minimum; functional-medicine optimal ranges (e.g. Vit D 40–60 ng/mL vs 30–100 lab range) give better clinical signal when the goal is optimisation rather than disease detection. Show both, with rationale for why an optimal range is being applied.
3. *Embedded interpretation, not restatement.* After the values, write a one-line clinical interpretation referencing context and next steps. "hs-CRP 4.5 mg/L (ref <3) — low-grade systemic inflammation; consider evaluation for occult infection / periodontal disease; repeat in 6 weeks after dental referral" is the shape.
4. *Cross-reference confounders.* Medications, supplements, fasting state, time of day, recent lifestyle changes that could influence the lab. The Innoquest entry, for example, should ideally note Minh's current Concerta dose at the time of the panel (it does not currently).
5. *Critical-result annotation.* For abnormal findings, paste the key line(s) from the report and append a 1–2 sentence clinical note on significance and plan, so the diagnostic conclusion is visible at a glance without re-reading the full report.

**Anti-patterns:** listing values with no trend; restating reference ranges without interpretation; failing to cross-check for drug or supplement interference; not specifying fasting vs non-fasting.

## 7. Wearable and continuous-monitoring interpretation

The current [[vitals/2026-05-18-oura-sleep-baseline]] is a strong baseline implementation — device, firmware, window, baseline aggregates, acute-outlier annotation, and a travel-period contrast are all present. The conventions to maintain as more wearable data lands:

**Conventions to apply:**

1. *Data-quality annotation first.* Device, firmware, wear-time compliance, and explicit annotation of artifact or non-wear windows. Statements about wearable signals should be prefixed with a reliability assessment.
2. *Baseline window vs acute episode.* Define a rolling baseline (7-day or 14-day) and label acute deviations with timestamps and event context (exercise, illness, travel). The Oura baseline file does this correctly — recent 4-night settled pattern vs 15-night aggregate vs April travel comparator.
3. *Clinical correlation with calibrated language.* "Correlated with", "preceded by", "concurrent with" — explicit causality strength rather than implied. "Nocturnal tachycardia correlated with elevated fasting glucose and patient-reported poor sleep" is the shape.
4. *Summarise trends, don't dump logs.* Mean RHR, RHR delta vs baseline, HRV RMSSD mean, percent time in glucose >180 mg/dL — concise quantified metrics with interpretation and action items. Raw minute-by-minute data lives in the JSON archive at `ehoy-data/raw/oura/daily/`, not in the chart.
5. *Privacy and consent note.* Document that the patient consented to clinician review and any portal-sharing preferences. For a self-managed chart this is implicit but should still be acknowledged when wearable data is shared with a clinician.

**Anti-patterns:** dumping raw logs into the chart; ignoring artifacts and non-wear; over-interpreting noisy short windows; missing baseline-window definitions.

## 8. Pharmacogenomics integration

Will become live once task #00000667 produces the variant-level results.

**Conventions to apply:**

1. *Standard genotype → phenotype line at top.* For each tested gene: genotype (star alleles or rsID), inferred phenotype (PM / IM / NM / RM / UM), test date. Example: "CYP2D6: *4/*41 → Intermediate Metabolizer (activity score 0.5); Test date: 2026-05-14".
2. *Actionable prescribing guidance linked to guideline.* Phenotype is followed by the specific prescribing recommendation and a citation to the CPIC / DPWG / equivalent guideline that informs it. "CYP2C19 UM — avoid clopidogrel due to reduced activation; consider prasugrel if antiplatelet indicated (CPIC 2023)".
3. *Document clinical decisions influenced by PGx.* When a PGx result drives a real prescribing decision, capture both the result and the resulting action in [[medications]] alongside the affected agent.
4. *Dosing alternatives and monitoring plan.* When dose modification is recommended, state starting dose, therapeutic-range monitoring, and follow-up timing.
5. *Note limitations and ancestry effects.* Allele frequencies differ by ancestry (Vietnamese / East Asian for Minh — relevant for ALDH2, CYP2C19, MTHFR). PGx guidance evolves; date-stamp the interpretation.

**Anti-patterns:** raw genotype without phenotype; phenotype without actionable dosing; ignoring ancestry-specific frequencies; failing to cite the guideline used.

## 9. Care plan writing (shared decision-making)

The current [[goals]] is structured as a single ranked priority list. The concierge-medicine convention is more explicit about the time-horizon framing and the separation between patient-stated goals and clinician-recommended priorities.

**Conventions to apply:**

1. *Two-column goals when applicable.* Patient-stated goals vs clinician priorities, listed side by side. For Minh's self-managed chart this collapses into a single column, but when a future specialist's input lands, the convention should be applied — clinician recommendations shouldn't silently overwrite Minh's stated goals.
2. *Time-horizon framing.* Short-term (1 month), medium-term (6 months), long-term (5 years). Each goal carries a horizon and the measurable success criterion. Current [[goals]] is structured by priority bucket, not horizon — both framings are valid, and adding a horizon dimension to each goal would tighten review cadence.
3. *Re-rank cadence and triggers.* Annual re-rank is already explicit in [[goals]]; event triggers (relocation, job change, family planning, major training-block change) are already listed. Maintain.
4. *Alternatives and contingencies.* Where multiple acceptable paths exist, record the options considered, the one chosen, and the contingency if it fails. "If statin intolerance develops → trial ezetimibe; if LDL >160 despite lifestyle → consider PCSK9 discussion".
5. *Follow-up cadence and responsible party.* Modality, timeframe, and ownership. For a self-managed chart Minh owns everything by default; when a clinician owns a follow-up, name them.

**Anti-patterns:** one-sided plans that ignore patient goals; no contingency planning; vague timelines; undefined ownership.

## 10. Privacy and sensitive history

The chart already implements a two-tier model: the main chart for clinical core, plus an explicit "Sensitive history" pointer line in [[medications]] and [[history/medical]] noting that additional history will be supplied in person. This is the right shape.

**Conventions to apply:**

1. *Two-tier privacy structure.* Main chart for the clinical core; restricted addendum (or "ask the patient directly" pointer) for highly sensitive material. Linkage metadata stays in the main chart so future readers know that something exists and where to look.
2. *Patient consent annotations.* When sensitive items are recorded in the main chart, note explicitly whether the patient consents to portal release and what they want restricted.
3. *Audit trail for restricted sections.* For a self-managed chart this is light, but if a clinician is ever given restricted-section access, log who accessed what and when.
4. *Redaction conventions for external sharing.* When exporting a subset of the chart to a third party, remove or pseudonymise direct identifiers (HIPAA 18-identifier set). Document the redaction action and what was removed.
5. *"Ask the patient directly" flags.* For intentionally omitted items, include an index entry instructing future readers to obtain the info from the patient. The current chart's "Sensitive history" line is exactly this pattern.

**Anti-patterns:** sensitive data stored openly without access controls; failing to log access; omitting patient preferences about sharing; correcting sensitive items by overwriting rather than addending.

## 11. Note hygiene (quotes, hedging, unknowns, timestamps)

This is where the audit pass on the 2026-05-18 restructure (commit `e733170`) was concretely useful — direct quotes preserved verbatim, "almost always" downgraded to "usually", "30% of days" loosened to "30% of the time", "no flashback phenomena" replaced with "otherwise normal". The standing conventions:

**Conventions to apply:**

1. *Quotes vs paraphrase.* Reserve verbatim quotes for clinician-critical content (suicidal intent, legal statements, direct threats), and mark them clearly. For routine content, paraphrase — but preserve the patient's exact phrasing when it captures something irreducible ("has/had hep b" with the ambiguity intact, rather than "hep b carrier").
2. *Calibrated hedging.* "Likely", "suggests", "possible", "cannot exclude" — connect the hedging to the data that justifies it. Avoid "rule out" unless confirmed by definitive testing; "ruled out" should only follow a specific test that ruled it out.
3. *Unknown vs absence-of-finding.* Distinct entries. "Unknown — patient unable to provide" is not the same as "denies". Date both. The current chart's [[problems]] mood entry is the canonical example — "Minh's self-report; the time-window granularity is not specified" flags the absence of a structured measurement explicitly rather than silently treating his estimate as a clinical metric.
4. *Timestamp and sign.* Every file has a `Last updated: YYYY-MM-DD` stamp. Corrections are addenda or `git log` entries rather than overwrites — the commit history is the audit trail.
5. *Avoid documentation theatre.* Document for clinical value, not for ceremony. Templated copy-forward without review, filler text intended for billing rather than care, and over-quoting all reduce the chart's utility.

**Anti-patterns:** heavy copy-paste; unsupported confident statements; undated notes; filler text.

## 12. Cross-specialty integration (polymath physician style)

The current chart is already strong on cross-linking (every file's "Cross-references" footer routes the reader between related sections). Conventions to maintain and tighten:

**Conventions to apply:**

1. *Problem-oriented cross-links.* Each problem header in [[problems]] should list which specialties (or specialist contacts) are managing what, with links to the latest specialty-specific note. Currently this is implicit; making it explicit ("Problem: ADHD — Dr Roger Ho (NUH, primary) + Dr Lee (Psychological Wellness Centre, Vyvanse). Latest Dr Ho note: ___. Latest Dr Lee note: ___") would tighten the convention.
2. *Interdisciplinary annotation.* When one specialist's recommendation affects another domain, note the impact and the responsible party. "Cardiology recommends dofetilide initiation — psychiatry to review QT-prolonging psychotropics" — the chain of responsibility is explicit, not implied.
3. *Lead-summary at top of complex notes.* For entries with multiple specialty inputs, a 2–3 line takeaway summarising current status and immediate tasks helps cross-specialty readers orient quickly.
4. *Plain language for cross-team readability.* Avoid excessive specialty jargon; define abbreviations on first use. The current chart is good on this — FHIR terms are introduced and explained in the README rather than assumed.
5. *Explicit handoff tasks and timelines.* When transferring care or requesting consults, state exact actions, responsible persons, and deadlines.

**Anti-patterns:** siloed notes without cross-references; excessive domain-specific shorthand; missing summary lines; dropped tasks during transitions.

---

## Chart audit — where we already follow, where the gaps are

The current chart (as of commit `de39bb5`) lands well against many of these conventions. The high-impact gaps where a future refactor pass would add real value, in rough priority order:

1. **ICD-10 / SNOMED codes on active problems** in [[problems]]. Currently uncoded; codes would make the chart machine-readable and EHR-importable. Lowest-effort, highest-conformance gain. *Refactor-class change — surface to Minh before applying.*

2. **Family-history metadata polish** in [[history/family]]. Add current ages for parents and siblings, source-attribution lines, and explicit conversion of each branch's risk pattern into per-relative surveillance recommendations. *Additive within the existing structure — could be done autonomously when the data is available.*

3. **PGx integration into [[medications]]** once task #00000667 lands. Genotype → phenotype → action chain for each gene, layered alongside the affected agent. *Additive once the input data is available; structural-character preserving.*

4. **S/O/A/P snapshot per problem** in [[problems]]. The "Notes for a specialist" lines are informal precursors; tightening into a true S/O/A/P snapshot per problem (subjective patient report, objective measurements, assessment line with reasoning, plan with named actions) is a substantial refactor. *Refactor-class change — surface to Minh.*

5. **Lab-trend convention** to be applied from the second lab onward. When a 2026 bloodwork panel lands (per the [[labs/README]] pending list), apply the value+date+trend+interpretation convention rather than just transcribing values. *Forward-looking; no retroactive refactor needed.*

6. **Care-plan time-horizon dimension** in [[goals]]. Current priority-ranking is solid; layering 1mo / 6mo / 5yr horizons onto each goal would tighten review cadence. *Refactor-class addition — surface to Minh.*

7. **Medication header normalisation** in [[medications]]. Current prose format is readable; tightening into a one-line metadata header per agent (name, dose, route, frequency, start, stop, prescriber, indication) followed by rationale paragraphs would scale better as the list grows. *Refactor-class — surface to Minh, mostly cosmetic.*

8. **Explicit "failed trials" bracket** in [[medications]] (currently no failed trials, but the slot should exist so future entries have a home). *Additive when applicable.*

## Full report and sources

The Exa Deep Research report this file distills is at:

`ehoy-data/processed/research-reports/exa/2026-05-18-concierge-physician-chart-documentation-best-practices.md`

It includes 50 inline citations across the Lawrence Weed POMR tradition, AHIMA documentation guidance, AAFP prescribing standards, AAMC EHR reconciliation, StatPearls (SOAP notes), JMIR (wearable integration), CPIC and PharmGKB (pharmacogenomics), AHRQ (shared decision-making), and AMA Journal of Ethics (EHR privacy). When extending a section of this file, consult the full report for the source list and worked examples.

## Cross-references

- [[README]] — chart index + FHIR mapping
- [[profile]] · [[problems]] · [[medications]] · [[supplements]] · [[allergies]] · [[immunizations]]
- [[history/medical]] · [[history/family]] · [[history/social]]
- [[labs/README]] · [[vitals/README]] · [[genomics/README]]
- [[goals]]
- `.claude/claude.md` — Industry-Standard Structures as Default for Specialized Domains (the broader principle this file is the worked example for)
