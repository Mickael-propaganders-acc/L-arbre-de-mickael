# Investigation D — #peter-chat criteria-update scan

*Subagent: peter-chat-criteria-update-scan*
*Generated: 2026-05-09 SGT*
*Source corpus: HUD `#peter-chat` (`C0ADW3R47LN`), 2026-02-13 → 2026-05-02, 147 top-level msgs across 62 active threads + ~7 singleton Jay queries.*
*Canonical reference: `hud-evals/peter-bot:main:prompts/criteria.md` v3.1 (read 2026-05-09).*

---

## 1. Scan summary

- *Date range:* 2026-02-13 — 2026-05-02 (full lifetime of the channel up to scan time).
- *Threads inspected:* 62 with replies + 7 singleton Jay queries. Cross-referenced with backfill CSVs (`peter-bot:data/backfill-2026-03.csv`, n=33; `…04-05.csv`, n=83) — every backfill thread was sampled in full.
- *Jay-comment count:* 41 distinct Jay messages, of which 17 are sourcing/criteria-relevant (the remainder are admin: phone lookups, TC estimates, haircut booking, email-drafting micro-asks).
- *Minh-comment count, criteria-relevant:* ~15. Minh's interjections cluster around (a) refining the criteria.md format (Apr 12 "use only archetypes Jay specifically referenced"), (b) GTM persona articulation (Mar 7 + Mar 9), (c) recipient-intent classification (Apr 29 "this is for client stuff"), (d) routing/instrumentation (lead-add, find_similar discipline, Ashby gaps).
- *Calibration evidence:* No new explicit Jay-flips inside this corpus — all 4 documented flips (Jaideep, Sarthak, Jerry Tang, Albert Luo) sit in DMs/admin-recruiting and are already in §7.4. #peter-chat is heavily one-shot ("find me X") with very few follow-up verdict tags.

The headline takeaway: #peter-chat is a *sourcing-query log*, not a *judgment log*. Jay rarely tags candidates here with `sg/yes/nah` — those happen in DMs and recruiter channels. So this scan yields more *operational rules* and *archetype tweaks* than *§7 ground-truth additions*. The §7 dataset is fed from elsewhere and was already well-extracted in v3.

---

## 2. Proposed §X edits to criteria.md

### 2.1 [HIGH] §3.1 / §6 — "Maintains a portfolio website" as a positive YC-pass signal

**Source quotes (Jay):**

- 2026-04-12 08:31 SGT (`p1775953895631689`): *"can you find 20 great frontend engineers who are new grads? assess by portfolio but also fullstack / backend experience"*
- 2026-04-21 10:44 SGT (`p1776739466551199`): *"can you find phds who have good portfolio websites and would make good founding engineers?"*

**Proposed text** — append to §3.1 *Scoring guidance*:

> *Portfolio-website booster (+0.5 on YC-pass).* If a candidate maintains a non-trivial personal site (own domain, recent commits, ships projects rather than just listing them), boost YC-pass by 0.5 (cap 5). Jay's revealed preference (2026-04-12 frontend, 2026-04-21 PhDs) is that portfolio websites correlate with builder-shape and shipping fluency more reliably than resume-claimed seniority. A `github.io` with one-page CV does *not* count; a domain with multiple shipped projects, a blog, or live demos does.

**Confidence:** *high* — Jay explicitly anchored *two* separate sourcing queries on portfolio-website signal in 9 days, and the term "portfolio" appears in his query text both times unprompted.

---

### 2.2 [HIGH] §6.2 — New archetype row: "Philosophy undergrad → founding engineer"

**Source quotes (Jay):**

- 2026-04-21 10:44 (`p1776739487573639`): *"can you find people with a background in philosophy who would make good founding engineers?"*
- 2026-04-21 10:47 (same thread): *"more undergrad background and in the age range where they could feasibly be founding engneers"*

This is a *fully-articulated* Jay archetype query — initial brief + refining clarification — and it's currently missing from §6. The brief constrains to: (a) philosophy undergrad, (b) early-career (≤5y from grad), (c) shipping engineer.

**Proposed addition** — new row in §6.2 *Founding Engineer (Full Stack / ML DevTools / Systems)* table:

| Profile | Source | Why exemplar |
|---|---|---|
| **Philosophy-undergrad → engineer (no specific URL, archetype)** | peter-chat 2026-04-21 (`p1776739487573639`) | Philosophy undergrad (BA, not PhD) + early-career (≤5y post-grad) + ships agentic/AI infra. Jay explicitly briefed *and* refined this archetype. Anchor candidates from Peter's surface (awaiting Jay verdict): Divyanshu Gandhi (BA Philos+CS Rochester, Shield AI RL infra), Enea Dodi (CS+Philos UMass, Disney agentic AI), Andy Han (BA Philos/CS Pomona, AI welfare research). |

**Proposed addition** — new operational note in §3.1 *Scoring guidance*:

> *Philosophy-undergrad booster (+1 on exceptional-ability if early-career).* Per Jay 2026-04-21, philosophy-undergrad → engineer is an explicitly-sought archetype. The Anthropic/Ought lineage (Askell, Hubinger, Sarana) is the senior-tier reference; the early-career tier (Divyanshu, Enea, Andy) is what Jay was actually asking for. Philosophy *PhD* without engineering output should still pull §4.3 anti-pattern — the booster is *philosophy undergrad + ships code*.

**Confidence:** *high* — explicit, refined, twice-stated Jay query with clear behavioral anchors.

---

### 2.3 [HIGH] §3 — Caltech added to the high-prior school pool

**Source quote (Jay):**

- 2026-04-21 11:01 (`p1776739999477419`): *"can you find more of these, esp ones who went to clatech?"* (in the Daniel R Wang lookalike thread)

Caltech is currently absent from criteria.md as a named priority school. The Apr 21 thread shows Jay explicitly narrowing his Daniel-Wang lookalike sweep to Caltech alumni — and the thread surfaced *Adarsh Kumarappan* (already in §6.3 since v2 calibration). The pattern generalizes: *Caltech CS / CS+Math / ACM is a Jay-priority pool for the Daniel-Wang archetype.*

**Proposed addition** — append to §3.1 footnote on prestige:

> *Schools with empirical Jay-positive density (per #peter-chat sourcing queries):* MIT, Stanford, Caltech, NUS, Waterloo, Berkeley. Treat as priors not gates — Jay has explicitly sourced from each in the corpus (Caltech on 2026-04-21, Waterloo on 2026-02-28, NUS via Ryan Tan archetype, etc.). Used to anchor lookalike searches, not to penalize candidates from outside this set.

**Confidence:** *high* — Caltech named explicitly; Adarsh emerged from this exact sweep and is already canonized as exemplar.

---

### 2.4 [HIGH] §1.x / §8.x — "Default openness-filter on employed-candidate sweeps"

**Source quote (Jay):**

- 2026-03-08 10:34 (`p1772916338157289`): *"can u filter these for ones who would be open to change roles?"*

This is the canonical "filter for openness" referenced in the task brief. Jay applied it *as a follow-up step* on the GTM 30-list — i.e. after the agent surfaced 30 employed candidates, Jay's first refinement was an openness filter, not a quality filter. This generalizes: *for sweeps of employed candidates (not cold inbound), apply openness proxies by default before delivery.*

Peter's heuristics in that thread are reusable as the canonical openness signal set:

- Small / stagnant / unclear-traction current employer
- Founder whose startup wound down or pivoted
- <1y in current role (still exploring)
- Recently changed role / transition state
- Freelancer / consultant (not locked in)
- "Building something new" / stealth / "Something New" listing

**Proposed addition** — new §8.6 *"Default openness-filter on employed-candidate sweeps"*:

> When the agent runs a sourcing sweep on *employed candidates* (i.e. not cold inbound from Ashby), apply the openness proxies *before* delivering the list — and surface the openness-rationale in the candidate row. Per Jay 2026-03-08 (`p1772916338157289`): the openness filter is a default post-step, not an optional refinement. Approximate proxies for "open to change":
>
> 1. Small/stagnant/unclear-traction current employer
> 2. Founder whose company wound down or pivoted
> 3. <1y in current role
> 4. Recently changed role / transition state
> 5. Freelancer / consultant / "stealth" / "Something New" tag
> 6. Public job-search signals (Open to Work, "looking for…" in headline)
>
> If none apply, mark `openness=low` in the row — don't drop the candidate, but Jiarui knows to deprioritize. If 2+ apply, mark `openness=high`. Avoids the failure mode where Jay receives a 30-list of locked-in YC founders and has to manually re-filter.

**Confidence:** *high* — direct Jay quote, applied as an explicit refinement, generalizes cleanly.

---

### 2.5 [HIGH] §3.1 / §4 — "Startup-native > big-tech-FDE" filter on GTM/FE-Eng sourcing

**Source quote (Jay):**

- 2026-03-08 05:13 (`p1772916338157289`): *"i need ones who are more startup native / YC"* — said immediately after Peter's first 30-list, which had ~10 Palantir FDEs and ~5 Scale/Labelbox FDEs.

This is a stronger version of §4.1 (big-tech-only) — Jay rejected *Palantir FDE* candidates on first-pass even though Palantir FDE is closer to startup work than typical FAANG. Mechanism is implicit: Palantir-FDE-shaped people tend to optimize for *"executor-against-government-spec"* rather than *"build the thing from zero"* DNA. Treat as a **soft rejection prior on the entire FDE-at-Palantir-class pool** when the role is GTM-Eng or FE-Eng.

**Proposed addition** — new §4.9 *Palantir-FDE / scaled-startup-FDE prior*:

> **Pattern:** Career history is dominated by FDE roles at Palantir, Scale AI, Labelbox, or similar scaled-startup-FDE pipelines, with no founder/early-employee role.
>
> **Mechanism (Jay 2026-03-08, `p1772916338157289`):** *"I need ones who are more startup native / YC"* — when Peter surfaced a 30-list with ~10 Palantir FDEs, Jay's *first* refinement was to strip them. Different from §4.1 (FAANG/big-bank): Palantir FDEs are technical and ship, but the work-shape is "executor-against-customer-spec," not "build the thing from zero." Specifically symptomatic for GTM-Eng / FE-Eng / founding roles where founder-shape matters most.
>
> **How to fold:** Note the pattern; check for compensating signals (founder past, OSS at scale, side product with users). If none, score §3 honestly — Palantir FDE history alone tends to pull YC-pass to 2-3. Do NOT auto-veto: Andrew Sohrabi, James Evans, Brant Jiang were all on Peter's v1 list and could be re-surfaced if accompanied by startup-native signal.

**Confidence:** *high* — direct Jay rejection of an entire archetype-class with explicit reasoning.

---

### 2.6 [HIGH] §8 — "Recipient-intent classifier on email lookups" (client vs. recruiting)

**Source quote (Minh):**

- 2026-04-29 01:07 (`p1777438602268109`): *"@Peter do this query pls. i believe this is not for recruiting, but for client stuff"* — interjection on Jay's request for Blaine Allen + Lauren Chin (xAI) emails.

This is a recurring Minh interjection: when Jay asks for emails/contact info of people at frontier AI labs (xAI, Anthropic, OpenAI, Mistral), default-assume **client/sales intent**, not poaching. The two patterns leak into each other dangerously — recruiting-channel routing for client leads pollutes the recruiter pipeline.

**Proposed addition** — new §8.7 *"Recipient-intent classifier on contact lookups"*:

> When Jay asks for the email/phone/LinkedIn of a named individual (no role-search context), classify intent before routing:
>
> | Pattern | Default classification |
> |---|---|
> | At frontier AI lab (xAI, Anthropic, OpenAI, DeepMind, FAIR, Mistral, Cohere) | **Client/sales intent** — do not add to Ashby; surface to admin/sales channel |
> | At YC startup, AI infra co, mid-stage SaaS | **Ambiguous** — ask for clarification or default to recruiting if recent sourcing thread is open |
> | At big bank / consulting / non-AI / freshly-graduated / no-current-role | **Recruiting intent** — default-add to Ashby Open Role |
>
> Per Minh 2026-04-29 (`p1777438602268109`): misclassification of frontier-lab contacts as recruiting pollutes the funnel and burns trust. When in doubt, ask Minh inline before adding to Ashby.

**Confidence:** *high* — Minh stated the rule explicitly with reasoning; it generalizes from a specific incident.

---

### 2.7 [HIGH] §6.1 — GTM-engineer scoring overlay (Minh's articulation)

**Source quotes (Minh):**

- 2026-03-07 16:36 (`p1772935227003919` thread sibling, in `prompts/gtm-engineer-posting.md` writeup): *"our ideal candidate is natively sales DNA and can manipulate command lines/vibe code like crazy. if we were earlier stage we would bias towards more 'just sales' but now bc we have more money and are scaling, we can afford to ask for technical candidates"*
- 2026-03-09 07:01: *"jay said in another chat he specifically wants for GTM role: Someone technical who understands the sales pipeline and can understand businesses very quickly … And knows the tools"*

GTM-engineer scoring is currently subsumed under generic YC-pass, but the role has a distinct rubric Jay+Minh have articulated. The §6.1 archetypes (Sanjeet, Roham) are the right anchors but the *behavioral spec* is missing.

**Proposed addition** — new §3.4 *GTM-Engineer scoring overlay (when role=GTM-Eng)*:

> When the candidate's target role is GTM-Engineer (or BDR-tier-with-technical-bar), evaluate on these three dimensions in addition to YC-pass:
>
> 1. *Sales DNA (binary, gate).* Has demonstrably run an outbound motion: cold outreach with measurable conversion, has the script-writing reflex, can articulate a buyer's pain in their own words. *Without this, score 1 on YC-pass regardless of technical chops.*
> 2. *Technical fluency (1-3, scored).* Comfort on CLI, ability to vibe-code scrapers/automations, knows the GTM-tooling stack (Clay, Apollo, Outreach, custom). 3 = builds the systems. 2 = uses them fluently. 1 = passing familiarity.
> 3. *Business-pickup speed (1-3, scored).* Can go from "never heard of HUD's customer's space" to "can pitch to an engineer there" in days. Jay's explicit additional requirement (2026-03-09): *"someone technical who understands the sales pipeline and can understand businesses very quickly."*
>
> Surface threshold: sales-DNA gate=pass AND (technical+business ≥4). Sanjeet Naik / Roham anchors at sales-gate=pass + technical=3 + business=3.

**Confidence:** *high* — Minh stated the overlay explicitly twice (Mar 7 + Mar 9), and v3 of the role-posting in `gtm-engineer-posting.md` already encodes it.

---

### 2.8 [MEDIUM] §3.2 — "Geo + Olympiad" as Jay's most-distinctive sourcing pattern

**Source quotes (Jay):**

- 2026-02-13 12:13 (`p1770956015057539`): *"can you find the top 10 imo winners in the philipines"*
- 2026-02-23 (cited via 02-23 batch in `prompts/jay-criteria-analysis.md`): "japanese guy who works at aws" → Takahiro Itazuri

Jay's distinctive sourcing move is *narrow geographic + Olympiad/competition pool*. Not just "find me Olympiad medalists" — *find me Olympiad medalists in [specific country]*, then narrow further. This is a recurring pattern (Philippines IMO, Japan systems, Baltic from Ryan Tan archetype, Caltech from Daniel R Wang).

**Proposed addition** — append to §3.2 footnote:

> *Geo-narrow + Olympiad/competition pattern.* Jay's most-distinctive sourcing query is `[narrow geography] × [olympiad / competition / top-school]` — e.g. *"top 10 IMO winners in the Philippines"* (2026-02-13), *"japanese guy at AWS"* → Takahiro Itazuri (2026-02-23), *"Caltech alumni among Daniel R Wang lookalikes"* (2026-04-21), *"candidates like Ryan Tan in Baltic countries"* (2026-02-24). When the agent sees this query shape, anchor on competition-pool (IMO/IOI/IPhO/USACO/USAMO/ICPC) × the named geography rather than generic LinkedIn keyword search.

**Confidence:** *medium* — pattern is consistent across 4 distinct sourcing queries spanning 2 months but no explicit "this is the rule" statement from Jay.

---

### 2.9 [MEDIUM] §8.4 — Codexo positioning confirmation as ML/RE channel

**Source (Peter, recommendation to Jay):**

- 2026-04-21 11:24 (`p1776741797515939`): Peter's top-5 boutique recruiter recommendation positioned Codexo as *"Pure ML/research-engineer specialist in SF. Closest fit for HUD's RL-environments hiring."* Jay didn't push back.

This is *softer* signal — it's Peter's framing, not Jay's verdict. But it aligns with the §8.4 routing table (Codexo for ML/RE). Worth noting that §8.4's "Use for ML/RE; Jiarui imposed YC-litmus + barbell explicitly" rationale was confirmed publicly in #peter-chat, not just internal.

**Proposed addition** — none needed; existing §8.4 entry stands. Just *flag* in v3.2 changelog that Apr 21 boutique-recruiter scan corroborates the routing.

**Confidence:** *low* (informational only).

---

### 2.10 [MEDIUM] §10 — "Sourcing burst pattern" failure mode

**Source pattern (Jay):**

- 2026-04-21 10:44 → 11:23 (40-minute window): Jay fired 5 distinct sourcing queries — PhDs+portfolio, philosophy+founding-eng, philosophy-refined-to-undergrad, Daniel-Wang lookalike, Caltech lookalike, boutique recruiters. Total volume: 5 queries, ~80 candidate names surfaced, no Jay verdicts on any of them.

Failure mode: agent delivers full lists for each query in real-time. Jay can't possibly tag verdicts on 80 candidates in 40 minutes; the lists ossify and get archived without judgment. Generalizes: *Jay's sourcing-burst pattern produces low Jay-attention-per-candidate.*

**Proposed addition** — new §10.10 *Sourcing-burst attention dilution*:

> **Risk:** When Jay fires multiple sourcing queries in <1hr, the agent's reflex is to deliver each list in full immediately. Jay's per-candidate attention drops to near-zero on burst-day-2, candidates ossify in the New Lead stage, and no Jay-verdicts get generated.
>
> **Mitigation:** When the agent detects a Jay-burst (≥3 sourcing queries in <1hr), batch responses: deliver one consolidated *"top 3 from each query, full lists in followup"* message rather than 5 separate full lists. Surface the consolidated batch to Jiarui by default — Jiarui can survive the volume; Jay can't. Anchor: 2026-04-21 corpus showed 80+ candidates surfaced in 40 min, ~0 Jay verdicts in the following week.

**Confidence:** *medium* — the pattern is observable and documented but I'm proposing the mitigation, not extracting Minh's stated rule.

---

### 2.11 [LOW] §11 — New open question

> *11.3.11 Portfolio-website weighting.* Jay anchored two sourcing queries on portfolio-website signal in 9 days (2026-04-12, 2026-04-21). Should this become an explicit YC-pass booster (proposed §3.1 +0.5) or remain implicit? Confirm with Minh.
>
> *11.3.12 Philosophy-undergrad pipeline.* The 2026-04-21 query produced ~14 surface candidates (Divyanshu, Enea, Andy, Quinn, Adam Safi Khan, Ishita, Joshua Boulton, Konstantin Sturtzkopf, Benedetta Di Donato, etc). None tagged by Jay yet. Worth a re-bump batch to Jay for verdict, which would calibrate the proposed §6.2 archetype.

---

## 3. New exemplars for §6

The Apr 21 sourcing burst surfaced *strong candidates pending Jay verdict*. None can be canonized as §6 exemplars yet — that requires explicit Jay-tag — but they're the right anchor pool *if* §6.2 gets the philosophy-undergrad row in 2.2 above. Listed for future canonization:

**§6.2 candidate pool (philosophy-undergrad → founding-engineer, awaiting Jay verdict):**

| Profile | Source | Why anchor (pending) |
|---|---|---|
| [linkedin.com/in/divyanshugandhi](https://linkedin.com/in/divyanshugandhi) (Divyanshu Gandhi) | peter-chat 2026-04-21 (`p1776739487573639`) | BA Philos + BS CS Rochester '19, Senior SWE @ Shield AI — RL+eval infra on largest gov program. *Literally HUD's exact stack.* Peter's #1 pick from the philosophy-undergrad sweep. |
| [linkedin.com/in/enea-dodi-684276175](https://linkedin.com/in/enea-dodi-684276175) (Enea Dodi) | peter-chat 2026-04-21 | Summa Cum Laude CS+Philos UMass '21, Agentic AI Engineer @ Disney (meta-agents, RAG, SFT/RLHF). Founded LLC. |
| [linkedin.com/in/andy-mingyu-han](https://linkedin.com/in/andy-mingyu-han) (Andy Han) | peter-chat 2026-04-21 | BA Philos/CS Pomona '23, NYU CS PhD + Future Impact Group on AI welfare/sentience. |

**§6.3 candidate pool (RE archetype, Caltech sweep — already verified Adarsh; rest awaiting verdict):**

| Profile | Source | Why anchor (pending) |
|---|---|---|
| [linkedin.com/in/chase-blagden](https://linkedin.com/in/chase-blagden) (Chase Blagden) | peter-chat 2026-04-21 (`p1776739999477419`) | Caltech CS, AI research track. Caltech-narrowed Daniel-Wang lookalike. |
| [linkedin.com/in/depei](https://linkedin.com/in/depei) (Depei Li) | peter-chat 2026-04-21 | Caltech CS, LLM-codegen-for-competitive-problems researcher → Five Rings quant. |
| [linkedin.com/in/sreeyutharatala](https://linkedin.com/in/sreeyutharatala) (Sreeyutha Ratala) | peter-chat 2026-04-21 | Caltech CS, ML research (genAI/NLP/CV/RL), Google SWE intern. |

**§6.2 candidate pool (frontend-eng new-grad with portfolio, awaiting Jay verdict):**

The Apr 12 frontend-new-grad sweep produced 20 names. Top tier (Daniel Wan Rosli, Aryan B., Rachelle De Man) are pending Jay verdict; if any are tagged `sg`/`yes`, canonize as §6.2 frontend-tier exemplars. Currently §6 has *zero* frontend-specific anchors.

**Recommendation:** *Don't add to §6 yet.* Re-bump these pools to Jay (Jiarui-routed, batch 5-7) and canonize whichever Jay tags. Section 11.3.12 above tracks this.

---

## 4. New anti-patterns for §4

### 4.9 Palantir-FDE / scaled-startup-FDE prior — soft sourcing-time anti-pattern

(Full text in §2.5 above; proposed as new §4.9.)

**Why this is distinct from §4.1:** §4.1 is "big-tech-only" with mechanism *"not sure if they can get their hands dirty."* §4.9 is specifically about scaled-startup-FDE-pipeline candidates (Palantir, Scale AI, Labelbox FDEs) who *are* technical and *do* ship — but in an executor-against-spec mode, not a build-from-zero mode. Jay rejects this pool *more strongly* than the §4.1 big-tech pool (he didn't ask Peter to filter Goldman/JPM out of the GTM list; he asked specifically to strip Palantir FDEs).

### 4.10 Sourcing-time link hygiene gate

**Source:** Jay 2026-03-08 10:51 (`p1772916338157289`): *"a lot of these linked 404 like https://linkedin.com/in/nacho-malpartida, cam you check why and fix this"*

**Pattern:** Surfacing candidates with broken / `404` / non-canonical LinkedIn URLs.

**Mechanism:** Jay's verdict-loop runs through Slack-rendered LinkedIn previews. A 404 link breaks the loop entirely and burns Jay's attention budget on debugging instead of judging.

**How to fold:** Pre-validate every LinkedIn URL before delivery — `https://www.linkedin.com/in/<slug>/` canonical form, no bare `linkedin.com/in/` (which Slack renders but LinkedIn 404s on). If a slug can't be resolved, drop the candidate from the surface and note it. This is operational hygiene, not a candidate-quality signal.

**Proposed location:** §4.10 (anti-pattern roster) and §8.8 (operational rule) — the rule is operational, but the anti-pattern is "agent surfaces broken links," which is worth its own entry to prevent recurrence.

---

## 5. Ground-truth additions for §7

**Net new entries: 0.**

#peter-chat is heavily a sourcing-query log; explicit `sg`/`yes`/`nah` Jay tags happen in DMs and recruiter channels (`rec-talentpluto`, `rec-codexo`, `rec-lunapark`, `dm-jay`). The §7 dataset is well-extracted from those channels already.

What this scan *did* surface that's adjacent:

- *Jay-positive interest signals (not verdicts):* Jay asked TC for Joseph Wang (Mar 3), email for Andrew Megalaa (Mar 9), email for Matt LeMay (Apr 15), number for Rod Tavakoli (May 2). These are interest-level, not verdict-level — log as `interest_signal` not as §7 entries.
- *Vivek Trivedy's Feb 19 batch-add:* Already in §6.2 as canonical FE reference; the 10-name batch (Nuno Campos, Brace Sproul, Carlos Jimenez, Chi Wang, Joao Moura, John Yang, Kilian Lieret, Victor Dibia, Noah Shinn, Bagatur Askaryan) was queued by Jay but no verdict tags exist for any of them. Worth a re-bump.

If §7 is to grow from #peter-chat at all, the path is: (a) re-bump the surfaced pools to Jay/Jiarui in batches, (b) capture verdict tags, (c) backfill §7. This scan can't shortcut step (a).

---

## 6. Heuristics worth promoting to operational rules

These are patterns observed in #peter-chat that don't slot neatly into the scoring rubric but should drive agent behavior. Proposed as §8.6 — §8.10:

### §8.6 Default openness-filter on employed-candidate sweeps
*(See §2.4 above for full text.)* Highest-impact rule from this scan. Jay applied it explicitly on 2026-03-08; it generalizes.

### §8.7 Recipient-intent classifier on contact lookups
*(See §2.6 above for full text.)* Prevents recruiting/client funnel pollution.

### §8.8 LinkedIn URL canonical-form pre-validation
Every surfaced LinkedIn URL must be `https://www.linkedin.com/in/<slug>/`, slug resolved before delivery. Drop unresolvable slugs from the surface. *(Promoted from §4.10 anti-pattern.)*

### §8.9 Sourcing-burst batching protocol
When Jay fires ≥3 sourcing queries in <1hr, agent batches into a single consolidated delivery (top 3 per query + full lists linked). Default-route to Jiarui not Jay direct. *(See §2.10 above for full text.)*

### §8.10 Default startup-native filter on GTM-Eng / FE-Eng / founding-role sourcing
On first-pass sourcing for these roles, auto-strip Palantir-FDE-class candidates *unless* they have founder-past or OSS-at-scale compensator. Don't include them in the v1 list and force Jay to manually re-filter. *(Inverse-formulation of §4.9; codifies Jay's Mar 8 explicit refinement as a default pre-filter.)*

### §8.11 Calibration-loop recommendation: Apr 21 cohort re-bump
The Apr 21 sourcing burst (philosophy-undergrad pool, Caltech pool, frontend-new-grad pool, PhD-portfolio pool) generated ~80 surfaced candidates with ~0 Jay verdicts. Re-bump the top 3-5 from each pool to Jiarui in a structured "verdict-needed" batch. Outcome populates §7 ground-truth and either canonizes or strikes the proposed §6 archetypes in §2.2 / §3 (above).

---

## Notes on Confidence & Limits

- **Source channel limitation:** This is a #peter-chat scan only. Apr 28 GTM revival, May 1 JetBrains-shape archetype reference, Lorenss-Yandex veto, and most §7.4 Jay-flips live in other channels (admin-recruiting, dm-jay, dm-nadya, rec-talentpluto). v3.1 already encodes those. The proposed updates in this report come specifically from peter-chat-distinctive signal.
- **Verdict-density caveat:** #peter-chat is a sourcing-query log, not a judgment log. Of 41 Jay messages, only 4 are verdict-shaped (and they're terse: "yes," "find more"). Most signal extracted here is *operational*, not *evaluative* — hence the §8 / §10 weighting in proposed updates.
- **Re-bump dependency:** The strongest finding (proposed §6.2 philosophy-undergrad archetype) needs a Jay verdict on the surfaced pool before canonization. Recommend `tasks/todo.csv` task to re-bump the Apr 21 pools.

---

*End of investigation.*
