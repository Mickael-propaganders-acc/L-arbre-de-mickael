# Personal Genomics — Research & Stack

*Last updated: 2026-05-17 by Carnie via OpenClaw*
*Source threads: Slack #health, Apr 13-15 2026 (vendor pick) + 2026-05-14 (initial report walkthrough)*

## Quick links

- **Initial clinical report (PDF):** `ehoy-data/raw/nucleus-genomics/2026-05-14-Nguyen-M-i65xuap4-37bb9e.pdf`
- **Active deep-dive task #00000667** (due 2026-05-21): `tasks/task-files/00000667-nucleus-genomics-deepdive/`
  - Includes `oura-headache-crossref.md` — validates the 30% → 20% → <5% headache claim + lizard baseline against actual ring data (2026-05-14).
- **Raw VCF / CRAM / FASTQ / CNV / SV / 23andMe-format files:** NOT yet downloaded; download list is part of deep-dive task. Target landing path: `ehoy-data/raw/nucleus-genomics/`.
- **Goal lens & where this feeds into supplement decisions:** [[../goals]], [[../supplements]] (R2 audit ~Jun 14 is the integration point).

## Initial report read (2026-05-14 — TL;DR)

- *Disease panel:* 0 P/LP variants out of 2147 conditions tested. 0 expansion repeats. 0 disease CNVs. None of the dragon-tier stuff (BRCA, HD, ALS familial, cardiomyopathy).
- *PRS (24 polygenic scores):* 0 elevated, 18 average, 6 below. Strongest protective signals (Z-score): Insomnia -2.38, Male breast cancer -2.18, CAD -1.71, Restless legs -1.6, Hypertension -1.33, Celiac -1.31. T2D -0.66, Schizophrenia -0.93.
- *APOE:* e3/e3 — neutral baseline (not the dreaded e4, not the protective e2).
- *Carrier status (3 hits, all recessive — only matter if Asuka is also a carrier for the same gene):* CD55 (CHAPLE), ABCA4 p.Arg24His (Stargardt), SMN1 (SMA — but 3 SMN2 copies = compensatory). SMN1 is on standard preconception panels.
- *Notable mildly-elevated averages:* Migraine +0.999 (matches phenotype — historically 30% of days, now <5% calm / ~20% stress). Parkinson's +0.65, AMD +0.571 — small bumps, not actionable.
- *Cluster reality check:* ADHD PRS Z=-0.701 despite diagnosed ADHD + maternal-side + sister ADHD — PRS undersells psychiatric load (variance ceiling ~5-8%; European-ancestry GWAS doesn't transfer to East Asian; no exec-function/working-memory PRS).
- *Phenotype triangulation:* Common-variant cardiometabolic PRS + paternal-side rural centenarians + Oura lizard baseline = three independent measurement modalities pointing the same direction → genuinely well-genotyped for longevity.

*(For the full reasoning behind each bullet — including the maternal-side small-vessel cerebrovascular hypothesis and the PGx readout implied by stimulant response — see Slack thread starting 2026-05-14 11:06 GMT+8, plus the report PDF.)*

## Open items rolling into the deep-dive (#00000667)

- Download raw VCF / CRAM / FASTQ / CNV / SV / 23andMe-format files.
- Raw-VCF query list: **NOTCH3, HTRA1, COL4A1, COL4A2** (CADASIL / small-vessel cerebrovascular — addresses maternal-side stroke pattern, NOT in Nucleus disease panel), **CYP2D6, CYP2C19, CYP1A2, CES1, COMT** (PGx for stimulants / SSRIs / anesthetics), **ALDH2** (rs671 — East Asian alcohol/cancer), **HFE** (hemochromatosis het status), **MTHFR** (folate methylation — feeds into supplement form choice), **AR CAG repeat** (androgen receptor sensitivity, via ExpansionHunter on CRAM).
- Promethease upload via 23andMe-format file → hundreds more SNP-level interpretations (DRD4 7-repeat, DAT1 VNTR, COMT Val158Met).
- Genetic counselor convo (via SteadyMD, included in Nucleus subscription).
- Asuka preconception carrier screen (SMN1 minimum — standard panel; CD55 / ABCA4 by request once she has the variant IDs).
- Bloodwork add-ons that pair with the genetic readout: 25(OH)D, total/free T + LH/FSH/SHBG/estradiol (testosterone baseline).
- Integration into [[../supplements]] R2 audit (~Jun 14): does MTHFR change methylfolate-vs-folic-acid? Does APOE e3/e3 change saturated-fat sensitivity? Does any variant tweak the active stack?

---

## Current Stack (Decided)

### Nucleus Genomics — PRIMARY ($499 + $39/yr)
- **Status:** Initial 26-page report received 2026-05-14 (`ehoy-data/raw/nucleus-genomics/2026-05-14-Nguyen-M-i65xuap4-37bb9e.pdf`). Raw VCF/CRAM/FASTQ/CNV/SV/23andMe files pending download (deep-dive task #00000667).
- **Technology:** 30x WGS on Illumina NovaSeq X Plus
- **Lab:** CLIA certified, CAP accredited, US-based (North Carolina)
- **What you get:**
  - 24+ common diseases (PRS, lifestyle-integrated absolute risk): ADHD, Alzheimer's, breast cancer, coronary artery disease, depression, T2 diabetes, etc.
  - 2000+ rare diseases / carrier screening (BRCA1/2, Lynch syndrome, Long QT, sickle cell, Tay-Sachs, etc.)
  - 10 traits: BMI, height, IQ, longevity, left-handedness, male-pattern baldness, muscle strength, risk-taking, seasonal allergies, severe acne
  - Basic pharmacogenomic insights (not a comprehensive PGx panel — basic CYP450 flagging)
  - Genetic counselor access via SteadyMD
  - Data download (VCF confirmed — Gene2Rx lists Nucleus as supported VCF source)
  - $39/yr membership: ongoing new reports as science publishes, PRS model updates
- **URL:** https://mynucleus.com
- **Key advantage:** Professional clinical reports + VCF download + genetic counselor. Best "human-facing" product.

### Sequencing.com — AGGREGATION LAYER (free upload + à la carte)
- **Status:** Not yet set up — upload Nucleus VCF once received
- **Role:** Developer API + app marketplace + One Genome aggregation
- **Free tools:**
  - Next-Gen Disease Screen
  - Genome Explorer v3 (search any variant/gene/rsID)
  - Data storage + universal format compatibility
- **Paid marketplace apps (run against uploaded VCF):**
  - Medications PGx: Complete DNA Guide ($129, PGxAI) — comprehensive pharmacogenomics
  - Ozempic & GLP-1 Agonists ($99, PGxAI)
  - Medication & Drug Response ($59)
  - StrateGene ($95, Seeking Health) — methylation + detox
  - Personalized Vitamins & Supplements ($29, GenoPalate)
  - SelfDecode suite: Gut Health, Chronic Pain, Brain Health, Cardiovascular, Hormone, Inflammation ($59 each)
  - Cannabis DNA Health Report ($30, Strain Genie)
  - Healthy Weight ($69, GenoPalate)
  - AI Reports (Premium/Pro subscription)
  - + fitness, ancestry, beauty, nutrition, children's health categories
- **Developer API (Real-Time Personalization +RTP):**
  - Query specific genetic traits via "App Chains" (pre-built analysis endpoints)
  - OAuth2 auth → programmatic genome queries
  - Plugins: Python, PHP, C#, Java, Swift, Perl
  - One Genome: merges multiple VCFs into composite highest-confidence genome
- **URL:** https://sequencing.com

### Local Analysis — AGENT LAYER (free, unlimited)
- **Tools:** personal-genomics OpenClaw skill, bcftools, CPIC guidelines, PharmGKB, ClinVar
- **Storage:** `ehoy-data/raw/genomics/` (VCF files)
- **Capability:** Parse VCF directly, query specific variants, cross-reference between genomes, run custom PRS calculations, pharmacogenomics analysis, longitudinal re-analysis as new GWAS studies publish

### Total Core Cost: ~$500-630
- Nucleus: $499 + $39/yr
- Sequencing.com PGx Complete: $129 (optional but recommended)
- Everything else: free

---

## Watchlist / Conditional

### Dante Labs — IF DNA Day sale (~€169)
- **Technology:** 30x WGS (same class as Nucleus)
- **Lab:** ISO 15189, CLIA, CAP certified, EU-based (Italy)
- **Normal price:** ~€399-549
- **DNA Day (Apr 25) target:** ~€169
- **Value if on sale:** Second independent bioinformatics pipeline (cross-validation), 200+ ACMG-classified clinical reports, HIPAA+GDPR, BAM/VCF/FASTQ download
- **Caveat:** Raw data is essentially equivalent to Nucleus (same 30x WGS). Marginal value is interpretation cross-validation + EU clinical framework. At full price, hard to justify over Nucleus.
- **Flash sale monitor:** Running — will ping #health if price drops
- **Raw data note:** Free download for first 30 days, then requires Gold/Silver subscription
- **URL:** https://dantelabs.com

### TellmeGen Ultra — LOW PRIORITY WATCHLIST
- **Technology:** 30x WGS (Ultra) or microarray (Advanced/Starter)
- **Based in:** Spain (Valencia)
- **Why deprioritized:** For an agent-first workflow, TellmeGen's value-add is their interpretation platform (reports, PGx panel UI, genetic counseling). Since Minh interfaces via agent, not portal, the differentiation evaporates. Array-level data is a strict subset of Nucleus WGS.
- **Edge case for relevance:** Second independent PGx interpretation from European clinical perspective (CPIC implementations may weight differently). Order from SG to unlock full PGx (blocked in US).
- **URL:** https://tellmegen.com

---

## Why NOT 23andMe / AncestryDNA

These were deliberately excluded from consideration:

### 23andMe
- **Technology:** Genotyping microarray (~650K SNPs = 0.02% of genome)
- **Status:** Filed Chapter 11 bankruptcy March 2025. Delisted from NASDAQ. Board resigned. Data privacy concerns in potential sale. Emerged from bankruptcy but gutted.
- **Verdict:** Previous generation. 650K SNPs is a strict subset of 30x WGS. No scenario where adding a $200 array improves on a $499 WGS.

### AncestryDNA
- **Technology:** Genotyping microarray (~700K SNPs)
- **Focus:** Genealogy and family tree matching, not health
- **Health product:** Discontinued years ago
- **Verdict:** Useful only for relative matching (22M user database = network effect). No health reports, chip not optimized for clinical variants.

### Why they're so well-known (not because they're better):
- **Timing:** When launched (2006/2012), WGS cost $10K-100K. Arrays were the only consumer-viable tech.
- **Ancestry as killer app:** "Where am I from?" is more viral than "what diseases am I at risk for?" — people share ancestry pie charts on social media.
- **Relative matching network effects:** More people → more relatives found → more signups. True network moat.
- **Price anchoring:** Trained market to think "$99-199 = genomics." WGS at $499 feels expensive despite being 5000x more data.
- **FDA regulatory moat:** 23andMe spent years getting FDA authorization (2017+). Celebrity co-founder (Anne Wojcicki). Massive VC.
- **Reality:** WGS cost dropped from $100M (2001) to ~$200-400 (2024). The technology is now cheaper per base pair than arrays were 10 years ago.

---

## Ancestry from WGS

WGS data can do ancestry analysis:
- **Ancestry composition** (ethnic breakdown): Works fine — same SNPs used by 23andMe are in WGS VCF. Sequencing.com has ancestry apps.
- **Haplogroup analysis** (deep ancestry): Actually _better_ from WGS — complete mitochondrial genome + full Y-chromosome, not just selected markers.
- **Neanderthal/Denisovan DNA:** Comprehensive from WGS.
- **Relative matching:** This is the gap. 23andMe (15M), AncestryDNA (22M) vs. Sequencing.com (much smaller). GEDmatch (~1.5M users, free, cross-compatible) partially bridges this.

---

## Partner / Couple Analysis

### Nucleus Preview ($949 for 2-kit bundle)
- Nucleus offers "Preview" product for couples: models 100 potential children from both genomes
- Screens: carrier status (which recessive conditions both carry), combined PRS for offspring, trait predictions (eye color, height, IQ)
- 2000+ conditions screened across both genomes

### Retroactive Upgrade Question (UNRESOLVED)
- **Can you buy Health ($499) for yourself, then later add a partner and access Preview couple analysis?**
- Not explicitly documented on site or FAQ
- Since both products use same 30x WGS, existing data should be reusable — wouldn't need re-sequencing
- **Action item:** Email concierge@mynucleus.com to ask about retroactive Health → Preview upgrade path
- Draft: _"I've already ordered a Nucleus Health kit for myself. If I buy a second Health kit for my partner later, can our results be linked to access the Preview couple analysis (carrier screening + future child modeling)? Or do I need to purchase the Preview 2-kit bundle?"_

---

## Data Overlap Between Providers

### Raw data level
- Nucleus and Dante are both 30x WGS on Illumina → raw variant data is essentially identical (same depth, same breadth, same 6.4B base pairs)
- TellmeGen Ultra is also 30x WGS; TellmeGen Advanced is microarray (750K SNPs)
- Microarray tests (23andMe, AncestryDNA, TellmeGen Advanced) capture ~0.02% of genome — strict subset of WGS

### Reporting/interpretation level
- Even on same variants, different companies reach different conclusions (different clinical databases, PRS models, PGx depth, GWAS weighting)
- Cross-validation between independent pipelines has real value (~40-50% report overlap between providers)
- Agent-first workflow: reports are "nice to have tldr" — real value is in the VCF for custom analysis

### API access
- None of the three providers (Nucleus, Dante, TellmeGen) have developer APIs
- All provide portal-based file downloads (VCF minimum)
- Sequencing.com is the only platform with a developer API (+RTP, App Chains, OAuth2)
- Once VCF is downloaded locally → full programmatic access via bcftools, personal-genomics skill, etc.

---

## Agent-Accessible Genomics Vision

The end-state capability:
1. **Static layer:** VCF files in `ehoy-data/raw/genomics/` — complete genome, never changes
2. **Dynamic layer:** Oura data (sleep, HRV, recovery), blood work, lifestyle factors — changes daily
3. **API layer:** Sequencing.com +RTP API for structured genetic queries
4. **Synthesis layer:** Agent cross-references genetic predispositions against actual biometrics in real time

Example: "You carry variants associated with reduced vitamin D metabolism AND your Oura shows poor sleep recovery → here's what the literature says about supplementation dosing for your genotype."

DNA is the static blueprint. Oura is the dynamic readout. Agent is the synthesis layer.

**Longitudinal angle:** DNA doesn't change, but interpretation does as new GWAS studies publish. With raw VCF + local analysis, re-run analysis whenever marker databases update. The "living" part is what we extract from it over time, not the data itself.

---

## Research & Frontier Tools

### Goodfire AI × Mayo Clinic — EVEE (Evo Variant Effect Explorer)
- **Date:** April 14, 2026
- **Source:** https://x.com/GoodfireAI/status/2044086228983976202
- **What:** Achieved SOTA in predicting which of 4.2M genetic variants cause diseases by interpreting Arc Institute's Evo 2 (a genomic foundation model trained on massive DNA data)
- **Method:** "Covariance Sequence Pooling" — instead of averaging embeddings, analyzes how different structural features within a sequence change together when a variant is introduced. Captures contextual co-occurrence (not just that a base pair changed, but how it alters relationship to nearby splice sites/regulatory motifs)
- **Key innovation:** Interpretability probes as "translation layer" between dense model embeddings and known biological concepts. Generates "disruption profiles" (e.g., "loss of splice donor") + natural-language explanations of mechanism
- **Results:** 0.997 AUROC for pathogenicity on SNVs; zero-shot generalization to insertions/deletions
- **EVEE database:** Open-source database for all variants in NIH's ClinVar database. Each of 4.2M variants now has: pathogenicity score, predicted functional disruptions, biological interpretation
- **Relevance to us:** Once we have our VCF, we can cross-reference VUS (variants of uncertain significance) against EVEE for mechanistic predictions. This is exactly the kind of tool that makes WGS + agent analysis more valuable over time — as models improve, the same raw data yields deeper insights.
- **Caveat (per discussion in thread):** ClinVar benchmark skews toward variants that already attracted clinical attention. True test is on novel/rare-population variants. These are computational predictions, not diagnoses.
- **Preprint:** Linked in thread (see source tweet)
- **Blog:** Linked in thread
- **UPDATE 2026-05-20:** Goodfire open-sourced **EVEE MCP + Claude skill** (https://x.com/GoodfireAI/status/2057113882519646386, https://github.com/goodfire-ai/evee-mcp/). Means we can query the EVEE database directly from Claude via MCP/skill against our VCF — significantly lower-friction than the original "manually cross-reference" path. **Action for #667:** install evee-mcp + skill once VCF is downloaded, run VUS queries inline.

### personal-genomics OpenClaw skill
- **Source:** https://github.com/wkyleg/personal-genomics
- **What:** 1600+ validated markers across 30 categories (pharmacogenomics, disease risk, carrier status, APOE, BRCA, CYP450, haplogroups, polygenic risk scores)
- **Runs entirely locally**, outputs `agent_summary.json`
- **Status:** Not yet installed — install when VCF arrives

### Promethease ($12 one-time)
- Matches raw data against SNPedia + ClinVar
- Most extensive variant-by-variant literature review
- Worth running once for cross-referencing
- Dense, not pretty, but comprehensive

---

## Timeline & Action Items

| Date | Action | Status |
|------|--------|--------|
| Apr 13 | Nucleus Health kit ordered | ✅ Done |
| ~Apr 18 | Kit arrives → swab + mail same day | ✅ Done |
| May 14 | Initial 26-page clinical report received → first-pass walkthrough in Slack | ✅ Done (`ehoy-data/raw/nucleus-genomics/`) |
| **2026-05-21** | **Deep-dive task #00000667** — download raw VCF/CRAM/etc., raw-variant queries, Promethease, counselor decision, Asuka screening plan | ⏳ Scheduled |
| ~Jun 14 | Integrate any actionable findings into [[../supplements]] R2 audit (MTHFR, APOE, VDR, FTO if relevant) | ⏳ Pending |
| ~May | Upload VCF to Sequencing.com | ⏳ Pending (part of #667) |
| ~May | Install personal-genomics skill on OpenClaw | ⏳ Pending (part of #667) |
| ~May | Run Promethease ($12) | ⏳ Pending (part of #667) |
| TBD | Email Nucleus concierge re: partner upgrade (Asuka) | ⏳ Pending |
| TBD | Install EVEE MCP + Claude skill (https://github.com/goodfire-ai/evee-mcp/) and cross-reference VCF against EVEE database | ⏳ After VCF arrives (part of #667) |
| TBD | Buy Sequencing.com PGx Complete app ($129) | ⏳ After upload |

---

*Filed under: ehoy/hive/health/genomics/ — Carnie via OpenClaw, 2026-04-15 02:28 PDT (updated 2026-05-17 with initial-report read + deep-dive task pointers).*
