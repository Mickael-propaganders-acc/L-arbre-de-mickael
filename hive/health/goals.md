# Health Goals — Care Plan

*FHIR `CarePlan` resource analogue. The single source of truth for what supplements, exercise, sleep work, and biohacks should optimise for. Used as the ranking lens by all health-adjacent agent work. Profile / patient constraints have moved to [[profile]] — this file is purely the care plan.*

*Last updated: 2026-05-18.*

## Priority order (locked)

1. **Cognition** (incl. sleep-deprivation buffer and ADHD-related attention).
2. **Insurance / anti-malnutrition** (cover bases the diet doesn't reliably hit).
3. **Exercise and strength** (~50% gym days target; creatine doubles for cognition + muscle).
4. **Sleep itself** (hygiene > supplements; sleep is the substrate, not the destination).
5. **Longevity / healthspan** (*deprioritised at 26 — revisit ~35-40*).
6. **Aesthetics** (hair partly covered; skin / skincare not currently a priority).

Re-rank annually or on a major life event (relocation, job change, family planning, major training-block change).

## Goal 1 — Cognition (primary lens)

This is the dominant lens for the supplement stack and exercise programming, because the WAIS-IV profile shape (30–40-point gap between VCI 145 and WMI 114 / PSI 105) makes executive function the daily bottleneck for productive output. See [[profile]] for cognitive baseline detail.

- *Sleep-deprivation buffer* — creatine 10 g/day, evidence-strongest single intervention (Gordji-Nejad 2024, McMorris 2006).
- *Attention / focus stability under Concerta* — L-theanine for jitter smoothing, magnesium for the ADHD overlap.
- *Working memory + processing speed buffer* — the VCI–PSI gap is the daily bottleneck; anything that supports executive function ranks high.
- *Concerta synergy* — citicoline (acetylcholine / membrane), L-theanine (alpha waves), magnesium (Mg-depletion correction).
- *Anti-inflammatory floor for brain* — Omega-3 EPA-heavy at therapeutic dose (≥2 g EPA+DHA/day, EPA ≥1.2 g).

## Goal 2 — Insurance / anti-malnutrition

The diet is irregular and low-veg by [[history/social]] baseline, so the insurance line of the stack covers micronutrients that wouldn't be reliably hit from food.

- Cover micronutrients hard to get reliably from an imperfect omnivore diet on irregular hours.
- Multi as a decision-cost reducer (one daily caplet beats 15 separate decisions; ADHD-friendly).
- Prefer high-bioavailability forms (bisglycinate > citrate > oxide; methylated > non-methylated B vitamins where price allows).
- Patch underdoses externally rather than swap multis (most multis underdose Mg, Zn, and sometimes K2, choline).
- *Outstanding from Oct 2024 panel:* Hep B antibody Non-Reactive — booster series unactioned (see [[problems]] and [[immunizations]]). Vit D, B12, ferritin, RBC-Mg never tested ([[labs/README]] pending labs).

## Goal 3 — Exercise and strength

- *Creatine* covers cognition + muscle + bone density in one supplement (true free lunch).
- Protein to hit 1.6–2.0 g/kg/day (~110–135 g/day at current 67 kg).
- Whey + dietary protein; current Syntha-6 is fine until the taste-test phase concludes (see [[supplements]] audit checklist).
- Recovery layer = magnesium glycinate evening + sleep.

## Goal 4 — Sleep itself

The highest-EV intervention here is *non-supplement* — pinning bedtime within ±90 minutes. Oura's `timing` contributor (circadian regularity) is the single biggest drag on Minh's sleep score; once asleep, sleep architecture is fine. See [[problems]] sleep-timing-irregularity entry and [[vitals/2026-05-18-oura-sleep-baseline]] for current state.

- Magnesium bisglycinate evening (1–2 h pre-bed) covers this *and* Goal 1 (ADHD / cognition).
- Sleep hygiene (consistent bedtime, no screens, room cool) outweighs sleep supplements by a large margin.
- Skip melatonin for routine use (blunts endogenous secretion); reserve for travel / jet lag.
- Glycine itself is mildly sleep-promoting (already present in the bisglycinate form).

## What is deprioritised, and why

- *Longevity / anti-aging* (NMN, NR, resveratrol, pterostilbene, sirtuin work) — no evidence of cognitive payoff in a healthy 26yo; revisit at 35–40.
- *Aesthetics* — Hair Protect was already cut from the stack in the 2026-05-11 audit; skincare is not a current focus.
- *Trial-fad nootropics* (Lion's Mane, Bacopa, Rhodiola) — wait until the base layer (Tier 1 free lunches) is fully implemented and stable for 8+ weeks.
- *Hormonal / endocrine intervention* (TRT, peptides) — N/A at current age and bloodwork.

## Decision framework

- *Free-lunch test* — zero-downside, plausible upside, cheap → saturate first regardless of priority.
- *Cog-gap is the bottleneck* — cognition supplements carry priority over duplicative coverage.
- *Pillbox-friendly is strictly preferred* — zero marginal friction matters more than perfect dose; current target ≤9 pills/day (capsules > powders).
- *Evidence hierarchy* — human RCT > meta-analysis > mechanistic plausibility > anecdote.
- *Form choice* — bisglycinate > citrate > oxide for Mg; KSM-66 only for ashwagandha; Cognizin > generic citicoline; Suntheanine > generic L-theanine; methylated B vitamins > non for those with MTHFR variants (genomics check pending).
- *Branded patented forms* are usually worth the premium when the RCT evidence used that exact form.

## Open diagnostics (highest-EV, do once)

These overlap with the [[labs/README]] pending list and the [[README]] pending-acquisitions list; consolidated here as the care-plan view.

1. **Bloodwork:** 25-OH-D, ferritin, B12, RBC magnesium, lipid panel, fasting glucose, HbA1c, CRP, plus baseline endocrine (total T / LH / FSH / SHBG / estradiol) raised in the 2026-05-14 supplement thread. Approximately S$80–150 at Mt Elizabeth / Raffles. Rerun annually.
2. **Hep B booster series** (three doses) plus post-series titer check (see [[immunizations]]).
3. **Genomics review** for MTHFR / VDR / APOE / FTO and the broader variant list — `hive/health/genomics/` has raw data; full analysis is tracked under task #00000667.
4. **Bone density baseline** (DEXA) — useful at 30+, optional now.
5. **Resting BP baseline** — never measured. Either at the next clinic visit or via a home cuff.

## Care vendors and budget

- Default vendors: LAC Toa Payoh (in-person), iHerb SG (online, free shipping ≥S$60).
- Budget: ~S$200–250/mo steady-state. Initial filter loose (~<$100/day acceptable for trial), tightens after stack stabilises.

## Cross-references

- [[profile]] — patient one-pager + cognitive / anthropometric baseline
- [[problems]] — active condition list
- [[supplements]] — current stack + free-lunch tiers + Creatine deep-dive
- [[research/2026-05-06-supplement-stack]] — comprehensive ranking (covers ~60% of LAC's catalogue, plus iHerb)
- [[research/2026-05-08-lac-catalogue-ranked]] — full LAC SG catalogue scored against this goals doc
- [[log/2026-03-15-shrooms-trip-notes]] — psilocybin / biohacking notes
- [[labs/2024-10-16-innoquest-gs1613]] — last full bloodwork (Oct 2024); open items: Hep B booster series; vit D / B12 / ferritin / RBC-Mg never tested.

## Calibration log

*Append calibration deltas here when goals shift. Date-stamp each entry.*

- **2026-05-08** — Initial calibration via Slack thread. Confirmed: no caffeine (→ L-theanine demoted from S-tier), no fish in diet (→ fish oil 2 g target stands), genomics still processing under Nucleus (→ Methyl B-12 deferred), returning to weightlifting (→ creatine + protein + recovery layer become high-priority), Concerta XR morning + Vyvanse PRN strategic reserve. Oura `timing` median 15/100, 69% irregular nights — bedtime consistency identified as highest-EV non-supplement lever.
- **2026-05-18** — Care plan extracted from prior `goals.md` (which mixed patient profile + care plan) into this standalone CarePlan-shaped document as part of the broader FHIR-aligned chart restructure. Patient constraints moved to [[profile]] and [[history/social]]; no priority-order or substantive changes.

---

*Cross-check this file when starting health / supplement research. If ranking conflicts arise, this file wins — escalate to Minh if it needs updating.*
