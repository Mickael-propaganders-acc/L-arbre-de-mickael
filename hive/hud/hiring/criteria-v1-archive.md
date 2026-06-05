# HUD Hiring Criteria — v1 Draft

**Generated:** 2026-05-05 by Carnie · **Updated:** 2026-05-05 (post-Pocket Jiarui recording integration)
**Sources synthesized:**
- `peter-bot/prompts/jay-criteria-analysis.md` (Mar 5 2026 baseline by Peter — 45+ session transcripts, 23 memory files; *kept in peter-bot, no sensitive content*)
- `~/local/ehoy-data/processed/hud/hiring/2026-05-05/admin-recruiting-summary.md` (Mar 5 → May 5 fresh signals from `#admin-recruiting`) — *moved from peter-bot 2026-05-06 for confidentiality*
- `~/local/ehoy-data/processed/hud/hiring/2026-05-05/admin-recruiting-raw.jsonl` (3,323 messages, raw)
- `~/local/ehoy-data/processed/hud/hiring/2026-05-05/recruiting-candidates.tsv` (113 unique cold candidates from `recruiting@hud.so` over 90d)
- `~/local/ehoy-data/processed/hud/hiring/2026-05-05/pocket-jiarui-summary.md` + `pocket-jiarui-transcript.md` + `pocket-recording-raw.json` (Pocket recording "Singapore employment and payroll planning", 3h04m, 2026-05-01 — Minh briefing new hire on Jay/HUD operating model)
- `~/local/ehoy-data/processed/slack/dm-jay/jay-character-analysis.md` (May 6 character analysis, 9.8k words)
- `~/local/ehoy-data/processed/slack/dm-jay/preregistered-hypotheses.md` (May 6 pre-registration + verdicts)
- `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-chatlog-personality-inference.md` (research framework, ~6.6k words)
- `peter-bot/data/ashby.csv` (2,300 candidates in Ashby ATS; *kept in peter-bot, no sensitive content beyond Ashby's normal scope*)
- `peter-bot/email-templates/` (10 role-specific templates)

**Methodology:** Mar 5 baseline + 2 months of fresh signals. Revealed preferences (who got hired/rejected/advanced) prioritized over stated preferences (vibes quotes). Where revealed contradicts stated, revealed wins. Where Jay said "young, cracked, has built cool shit" — that's the vibe; this doc unpacks what those words actually map to in revealed decisions.

---

## 0. The "Jay Quote" Decoded

Jay's stated criteria — *"young, cracked, has built cool shit, evidence of exceptional ability"* — translates as:

| Vibe word | Operationalized |
|-----------|-----------------|
| **young** | Age band where they could feasibly be a founding engineer. Concretely: ≤1–4 YOE depending on role, often "class of 2025/2026", FT preferred over interns. ICPC/IOI age-skew was Jay's reason for deprioritizing those pools (Mar 21: *"its useful but the real thing is they get a lot of old ppl"*). For PhD candidates, the gate is portfolio quality, not degree. |
| **cracked** | Demonstrated unusual technical depth. Concretely: GitHub presence, published code, OSS maintainer status, top finishes in CP/olympiads, papers at top venues, shipped products. Not just degrees — *building* things. |
| **built cool shit** | Side projects / portfolio websites / OSS contributions / shipped products. Tim Kostolansky (Workshop → Thinky vesting), 0x_zhuang, Sanjeet Naik (Cactus YC X25 + ex-co-founder/CTO) all fit. |
| **evidence of exceptional ability** | Top schools (MIT, Stanford, Caltech, Waterloo, NUS, IIT) help but aren't required. Competitive-programming pedigree (IOI, ICPC, Codeforces) was a primary signal in the Mar baseline; **softening as of Mar 21**. The new emphasis: archetype-matching (find people with the same *shape* as a known-good profile). |

---

## 1. Active Roles & Priority

| Role | Priority | Status | Notable progress |
|------|----------|--------|------------------|
| **Founding Engineer (Full Stack, ML DevTools & Systems)** | HIGH | Active | Sumanth (SG-based) in offer pipeline as first FT SG hire |
| **Research Engineer, Agentic AI Evals** | HIGH | Active | Ryan Tan in Work Trial (per baseline) |
| **Senior DevOps & Infrastructure Engineer** | HIGH | Active | Docker / Firecracker sourcing; Asadullo from Naro/Luna ICPC pool advanced |
| **Frontend Engineer** | HIGH (revived Apr 20) | Active | Jay confirmed "still relevant"; Minh going through ~100 apps + YC backlog. Bottleneck: judgment, not pipeline (Lorenss: *"I don't think neither of us are good enough FE engineers to determine this programmatic[ally]"*) |
| **Research Engineer (Agentic AI Evals)** — quantified | HIGH | Active | **6 total RE headcount target, ≥3 SF-mandatory** (per Minh, Pocket May 1: *"we're hiring for six of these. Ideally, like, at least three of these are SF"*). New explicit archetype: **"JetBrains-shape" RL researcher** — deep RL-algo analysis + synthetic environment generation. |
| **GTM Engineer (Business Development Representative)** | MEDIUM (upgraded Mar 7) | Active | Now first-class role with new archetypes (Sanjeet Naik, Roham Mehrabi). Minh's framing: *"natively sales DNA + can manipulate command lines/vibe code like crazy"* |
| **Design Engineer** | MEDIUM | Active | Highest inbound volume; Apr 12 portfolio batch (Erick Watanabe, Anna Shishliakova, Wale-Durojaye Ayotomiwa, Sean, Elvin Sugianto, Naqeeb Ali Shamsi) awaiting decision |
| **Chief of Staff** | MEDIUM | Active | — |
| **Operations Lead** | MEDIUM | Active | — |
| **Open Role** | Catch-all | — | Used for sourced leads who don't fit a specific posting |

**Hiring ad geo focus (Apr 29, relayed via Jiarui May 1):** **US, Singapore, Canada only.** No India / EU / SEA broadly in ads. (Sourcing still happens globally; this is paid-ad targeting.)

---

## 2. Must-Have Criteria

### 2.1 Technical Excellence / Demonstrated Work
- **Strong projects, portfolio, side projects.** *"find ones with phenomenal projects and portfolios"* — repeated across virtually every search.
- **Open-source contributions.** Primary sourcing pool: Pokémon Showdown (92 contributors), Firecracker, Docker, cloud-hypervisor, Waterloo RL.
- **Evidence of building / shipping** — not just experience at companies.
- **Portfolio website** (especially for FE / Design Engineer / Founding Engineer-PhD-track). Apr 20 exchange: Jay opened founding-eng to PhDs *gated on having a good portfolio website*.

### 2.2 Seniority & Career Stage
- **Strongly prefers new grads / early-career.** Repeated quotes: *"Optimize for people in final year / just out of school"*, *"stop showing me founders, show new grads or mid level employees"*, *"class of 2025"*, *"<4 years of work experience"*, *"<2 YOE"*, *"<1 YOE"*, *"under 3 years"*.
- **FT > intern (explicit Apr 30).** *"yes if they do FT, not if mostly interns"* — Jerry Jiang call. Interns are a hard filter for inbound Twitter forwards now.
- **Senior allowed for systems/infra roles.** Docker maintainers, Firecracker contributors, Linux kernel hackers — Jay actively sources experienced engineers for these.
- **No founders unless distressed.** *"If you show founders show me the ones who are probably imperiled"* — doesn't want people who'll leave to start their own thing, unless their startup is failing (so HUD captures the upside of acqui-hire-grade talent).

### 2.3 Resume is Hard Prerequisite
- **No cal-block without resume.** Mar 17, even on a warm Twitter lead Minh forwarded: Jay replied *"Resume?"* / Minh: *"lol bro does not have a resume anywhere"* → cal denied. Cal time is too scarce to spend on shapeless leads, even hot ones.

### 2.4 Geography
- **Hiring ad targeting (paid):** US, Singapore, Canada — exclusive trio.
- **Sourcing (organic/Twitter/agency):** still global, with active focus on:
  - **Singapore / SEA** — NUS grads, Singapore CP engineers, Grab/ByteDance engineers; SG entity push (Sumanth/Jash/Jeff are SG-adjacent or SG-based); $15k AIE-Singapore sponsorship Apr 22 (*"For sg presence"*).
  - **Baltic countries** — *"people from Baltic countries who went to good high school and top European college"*; Latvian agency batch (mostly cut Mar 17 after process failure).
  - **Canada** — Waterloo engineers, on-visa-in-Canada/America. Arjun was Canada-based.
  - **Europe** — MIT-in-Europe, Cambridge UK, Baltic.
  - **US (especially SF)** — core team location, quarterly fly-in for remote hires.
  - **Japan** — Takahiro Itazuri archetype.

### 2.5 Pipeline Hygiene (NEW since Apr 21 — process criterion)
- **Ashby logging is now expected for advancing candidates.** Minh Apr 21: *"where have u been adding the candidates jay searches for to ashby? i don't see them anywhere?"* — only 12 candidates from Jay's bulk archetype searches actually made it into Ashby since Feb. Hundreds died in Slack threads + CSVs. **Pipeline persistence is now a hard expectation; anyone advancing without Ashby logging is process debt.**

---

## 3. Nice-to-Have Criteria

### 3.1 Unconventional Backgrounds / Intellectual Curiosity
- Philosophy majors who code (state schools fine).
- High verbal intelligence + interest in linguistics.
- Meditation / mindfulness practitioners.
- Game theory researchers.
- Pokémon / gaming interest.
- Pattern: **engineers who are intellectually interesting**, not just technically competent.

### 3.2 Specific Technical Interests (Role-Dependent)
- **RL / reinforcement learning** — research roles (Waterloo RL pipeline, Yinjie Wang archetype).
- **Rust / C++ / low-level systems** — infra roles (Firecracker, Docker, kernel).
- **Container / cloud-native** — Docker, Kubernetes, microVM (Huu Nguyen archetype).
- **AI/ML agents, agentic tooling** — research + founding eng (Ryan Tan archetype: built OpenAlita, EvalHub).
- **GTM Engineer specific:** sales DNA + technical chops + ability to vibecode + understands business pipelines (Sanjeet Naik / Roham Mehrabi archetypes).

**The real underlying signal: agent-first output velocity.** Per Minh (May 6): the YOE filters ("too inexperienced" / "too old") are *symptoms*, not the principle. The actual variable Jay tracks is how fast a candidate ships when paired with coding agents. The age/experience proxies are noisy and rationalized post-hoc — *"I think none of these objections are very principled and more rationalised from vibes"*. Minh has also observed Jay update against pure-IQ-no-experience profiles (more errors). Default heuristic: if a candidate is great with strong agent fluency, age/YOE shouldn't auto-defer them — but they likely won't be Jay's top picks at first pass. Mid-30s+ is the rough soft-defer line; surface them anyway if agent-velocity signal is strong.

### 3.3 Diversity Tracking
- Jay asked Peter to *"mark the gender of each candidate for diversity purposes"* and *"give diversity stats"* — actively tracks.

### 3.5 Stability of Personal Life *(Minh-stated, NOT Jay-stated — use cautiously)*
- **Soft preference for candidates in stable long-term relationships.** Minh's hypothesis (Pocket May 1, segs 254-258): retention crisis — *"two to three months in, people tend to go insane for various reasons. I've done statistical analysis of this... it's better to hire people who are in a long-lasting, close relationship."*
- Context: **Minh is HUD's longest-tenured employee at ~10 months** (as of May 1 2026); has observed multiple early-stage employees burn out at 2-3mo. Hypothesis: "remote psychosis" — isolation-driven attrition.
- **Caveat:** Minh-stated, not Jay-stated. Don't apply as a Jay-criterion. Use as a tiebreaker / risk-flag when Minh is final-pass screening, not as a Jay-pass filter.

### 3.4 Outreach Style (criteria for HOW, not WHO)
- **Short emails.** *"simplify the emails, make it max 3 sentences"*.
- **Title framing.** *"don't say founding eng, say senior systems engineer"* — adjusts title to be more appealing for senior candidates.
- **Advice-seeking approach for senior people.** *"email all of these a short email asking for advice scaling"* — warmth-building, not cold pitch.
- **CEO/owner email only** (NEW signal from peter-chat) — when reaching out to companies, target CEO/owner addresses, not generic info@ or recruiting@ contacts.

---

## 4. Red Flags / Rejection Patterns

### 4.1 Explicit Rejections
- **Founders** (unless distressed) — already documented above.
- **Too much experience (proxy filter, see §3.2)** — consistent <1/<2/<3/<4 YOE filters in postings. Real underlying signal is agent-first output velocity, not raw YOE — but the proxy is operationalized as a filter.
- **Empty / NA application responses** — auto-archive on `recruiting@`.
- **No-response to outreach** — auto-archive after ~7 days in "Reached Out" without reply (Shiraz Kanga case).
- **Volodymr** (Latvian) explicit *"I didn't like volodymr"* — Mar 17. Source of rejection unstated; likely vibe-based.
- **"Slop research"** — Lorenss vetoed Lei Li / Fanqing Meng Mar 17 with *"complete slop research"*; Jay didn't object → this veto is now a Lorenss-tier filter for research-eng candidates.
- **Highly creative / strongly-independent personality types** — Minh's revealed pattern (May 6): candidates whose vibe doesn't read as control-compatible tend to get filtered, even when technically excellent. *"I suspect we've rejected a few people who were great who went to Prime Intellect/OpenAI/Anthropic"*. See §6.7 for the underlying control-compatibility pattern. This is not a Jay-stated criterion; it's an observed pattern in his vibe-based filtering.

### 4.2 Implicit Patterns
- **Purely academic with no shipping** — even ICPC/IOI medalists need to also have built things; pure pedigree without portfolio is insufficient.
- **Generic backgrounds** — Jay sources very specifically (archetypes, OSS pools, niche communities). Broad "find me software engineers" never happens.
- **Mostly-intern career path** — Apr 30 explicit gate.
- **ICPC/IOI agency pools that skew old** — Mar 21 deprioritization. Pedigree itself fine; agency-sourced pool is the issue.

### 4.3 Silence as Soft DEFER (corrected from "Soft Rejection" — see §6.4 Jay Operating Model)
- **Jay-channel silence is a deprioritize signal, NOT a reject.** From `#admin-recruiting` Mar 5 → May 5: ≥9 of 20 Twitter sourcing forwards from Minh got no Jay reply. The Pocket recording (May 1, Minh briefing new hire) softens this read: silence is *"Jay's queue overflowed"*, not *"Jay said no."*
- **Comparing yes-replies vs. silence:**
  - **Yeses skew toward concrete recent-credential moves** (Tim Kostolansky vested out, 0x_zhuang ex-ByteDance, Jerry Jiang Waterloo→xAI).
  - **Silence skews toward "interesting but unverified."**
- **Revised action: Silence is recoverable.** Minh's revealed pattern: high-conviction Minh-pushes convert Jay-silence into yeses on candidates **weeks later** (Jaydeep needed 3-5 interviews, Nancy needed multiple Minh-bumps). *"Sometimes I would really bug him to get a certain candidate. This is kind of high risk, high reward."* (Minh, May 1).
- **New heuristic:** if Jay doesn't reply to a forward within 3 days, deprioritize but **keep on a re-surface list**. Re-bump after 1-2 weeks if you have conviction. Treat soft-defer as a queue overflow, not a rejection signal.

---

## 5. Source Preferences

### 5.1 Where Jay Finds Candidates (Ranked by Activity)
1. **GitHub / Open Source** — primary.
2. **LinkedIn archetype matching** — *"find 10/20 candidates like this person"*.
3. **University pipelines** — NUS, MIT, Caltech (NEW pin in peter-chat), Waterloo, IIT.
4. **Competitive programming** — IOI, ICPC, Codeforces (deprioritized but not rejected).
5. **Twitter/X** — Yinjie Wang (UChicago PhD, RL for LLMs); now the dominant inbound-forward channel for Minh→Jay reviews.
6. **Hackathon projects** — Hack the North, DevPost.
7. **Conference papers** — research roles only (NeurIPS, ICML, STOC).

### 5.2 Recruiting Agencies
- Boutique only — *"super high end"* like Integra Tech Advisors (boutique, VC-connected, engineering-focused).
- *"I care about tech talent primarily"*.
- Naro/Luna ICPC pipeline largely cut Mar 21 (only Asadullo through). Latvian agency stopped Mar 17.

### 5.3 Archetype Library (key reference profiles)

*Minh's framing (Pocket May 1): "We need more Jaideep archetypes, we need more Ryan archetypes." Archetypes are now first-class hiring targets, not just positive precedents.*

| Archetype | Profile | What Jay liked | Active as of |
|-----------|---------|----------------|--------------|
| **Ryan Tan** | NUS, AI agents at Manus AI, built OpenAlita/EvalHub | SEA + early-career + agentic builder | Mar 5 baseline; **named target archetype** (Pocket May 1) |
| **Jaideep (internal)** | HUD's own CTO/co-founder; pushed through despite Jay's initial 3-5 round skepticism. **Now exemplar — but Jay's *interview-time* assessment had him as not-strong, requiring 2 onsite work trials (more than anyone since), and Jay didn't consider him strong for the first few months.** Retrospective archetype, not initial impression. | Engineering + drive; high-conviction Minh-push converted | **Named target archetype** (Pocket May 1) — see §6.7 for interview-time judgment quality caveat |
| **JetBrains-shape RL researcher** *(NEW)* | Researcher who's done deep analysis of RL algorithms + synthetic environment generation. Reference: "as JetBrains. This is kind of an ideal candidate." | Systems-level RL thinking, not just paper-level | Pocket May 1 — RE archetype anchor |
| **Takahiro Itazuri** | AWS Japan, Firecracker maintainer, Rust/C++/kernel | Senior systems exception; OSS infra | Mar 5 baseline |
| **Huu Nguyen (whoshuu)** | Fleet AI, Docker, OSS infra | Container/cloud-native | Mar 5 baseline |
| **Edmond Wen** | Strong GitHub portfolio, Canada | Portfolio-driven sourcing | Mar 5 baseline |
| **Vivek Trivedy** | LangChain, AI/LLM tooling | LLM ecosystem builder | Mar 5 baseline |
| **R.J. Lorimer** | Docker principal SWE | Docker direct outreach | Mar 5 baseline |
| **Sanjeet Naik** *(NEW)* | Cactus YC X25, ex-co-founder/CTO (agreenably→Crowdsurf), ML/data/growth, SF | GTM Engineer template | Mar 7 add |
| **Roham Mehrabi** *(NEW)* | Sixtyfour FDE, MIT CSAIL/UCSD, serial co-founder, SF Bay | GTM Engineer template (technical FDE flavor) | Mar 7 add |
| **Tim Kostolansky** *(NEW)* | Left Workshop after Thinky acquisition (likely vested) | "Concrete recent credential move" signal | Apr 13 yes |
| **0x_zhuang** *(NEW)* | (X profile, ex-bytedance LLM type) | Ditto | Apr 17 yes |
| **Jerry Jiang** *(NEW)* | Waterloo → xAI | Pedigree-via-major-lab | Apr 30 conditional yes (FT only) |

### 5.4 Candidates Jay Picked from Groups (positive instances)
- Deep D (xAI, IIT, IOI top 100 India) — Pokémon Showdown CSV, Feb 13.
- Kumar Divya Mani (IOI 11th India, MIT ML intern) — Pokémon Showdown CSV, Feb 13. **Now in interview pipeline.**
- Yajnavalkya B (Lead ML Eng, ex-CTO, textbook author) — Pokémon Showdown CSV, Feb 13.
- Yinjie Wang (UChicago PhD, RL for LLMs) — found on X by Minh.
- Asadullo — advanced from Naro/Luna ICPC pool (only one).
- Jeff (Singaporean) — work trial $1k confirmed Mar 23.
- Jash Vira — chat granted Mar 19, likely-yes Apr 29.
- Sumanth (Singapore) — first FT SG hire, in offer pipeline, Singaporean entity work in progress.

### 5.5 Hires Made / Onboarded This Window
- **Singh Arjun** — GTM Engineer Intern, $90k/yr contractor, Mar 17 → offboarded Apr 11 (full systems sweep). **Performance-driven**: by week 2-3 had produced only a single half-ChatGPT-quality article despite Jay asking for regular updates. Jay made the call abruptly; Minh concurred (*"this would be low output if it was a uni course and we were paying him like 110k/year"*). Threshold for "output not up to par" at HUD is fast, low-friction, and uses Jay's own delivered-output yardstick (not effort or excuses).
- **Asadullo** — onboarded with Lorenss as manager.
- **Sai** — onboarded by Apr 14.
- **Sanjeet** — joining; reimbursements Mar 7 to convince him.

### 5.6 Offboarded This Window
- Arjun (Apr 11), Kaiyuan, KV Krishnan, Govind, Dylan Bowman (account deleted), possibly Jeff and Nabil.

---

## 6. Decision-Making & Process

### 6.1 Where decisions actually happen
- **NOT primarily `#admin-recruiting`.** Only 45 Jay messages in 2 months. Channel has shifted from "Jay-driven sourcing" to "Minh forwards inbound + Twitter, Jay greenlights or ignores." Real decisions live in:
  - DMs (Jay never DMs Peter — but other DMs to Minh likely contain content)
  - Ashby itself (12 advancing candidates)
  - "Second talent channel" Jay referenced Mar 23 (we haven't sourced this — see §8 clarifying questions)
  - **In-person / live calls** — *"Jay gets on a 15-minute call. It's like, are some of the candidates bad or not?"* (Pocket May 1). Once Jay's in front of a candidate live, the verdict comes fast.
- **`#peter-chat` is more active** (589 messages Mar 5 → May 5; Jay 42, Minh 214, Peter 320).
- **Jay-Peter and Minh-Peter DMs are dormant** (`is_dormant: true`, never used). All hiring talk is in `#peter-chat` or face-to-face.

### 6.4 The Jay Operating Model *(NEW — derived from Pocket May 1)*

*This is a synthesis of how Jay actually operates as a hiring decision-maker, derived from Minh briefing a new hire on day 1. All quotes Minh-narrating-Jay; Jay was not in the recording.*

1. **Jay is genuinely hard to get a response from.** *"It is very hard to get a Jay response. Yeah. Oh, I know. Always."* This is broadcast as load-bearing onboarding context. Plan for latency, not punctuality.
2. **Reputation does NOT compound. Status is recomputed each interaction.** *"He has a bad memory. So if you've previously done good stuff, you think you're good — you're not."* Implication for hiring: candidates whose past credentials Jay liked don't automatically advance later — each touchpoint resets. **Bottleneck-clearing >> past-good-work as currency.**
3. **Jay's response mode for candidates is binary: 15-min verdict, or indefinite latency.** Once a candidate is in front of Jay live, decision comes fast. The slow part is always *getting* to that live moment. Minh having to push Jaydeep through 3-5 interviews wasn't because Jay needed convincing each time — it was each push being a re-attempt to schedule Jay's 15-min attention budget.
4. **High-conviction Minh-pushes convert silence into yeses.** Jaydeep and Nancy are both "Jay-initially-cool, Minh-pushed-through, now-positively-regarded" cases. The mechanism: Minh repeatedly re-surfaces the candidate until Jay grants the 15-min sync, then Jay decides. **High-conviction filter: Minh believes the candidate is strong AND is willing to push 3-5 times.**
5. **For unblockable decisions, decide without Jay and inform after.** AIE Singapore sponsorship case study: Jay went silent for ~2 weeks; Minh unilaterally moved forward ("we're moving forward with brand sponsorship"). Jay didn't object. **Pattern: when Jay can't decide, decide without him, then close the loop.**
6. **Jay context-switches rapidly. Sync-pulse, not async-multi-round.** Minh's stated coping strategy (seg 126): *"either you should structure things so that you don't need his feedback or get it all one shot, like get it all right."* Multi-round async with Jay does not work; one-shot bulk-update does.

**Operational implications for the recruiting flow:**
- Treat Jay's silence as queue-overflow, not rejection (§4.3 corrected).
- For candidates Minh has high conviction on: re-bump 1-2 weeks after Jay-silence, up to 3-5 attempts.
- For candidates Minh is neutral on: drop after first silence; budget Jay-attention for high-conviction pushes.
- Bundle decisions for Jay one-shot rather than asking for incremental feedback.
- Empower a non-Minh second pusher (the new hire) so Minh isn't the SPOF for the bottleneck-clearing role.

### 6.2 Decision Roles
- **Jay (CEO)** — final yes/no on pipeline-stage decisions, archetype direction, geo strategy, comp ceilings.
- **Minh** — filter / translator / integrity layer. Does sourcing translation, Ashby logging, candidate communication, work-trial reviews, "is this candidate worth Jay's time?" gating.
- **Parth (CTO/co-founder)** — technical interviews (Konstantins call), Latvian-batch closure, EP/entity legal questions for SG hires.
- **Lorenss** — process formalization, candidate outreach, "slop research" veto, manager assignments (Asadullo).
- **Jaideep** — broader management; leans operations.
- **Jiarui** — relays decisions Jay makes verbally (Apr 29 / May 1 batch).

### 6.3 Communication norms
- **Short emails.** Max 3 sentences.
- **Title-framing flexibility.** Adjust posting titles to appeal (founding eng → senior systems engineer for senior pitches).
- **CEO/owner-only outbound contacts** for company-sourced leads.
- **Resume required before any cal-block.**
- **Archive after ~7 days no-response** in "Reached Out" stage.

### 6.5 Comp Reality (NEW — Pocket May 1; corrected May 6)
- **Posted vs. real comp gap is moderate (~30%), not extreme.** *Earlier draft overstated this — corrected per Minh May 6.* Concrete example: Jerry Jiang offer was **$180K posted vs. ~$165K base + discretionary actual** — about a 10-15% structural delta on a single offer, with the discretionary component shown as if guaranteed in posting. Pattern across hires: posted-to-realized comp gap typically ~30%, not the larger gap suggested earlier.
- **Market context (new-grad RE):** Fleet up to **$300K**, ETH up to **$250K**, HUD ~$155-180K range. Delta to comparable employers: **$60-120K** for top-of-market candidates with multiple offers.
- **Strategic constraint Minh acknowledges:** *"I think it's like we want a top market talent with a low market range. That's what we want. Everyone wants that. You have to get that consistently."* (Pocket seg 306). HUD pattern: high-bar talent at compressed comp band — Minh frames Jay as *"essentially elitist"* on talent quality but resistant to paying top-of-market for it.
- **Action implication for the inbound triage:** when a candidate has a competing offer at SF-comp-band, expect HUD's offer to underperform. Conversion rate on US-coast candidates with multiple offers is structurally lower than on SG/non-coast candidates. Comp-disclosure proposal *deprioritized per Minh May 6* — strategic stance is intentional, conversion drag accepted.

### 6.6 Posting Hygiene Issues to Audit
- **Visa-sponsorship language errors** historically present on postings (one instance documented to have *"reduced the pool significantly"* per Pocket seg 123). Audit all live postings.
- **Salary-vs-discretionary opacity** in postings (see §6.5).
- **Email domain split (`hud.so` vs `hud.ai`)** causing vendor confusion 3+ documented times. Migration is ~1 day of work; not yet prioritized.

### 6.7 Jay's Interview-Time Judgment Quality + Operational Personality (UPDATED May 6 from chatlog character analysis)

*This is the most important calibration finding from the May 6 review pass. It significantly reframes how to weight Jay-stated criteria versus revealed signal. **Operational goal of the criteria document is to maximize P(Jay says yes │ candidate passes filter)** — NOT to maximize hire-quality. Hire-quality is downstream of structure that's outside this document's control.*

**Source documents:**
- `~/local/ehoy-data/processed/slack/dm-jay/jay-character-analysis.md` (9,800-word forensic analysis, 12 pre-registered hypotheses)
- `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-chatlog-personality-inference.md` (research framework, 6,600 words)

#### 6.7.1 Core observation: interview-time judgment is structurally noisy

**Jay's interview-time assessment of candidates is empirically a noisier signal than his post-hoc archetype formation.** Two clean in-DM cases:

- **Jaideep** (now CTO/co-founder, named target archetype, exemplar reference): Jay's interview-time read was that Jaideep was *not* a strong candidate. Required 2 onsite work trials (more than any candidate since). For the first few months of his tenure, Jay did not consider him a strong performer. Jaideep is now the canonical positive reference for future hires.
- **Sarthak** (May 6 finding from corpus): 2025-07-10 *"sarthak is good"* → 2025-09-12 *"we're prob going to fire sarthak"* → 2025-09-24 *"We're about to fire sarthak"*. Two months from "good" to "fire." The clearest in-DM enthusiasm-to-fizzle case.
- **Empirical confirmation (May 6 question pass):** the agentic-hires-as-symptom hypothesis holds. Both prior FT founding engineers gone. All ~6 part-timers gone. Jay's stated-best-hire Minh Pham Cong (IOI medalist) declined the FT offer. *Even Jay's most-validated picks don't retain.* The retention failure mode is structural (downstream of hiring), not selection-failure.

**Structural blindspot for Minh:** Jaideep is mentioned only 2 times in 14 months of the Minh-Jay DM. Jay's calibration revisions on candidates **live outside this DM channel** (in-office, voice, with cofounders). Sarthak appears because he was being actively fired during the corpus window; Jaideep's revision happened earlier and quietly. So Minh has *under-observation of Jay's misses*. The channel where Minh would catch Jay revising himself is the same channel Jay uses for terse decision-output, not for processing.

#### 6.7.2 The dropshipper / volume-over-quality trait (NEW May 6 — Minh-named)

Minh's framing (2026-05-06 SGT): *Jay is "very dropshipper" — volume and quantity over quality.* He has never been heard requesting higher product/output/data quality, only higher volume of output. This is the **unifying trait** that explains:

- The **agentic-hires preference** (volume of headcount, low-touch onboarding, no feedback infrastructure)
- The **data-vendor middleman pivot** (volume of data without QA investment; intern Nancy confirmed no time saved QA-ing vendor output vs. doing it in-house)
- The **no-formalized-QA workflow** ("contractors vibecoding with Claude + us stumbling around")
- The **criterion fluidity** (volume of candidates over precision of bar)
- The **competitive positioning** (HUD in bidding war with low-to-mid tier providers; counterexamples: Andon Labs, Hermes Agent, both of which sell unique differentiated data with no competition)

*Implication for screening criteria:* Jay's revealed yes/no function privileges *signals of volume capacity* (output speed, agentic autonomy, willingness to ship without polish) over *signals of differentiation/quality* (deep technical specialization, deliberate craft, slow-but-correct work patterns). To predict Jay-yes, weight the former. *(Note: this likely diverges from what produces durable HUD hires, but predicting Jay-yes is the operational target here, not predicting hire success.)*

#### 6.7.3 Communication style (from May 6 forensic analysis)

**Big Five (LLM-bias-corrected, channel-conditional):**
- Extraversion: ~65th percentile (socially fluent but reserved; long quiet periods; minimal personal disclosure)
- Agreeableness: ~40th (blunt, low validation; care expressed in actions not language)
- Conscientiousness: ~50th *bimodal* — high decision-velocity, low paperwork conscientiousness
- Openness: ~65-70th (commercial-leverage frontier yes; heuristic-locked priors elsewhere e.g. *"Apart is a meme"*)
- Neuroticism: ~25th (the most defensible inference — bounded variance even across the Sept→Oct cliff and Apr 29 escalation)

**Decision style:**
- Avg 6.6 words/msg; only 1.6% contain explicit reasoning markers (`because/bc/since`)
- 33.4% of msgs ≤3 words; 52.2% ≤5 words
- Decision tags Jay actually uses: `sg` (sounds good), `yes`, `kk`, `nah`, `pass`, `mid`, `t1`, `not t1`, `L`, `joever`, `based`, `sick`
- *"Criteria is obvious"* (2026-04-29) is the apex case of Jay defaulting to declared-self-evident rather than explicating. He genuinely believes his criteria are obvious; the criterion-mismatch with reality is invisible to him.
- **Pushback updates ARE possible (Q6 May 6) but require face-saving framing.** Bald disagreement gets ignored or deflected; reframed pushback (e.g., "X candidate matches the Y archetype you mentioned earlier") can land. Operational: when surfacing a candidate that contradicts a prior Jay-stated criterion, anchor the framing to *another* prior Jay-stated criterion the candidate matches.

**Cultural calibration:** Jay is 2nd-generation Indian-American. American startup-founder register applies, NOT South Asian high-context softening. *(Earlier draft hypothesized Storti softening pattern; H2 in the May 6 character analysis empirically refuted this — only 5.9% of Jay's `yeah/ya/yes` openers carry contradictions. Jay's agreements are mostly real agreements, read at face value.)*

#### 6.7.4 Trust map (revealed)

- **High trust:** Singapore office incorporation, internal AI tooling builds (Sixtyfour, Attio, peter-bot), hiring funnel ownership, O-1 visa coordination, financial discretion up to ~$10-20K thresholds.
- **Low trust (explicit):** customer-facing sales (*"you are v bad at pitching"* 2026-04-24), candidate decision authority (he runs first round on everyone), salary anchoring, strategic pivots.
- **Implication for screening agent:** the agent's verdicts are inherently in the "trust-high" zone (operational/tooling) so Jay is more likely to defer to a well-structured filter than to a vibe-pitch. Lean into structure.

#### 6.7.5 Adjacent observation: control-compatibility filtering

Minh has observed (May 6) that some technically-excellent candidates have been filtered out who don't *vibe* as control-compatible. These candidates often subsequently land at Prime Intellect, OpenAI, or Anthropic. Per Minh, the design-engineer search is one example — Jay rejected several candidates Minh sent who *did* design seriously, with the stated reason being "not excited enough by their craft," but Minh's read is that highly-creative independent personalities have a separate vibe-mismatch happening underneath.

This control-compatibility filter is:
- *Not* explicitly stated as a Jay-criterion
- Observed in revealed rejection pattern + Pocket May 1 framing
- Probably contributes to the interview-time-judgment-noise: Jay's proxy includes a "will take direction" component that filters out high-variance creative candidates who might be exemplars

*Recommended treatment:* note candidates who get through Minh's filter on technical merit but might trigger Jay's vibe-mismatch on this dimension. Don't auto-defer; flag for awareness so Minh can position the candidate's framing accordingly when surfacing.

### 6.8 Operational Meta-Strategy: Batch-and-Decide (NEW May 6)

Derived from the chatlog analysis: Jay does not give long-form structured feedback when asked, and treats the request itself as evidence of misalignment. **The right meta-strategy is batch-and-decide:**

1. **Bundle 5-10 candidates into a single ranked surface** rather than asking for incremental feedback per candidate.
2. **Accept 1-2 sentence verdicts as the maximum signal.** Don't expect mechanism in the rationale.
3. **For high-conviction candidates Jay defers on:** re-bump 1-2 weeks later. The high-conviction-Minh-push pattern (§6.4) converts silence into yeses on candidates 3-5 attempts later. No formal trigger threshold; case-by-case.
4. **For unblockable decisions:** decide without Jay and inform after (the AIE Singapore sponsorship pattern — Minh moved forward, Jay didn't object).
5. **When pushing back on Jay's read:** anchor to Jay's *prior-stated criteria* the candidate also matches. Face-saving framing makes updates possible (Q6 confirmed).
6. **Pre-empt the "insufficient output" accusation** by maintaining visible queue depth: keep 5-10 candidates always-available-for-Jay-to-pick-from so when bottlenecks happen, the accountability arrow points at Jay's queue, not Minh's funnel.

This is the *operational* lens for the criteria document. The *content* lens (what makes a candidate Jay-likely-yes) is in §6.7.

---

## 7. Inbound Backlog Snapshot (recruiting@hud.so, last 90d)

113 unique cold candidates emailed `recruiting@hud.so` in the last 90 days (filter: real humans, not Calendly/Greenhouse/system mail).

**Top of recent stack** (sample of last 10 cold inbound, May 5 → Apr 26):
- Sai Sumanth Yalamarty — *"Interested - Work"* (16-msg thread — already engaging, may already be in pipeline)
- Yusif Hacıyev (Baku Engineering U.) — *"4 Years Building Projects – Excited to Contribute"* (9-msg thread)
- Claudia (hyper-talent.com) — *"Re: Still hiring a Design Engineer?"* (recruiting agency pitch)
- Atin Kumar Singh (UC Davis) — application follow-up
- Rhett Lindsey — *"Checking In - Recruiter opportunity at Hud"* (recruiter outreach)
- James Taggart — *"Applying for Senior Software Engineer"*
- Jack Doyle — *"Applying for Machine Learning Engineer"*
- Rahul Wagh — *"Full stack engineering role at HUD"*
- Saloni Oswal — *"Looking for opportunities"*

Full list at `~/local/ehoy-data/processed/hud/hiring/2026-05-05/recruiting-candidates.tsv` (113 rows).

**Triage axes (proposed):**
1. **Stated role match** — does their email mention a specific HUD role? (Many use generic "looking for opportunities" — these go to bottom of pile.)
2. **Has portfolio link** — GitHub / personal site / portfolio website surfaced in initial email or signature.
3. **Geo match** — US / Singapore / Canada (matches paid-ad targeting; sourcing still global).
4. **Career stage** — student / new grad / <4 YOE preferred for non-systems roles. FT only (no interns).
5. **Recent-credential move** — vested out of big lab, left founding role, transferred to top program. Strong yes-signal.
6. **Recruiter / agency** — Claudia / Rhett — separate triage track (some Jay would entertain, but Naro/Luna and Latvian both got cut; Integra Tech Advisors-tier only).

---

## 8. Answered Questions (Minh, May 6)

*All 15 prior open questions answered. Originals preserved with answers inline. New questions surfaced from the May 6 pass at §8.5.*

### About Jay

**Q1. Why was Arjun Singh offboarded Apr 11?**
*A:* Performance. Jay asked for regular updates; by week 2-3 Arjun had produced one half-ChatGPT article. Jay called it abrupt but Minh concurred (low output for $110k/yr equivalent). Threshold for "output not up to par" is fast and uses delivered output, not effort/excuses. → Captured in §5.5.

**Q2. Vedansh's work trial outcome (ended Mar 25)?**
*A:* No. Did not advance after work trial. Reason unstated; default is recruiter-source-as-usual.

**Q3. "Second talent channel" Jay referenced Mar 23?**
*A:* It wasn't a separate Slack channel. The pattern is more nuanced: Minh's revealed top performers (cofounders excluded) tend to be people Minh knows personally and knows can produce HUD-quality work, even when Jay doesn't "like the vibes" at first interview. So the "second channel" is functionally Minh's personal network + revealed-quality filter, applied via the high-conviction-push workflow. → Reframed in §6.7 as "Jay's interview-time judgment is noisy; Minh's vouching + work-trial survival is the load-bearing signal."

**Q4. ICPC/IOI "old people" objection — hard filter or tilt?**
*A:* Tilt, not principled. Mid-30s+ is the rough soft-defer line, but if the candidate is great, surface them — they probably won't be Jay's top picks but shouldn't be auto-deferred. The real underlying signal is *agent-first output velocity*. The "too inexperienced" and "too old" objections are symptoms-of-vibes, not principled filters. Jay has also updated against pure-IQ-no-experience profiles (more errors). → Captured in §3.2 + §4.1.

**Q5. Founding eng × PhD — what does Jay want in a portfolio?**
*A:* Hard to specify cleanly because Jay's stated criteria don't match revealed picks. Per Minh: Jay says he wants someone *"really good at and excited by their craft"* (design-engineer example: he didn't want candidates who "kinda just did design for a bit"). But there's an underlying control-compatibility filter — highly creative independent personalities often get filtered out, even when technically excellent (some have gone to Prime Intellect / OpenAI / Anthropic). → See §6.7 control-compatibility note.

**Q6. Caltech as new explicit pin — 2026-specific or always there?**
*A:* Not Caltech-specific. Jay is essentially elitist on talent: he wants "the best," with a pattern of trying to pay mid-to-upper-mid market range for that quality. Caltech is one instance of "top program" pin, not a unique addition. → Captured in §6.5.

### About process / pipeline

**Q7. Ashby as source of truth for advancing candidates?**
*A:* Refresh Ashby first — the current state needs cleanup before it can be the canonical record. For now, when triaging the inbound backlog, just flag a candidate's *current* stage (Ashby or otherwise). Once Ashby is refreshed, lock it in as the source of truth.

**Q8. Stance on candidates from competitor labs (xAI, Anthropic, OpenAI)?**
*A:* No special sensitivity — Minh expects we won't actually get many. Don't add competitor-lab as a filter dimension.

**Q9. SG comp bands for non-Founding-Engineer roles?**
*A:* As-of-now, just doing listing-based triage to see how the filter performs. Comp bands will be calibrated case-by-case as actual candidates surface and offers get made.

### About process / pipeline (Pocket-derived)

**Q12. Posted vs. real comp — fix or live with?**
*A:* Live with. Comp-disclosure proposal *deprioritized*. The strategic "top market talent at compressed comp range" stance is intentional. Conversion drag accepted. Also: corrected the gap magnitude — it's ~30%, not the larger gap suggested earlier (Jerry: $180K posted, ~$165K base+discretionary). → §6.5 updated.

**Q13. High-conviction Minh-push trigger threshold?**
*A:* Very case-by-case; Jay never likes giving formal ranges, so Minh doesn't either. No formal trigger — the decision is made on-the-spot per candidate. *§6.4 already documents the empirical pattern ("high-conviction Minh-pushes convert silence into yeses") which is sufficient operational guidance without forcing a rule.*

**Q14. Should the new hire (Jiarui?) be empowered to push candidates? Should *I* (the recruiting agent) be empowered?**
*A:* All. Triage all 113 cold inbound (start with last 90 days, deep-scrape later if useful), and the agent can push too. → Operational scope expanded.

**Q15. Steph's status — effectively hired or work-trial limbo?**
*A:* Still limbo. Minh meeting her tomorrow; she may do events planning for HUD during AI Engineer Singapore in a week. Worth mentioning her status when relevant, but prioritize individual applicants over her case in triage. Underlying pattern: Jay tilts elitist on non-technical hires too — if not Ivy/Olympiad-tier, the bar gets harder.

### About the inbound backlog itself

**Q10. Triage all 113 or only role-named candidates?**
*A:* Triage all. Generic "looking for opportunities" candidates can still be valuable; surface them and apply the standard filter rather than auto-rejecting on missing role.

**Q11. Recruiter/agency pitches (Claudia, Rhett) treated separately?**
*A:* Just flag their current stage when surfacing. Don't pre-route into a separate path; the regular filter handles it. (Boutique-only pattern from §5.2 still holds for agency engagement; this is just about how to handle the inbound queue.)

---

### 8.5 New questions surfaced May 6 (open)

During the May 6 answer pass, the following gaps emerged that warrant dedicated future investigation:

**Q16. The 2025-08/09 → 2025-10 communication cliff in the Minh-Jay DM. CLOSED May 6.** Sept→Oct cliff was *bilateral* (-57% Jay outbound, -58% Minh outbound, proportional). Both downshifted together rather than Minh withdrawing first. Minh's stated update against tight-loop strategy is real but mutual. The structural cause: Jay's feedback specificity (1.6% reasoning markers across the corpus) makes tight-loop comms low-utility for both sides. *Operating model has not improved — the "criteria is obvious" Apr 29 exchange is the most-recent confirmation that the gap is structural.*

**Q17. The 2026-02 rebound trigger. CLOSED May 6.** Unambiguously Jay-side, *Series A driven*. Jay re-engaged 2026-02-02 02:04 SGT with *"look into hiring etc"* immediately followed by enrolling Minh in Sixtyfour, Attio, peter-bot scaling demands (*"5x more openclaws"* 2026-02-06 23:24). The trigger was capital-fueled scaling, not a relationship reset.

**Q18. Control-compatibility filter — quantify. PENDING.** May 6 character analysis surfaced corroborating evidence (vibe-rejection of strong-creative candidates, some going to Prime Intellect/OpenAI/Anthropic) but did not quantify rate. To be addressed in the recruiter-channel + #peter-chat scrape (May 6 Phase 2).

**Q19. Jaideep meta-pattern frequency — partial. CLOSED partially May 6.** *In-DM:* Sarthak is the second clear case ("good" → "fire" in 2 months Jul-Sep 2025). *Outside DM (per Minh May 6):* high attrition rate, both prior FT founding engineers gone, all ~6 part-timers gone, Jay's stated-best-hire (Minh Pham Cong, IOI medalist) declined FT. Pattern is *Jay-approves-then-fizzles* dominant; *Jay-cool-then-warm* (Jaideep style) is the rarer case. The Jaideep meta-pattern is likely *the exception*, not the rule — update §6.7 reframe accordingly: don't optimize for "Minh-vouches-then-survives"; that's high-effort path. Optimize for "Jay-likely-to-say-yes-now" because retention is downstream of structure outside this filter's control.

**Q20. Recruiter-channel signal (NEW May 6, pending).** Recruiters in `#rec-codexo`, `#rec-lunapark`, `#rec-paraform`, `#rec-talentpluto` periodically ask for *exemplar profiles*. When Minh/Jay/someone else responds with example links, those are high-fidelity revealed-preference data. To be extracted by Phase 2 scrape and folded into §5.3 archetype library.

**Q21. The "agentic hires" framing as symptom (NEW May 6, conceptually closed).** *"Any startup that really wants agentic hires is actually a red flag compensating for inability to provide productive structure"* (Minh, May 6). Empirically supported by HUD's high attrition rate. Operational implication: this filter selects FOR people who tolerate Jay's structure gap, not FOR people who'd be best hires given proper structure. The criteria document operates within this constraint — we're optimizing Jay-yes prediction, not hire-quality — but the meta-context is logged here for future strategic reconsideration.

---

## 9. What I'm NOT Confident About

Calling out my own uncertainty so you can correct it:

- **The "young, cracked, built cool shit" mapping in §0** is my interpretation. You've spent more time with Jay; if any of those translations feel off (especially "cracked" — that's a vibe word), please correct.
- ~~**Silence-as-deprioritize** in §4.3~~ — *now corrected to "Silence as Soft Defer" based on Pocket May 1.* Confirmed pattern: high-conviction Minh-pushes convert. Trigger threshold is case-by-case, no formal rule (Q13 answered May 6).
- ~~**Pipeline persistence requirement** in §2.5~~ — *partially deferred per Q7 answer May 6.* Ashby needs refresh before it can be the canonical advancing-stage record. Once refreshed, lock it in.
- **The GTM Engineer archetype shift** is the biggest ROLE-level change in the window (Mar 7). My read is that this is now first-class, but it could also be a "still figuring out" role that hasn't crystallized. The Arjun offboard (Q1 answered) reinforces that GTM-Eng-as-intern-tier didn't work; the archetype now skews senior (Sanjeet/Roham profile).
- **Stable-relationship preference (§3.5)** — your hypothesis from the Pocket recording. I've added it as a Minh-stated soft criterion explicitly NOT a Jay-criterion. Flag if I should remove or sharpen it.
- **Speaker attribution in the Pocket transcript** — no diarization, all "Jay-quotes" are Minh narrating Jay. The Jay Operating Model in §6.4 is therefore Minh's *model* of Jay, not Jay's first-person words. High signal but explicitly second-hand.
- **§6.7 "Jay's interview-time judgment is noisy" is based on N=1 strong case (Jaideep) + Minh's general impression.** Need to test against more cases (Q19). If it holds: massively reframes how to weight Jay-stated archetype criteria. If it doesn't: §6.7 should be softened to "Jaideep was an exception, not a pattern." The character-analysis subagent run (May 6) should produce data on this.
- **§6.7 "control-compatibility" filter is observation-level, not validated.** Minh's hypothesis (May 6) that highly-creative independent personalities get vibe-mismatched out, with the observation that some go to Prime Intellect / OpenAI / Anthropic. Quantification pending (Q18). Until then, treat as a Minh-stated heuristic, not a Jay-criterion.
- **Comp gap magnitude in §6.5** is now "~30%" based on the Jerry Jiang single data point (May 6 correction). Earlier draft suggested a much wider gap. The Jerry number could itself be unrepresentative — we should re-examine across the actual offers made if the gap matters operationally for triage.

---

## Appendix: File Locations

| Artifact | Path |
|----------|------|
| This file | `ehoy/hive/hud/hiring/criteria.md` |
| Mar 5 baseline (Peter analysis) | `peter-bot/prompts/jay-criteria-analysis.md` |
| Admin-recruiting summary (Mar 5 → May 5) | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/admin-recruiting-summary.md` |
| Admin-recruiting raw JSONL | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/admin-recruiting-raw.jsonl` (3,323 messages) |
| Recruiting@ inbound candidate list | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/recruiting-candidates.tsv` (113 rows) |
| Pocket Jiarui (May 1) transcripts | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/pocket-jiarui-{summary,transcript}.md` |
| Minh-Jay DM full export | `~/local/ehoy-data/raw/slack/dm-jay/2026-05-06_full_export_D08KU4L9YKB.json` (8 MB) |
| Minh-Jay DM markdown timeline | `~/local/ehoy-data/processed/slack/dm-jay/minh-jay-timeline-full.md` (897 KB) |
| Per-month splits | `~/local/ehoy-data/processed/slack/dm-jay/by-month/{YYYY-MM}.md` |
| Jay character analysis (May 6) | `~/local/ehoy-data/processed/slack/dm-jay/jay-character-analysis.md` |
| Pre-registered hypotheses + verdicts | `~/local/ehoy-data/processed/slack/dm-jay/preregistered-hypotheses.md` |
| Quant stats | `~/local/ehoy-data/processed/slack/dm-jay/quant-stats.md` |
| Chatlog inference research framework | `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-chatlog-personality-inference.md` |
| Ashby export | `peter-bot/data/ashby.csv` (2,300 rows) |
| Email templates | `peter-bot/email-templates/` |
| GTM Engineer profiles | `peter-bot/gtm-engineer-profiles.md` |

---

*Draft v1 — to be iterated based on Minh's clarifying-question answers and inbound-triage feedback. Next step: triage the 113 cold inbound against this criteria draft, surface the top ~10–20 for Jay's review, archive the rest.*
