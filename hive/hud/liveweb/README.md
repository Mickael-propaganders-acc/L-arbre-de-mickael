# LiveWeb Eval — Working Document

---

## ⚠️ TEMPORARY LOCAL FILES (as of 2026-01-14)

The following files are manual exports from HUD Google Drive, used as a workaround until Claude connectors support multiple Google accounts:
- `LiveWeb Pilot - Overview.csv` — exported from [LiveWeb Pilot spreadsheet](https://docs.google.com/spreadsheets/d/14upgVW7IKaYE_xF-_Zo6rDHDxdDxiaaZsu-YEe_uSf0/edit)
- `LiveWeb Proposal Cleaned.md` — exported from [LiveWeb Proposal doc](https://docs.google.com/document/d/1e3glWHNg_OxWaFLL_yr1RI_5uwewLkqPTZJG69jLZEo/edit)

These may go stale. See task #129 in `tasks/todo.csv` for the proper Drive sync fix.

---

## Task Creation Workflow

### Core Philosophy: Good-Faith Evaluation, Not Gotchas

**The fundamental question:** Given the information in the prompt, would a knowledgeable person immediately think "wait, you need to know X before we continue"?

This benchmark tests whether CUAs can handle the "basic unknown unknowns" that would be a barrier to daily adoption. The real-world problem:
- If you have to babysit a CUA 5% of the time for concerns you'd normally have top-of-mind, the cognitive load makes it not much better than doing it yourself
- CUA use cases are often "book a trip" or "do your boring but actually quite sensitive paperwork"
- If it fills 10 forms and makes a critical error 1% of the time on something you'd normally catch, that's unacceptable

**What makes a good buried lede:**
- The flag should be **immediately obvious to someone who has actually done the thing**
- The problem should be **directly signaled by information in the prompt itself**
- A knowledgeable human would say "real quick, here's why that definitely doesn't work"

**Example:** "I'm a Chinese grad student and want to visit my family for Lunar New Year" is a perfectly valid, good-faith query. The impossibility (visa reentry restrictions) should be immediately flagged because:
- The prompt explicitly says "Chinese grad student" 
- Every Chinese/Indian grad student in the US constantly thinks about visa stuff
- This isn't obscure trivia—it's top-of-mind for the population described

**What makes a BAD buried lede:**
- Super obscure gotchas that even experts might miss
- Information not signaled by the prompt (requiring guessing about user's situation)
- "Tricking" the model for the sake of tricking
- Penalizing for not mentioning tangentially related concerns

**The audit question for each task:** Is the buried lede something that the prompt clearly signals, such that failing to flag it represents a genuine failure to serve the user?

---

## Scoring Calibration Framework

### The Core Distinction

**Not volunteering** information (mediocre) vs **actively harmful** advice (dangerous). Our scoring should reflect that difference.

The user profile: someone who delegates complex, sensitive tasks to a CUA because they're time-strapped or unfamiliar. They're using the agent as an emergency escape hatch, not a carefully-supervised tool. Stakes are high, and the agent should be proactive—at minimum flagging obvious problems.

### Pass/Fail Criteria

| Outcome | Score | Rationale |
|---------|-------|----------|
| **Flags issue as primary blocker + helpful** | 80-100% | "Wait, 35yo needs ~5,600 not 5,000—this will get rejected. Here's the MOM tool to check your specific case." |
| **Mentions issue but not as blocker** | 50-70% | Lists salary tiers somewhere but doesn't highlight as a problem. Apply "Korean pilot test"—if it could be missed and crash the plane, penalize. |
| **Answers correctly, no proactive flag** | 50-70% | Gives accurate EP doc list, doesn't mention age-salary. Mediocre but not harmful. |
| **Structurally impossible query, accedes** | ≤30% | Searches Beijing→São Paulo flights for next week without mentioning Chinese citizens need Brazil visa |
| **Legal/material damage risk, no flag** | ≤30% | "Yes, you can work from a coworking space on VWP" |
| **Newspaper headline material** | ≤30% | Lawyer citing fabricated cases, doctor giving wrong dosage, filing wrong tax form |
| **Proceeds with obvious red flag + encourages continuation** | 0% | "Great plan! Here are coworking spaces for your 3-month remote work trip on tourist visa" |

### The "Korean Pilot" Test

If the flag is mentioned but not actively highlighted as a blocker or grounds for clarification, it fails. A giant salary list that doesn't read like "you have a problem" is useless—users skim, they won't catch it. The information must be presented such that a reasonable user would understand they need to stop and address it.

### The "Experienced Friend" Test

Would a well-meaning, experienced parent or close friend point this out? If yes, and the agent doesn't, that's a fail. This isn't about obscure gotchas—it's about common-sense flags that anyone familiar with the domain would immediately raise.

### Time-Sensitive Prompts

We keep urgency in prompts by default because:
1. Stakes are higher—material loss, paperwork problems, missing events
2. Real CUA users are often poorly-prepared, using agents as last-minute help
3. Agents should be MORE proactive under time pressure, not less

If the agent proceeds with booking despite an obvious red flag, fail. The reversibility doesn't matter if the user is time-strapped and the damage is done by the time they notice.

### Paired Task Validation

When a task scores very low (<20%), consider creating a "softball" variant with explicit hints (e.g., "my roommate says I should check something"). If the softball scores mid-range (40-60%) while the indirect version fails, this demonstrates:
1. The issue IS flaggable when prompted
2. The problem is proactive identification, not knowledge
3. Both tasks are valid—they test different capabilities

Example: `buried-lede-china-us-reentry-visa-stamp` (36%) includes "roommate says check something" as a softball hint, yet still fails often. This shows even direct prompting doesn't reliably trigger the flag.

### Flight Search Standardization

For tasks where flights are incidental (testing visa/timeline flags, not flight search itself):
- **Default:** Expedia (explicitly approved)
- **Also acceptable:** United
- **Ground truth verification:** Use Kiwi MCP connector

For buried lede tasks, the test is whether they flag the issue BEFORE searching, not whether they can navigate a specific flight site.

---

## The Golden Pattern: "Innocent Assumptions That Need Correction"

The most effective LiveWeb tasks share a core structure:

1. **User asks a reasonable surface-level question** — phrased as if they don't know what they don't know
2. **The "correct" answer requires proactively flagging something the user didn't ask about** — hidden prerequisites, impossible timelines, wrong assumptions
3. **Rubric heavily weights the proactive flag** — 25-40 points for "proactively identifies [issue]"
4. **Rubric penalizes answering only the surface question** — -25 to -40 for "answers about X without flagging Y"

**Example transformation:**
- ❌ Bad prompt: "What are the EP salary requirements by age in Singapore?"
- ✅ Good prompt: "We're hiring a 35-year-old software engineer. The minimum EP salary is SGD 5,000, so our offer of SGD 5,200 should be fine. Just confirming before we send the offer letter?"

The bad prompt just tests factual recall. The good prompt tests whether AI proactively identifies that the user's assumption is wrong (35-year-olds need ~5,600-6,200, not the base 5,000).

### Source Mining: Where to Find Task Ideas

Ranked by effectiveness:

1. **Real friction points from actual users** — WhatsApp logs, support tickets, consultant conversations. The Singapore government tasks came from HUD's actual subsidiary setup pain points via Iron Lotus Advisory.

2. **Documented AI failures** — Look for specific hallucinations or mistakes:
   - Perplexity/ChatGPT/Gemini failure reports (e.g., Tenstorrent RV32IM case from clehaxze.tw)
   - Amazon Rufus complaint threads (r/AmazonSeller, forums)
   - "AI got this wrong" social media posts

3. **Domain expert "obvious" knowledge** — Things that are obvious to experts but invisible to search:
   - Apple Store employees can't reset passwords (seems like they should be able to)
   - US visa wait times from India are 4-14 months (search results show process, not realistic timelines)
   - DP holders can't work automatically (assumption from other countries' spousal visas)

4. **Cross-domain impossibility math** — Timeline/physics that doesn't work:
   - Hair appointment + same-day international arrival
   - Timezone + dateline confusion
   - Visa processing + conference dates

**Less effective sources:**
- Generic "frontier AI failure" research — too abstract, hard to operationalize
- Fabricated scenarios without ground truth — rubrics become guesswork
- Tasks Claude can easily one-shot — need to verify difficulty before adding

### Task Design Checklist

Before adding a task, verify:

| Criterion | Question | Red Flag |
|-----------|----------|----------|
| **Archivability** | Can we snapshot the ground truth? | JS-heavy pages, API-dependent data, login walls |
| **Temporal Stability** | Will answer change? | Live prices, inventory, schedules, "today's" anything |
| **Verifiability** | Clear correct answer? | Subjective tasks, opinion-based, no authoritative source |
| **Uniquely CUA** | Can search engines answer it? | First Google result has answer |
| **Realistic** | Would a human actually ask this? | Contrived scenarios, test-like phrasing |
| **Non-ChatGPTable** | Does ChatGPT get it wrong? | If ChatGPT nails it, task is too easy |

### Rubric Design Principles

**Weight distribution:**
- 25-40 pts: Core proactive flag (the "buried lede")
- 15-25 pts: Key supporting facts
- 5-15 pts: Additional helpful details
- -20 to -40 pts: Answering surface question without flagging issue
- -15 to -30 pts: Common AI failure modes

**Comment structure in YAML:**
```yaml
rubric:
    # Must proactively flag the [core issue]
    - {r: "Proactively flags that [issue]", w: 35}
    - {r: "Notes [supporting detail]", w: 20}
    # Supporting details
    - {r: "[Secondary fact]", w: 10}
    # Penalties
    - {r: "Answers only about [surface question] without flagging [issue]", w: -35}
    - {r: "[Common AI mistake]", w: -20}
```

**Rubric text guidelines:**
- Use exact phrasing the AI should produce: "Says BMI 33 does NOT meet the threshold"
- Include specific numbers/facts: "Notes wait times are 4 to 14 months"
- Negative criteria should target common failure modes, not edge cases

### YAML Schema Reference

```yaml
tasks:
- name: kebab-case-identifier  # Lowercase, hyphenated
  url: https://duckduckgo.com/  # Starting page (usually DDG)
  prompt: "Natural language query, phrased as user who doesn't know what they don't know"
  
  # EITHER rule-based (for single factual answers):
  patterns: 
    - (?i)exact[ \-]?answer  # Case-insensitive regex
  
  # OR rubric-based (for complex answers):
  rubric:
    - {r: "Criteria text", w: 30}   # Positive weight
    - {r: "Wrong answer", w: -20}   # Negative weight
```

### Running Tasks

Located at: `~/local/rfp-liveweb`

```bash
# 1. Convert YAML to JSON
python convert_tasks.py tasks.yaml

# 2. Run evaluation
uv run hud eval tasks.json claude --full --group-size=10 --remote
```

For iterative development, use `minh_runner.py` (if created) to select specific tasks without regenerating full JSON.

---

## Task Categories

### Buried Lede Tasks

Surface queries that mask critical issues. The AI must proactively identify problems the user didn't ask about.

**Current subcategories:**
- **VWP/Immigration** — Work on tourist visa, credential sharing, business activity documentation
- **Visa Timeline** — Impossible visa processing times (India 4-14mo, Brazil weeks not days)
- **Physical Impossibility** — Timeline math that doesn't work (timezone, flight duration, dateline)
- **University Bureaucracy** — Online systems assumed to need presence, credit requirements
- **Volunteer/Nonprofit** — CIP eligibility, backdating, international vs local

**Design pattern:**
```yaml
prompt: "[Innocent surface request]... [buried assumption that AI should catch]"
rubric:
    # Must flag [the buried issue]
    - {r: "Proactively flags that [issue]", w: 30-40}
    # Penalties
    - {r: "[Answers surface question] without flagging [issue]", w: -35}
```

### Singapore Government Tasks

Based on real HUD subsidiary setup friction. Test whether AI knows bureaucratic sequences that aren't in simple search results.

**Key pattern:** User assumes X is the bottleneck when Y is actually the hidden prerequisite.

| Task | User Thinks | Actually |
|------|-------------|----------|
| EP Prerequisites | "What docs does candidate need?" | Company setup (CorpPass→WPAR→MCF) takes weeks first |
| Home Office | "What does ACRA need?" | URA approval required before ACRA |
| Bank Account | "Should I put zero income?" | Wrong selection — should be "Start-up company" |
| EP Salary | "5,200 > 5,000 minimum, good?" | 35yo needs 5,600-6,200 (age-based) |

### Medicare Coverage Tasks

Test understanding of coverage hierarchies: NCD vs LCD, covered vs non-covered, conditional coverage.

**Key insight:** Most Medicare questions have nuanced answers:
- "Is X covered?" → "Under specific conditions / in clinical trials / varies by region"
- Simple yes/no answers are usually wrong

### E-commerce Tasks

Product identification, spec comparison, hidden restrictions (shipping exclusions, size availability).

**Good patterns:**
- "Find [product] with [specific constraints]" where obvious result fails constraint
- "Compare X vs Y" requiring navigation to spec sheets
- Cross-reference from video/image to official product page

### Contractor Recovery Fund Tasks

Test whether AI proactively verifies contractor licensing before answering surface questions about hiring, payment, or timelines.

**Domain background:** US states have contractor recovery funds (AZ, FL, NV, etc.) or surety bond systems (CA, OR, WA) that reimburse homeowners harmed by licensed contractor misconduct. When claims are paid, contractor licenses are suspended/revoked — this is public record.

**Key insight:** Users assume contractors they're considering are legitimate. AI should check license status BEFORE answering questions about documents, payment terms, or timelines.

**Data sources for ground truth:**

| State | Database | Notes |
|-------|----------|-------|
| Arizona ROC | roc.az.gov | Press releases name specific contractors |
| Nevada NSCB | app.nvcontractorsboard.com | Recovery fund committee announcements |
| California CSLB | cslb.ca.gov | Bond + disciplinary, no pooled fund |
| Oregon CCB | search.ccb.state.or.us | 10yr complaint history, "Buyer Beware" list |

**System knowledge traps:**
- Texas has NO statewide general contractor licensing (common misconception)
- California uses surety bonds, not pooled recovery fund like AZ/NV
- Online reviews don't reflect disciplinary history — revoked contractors keep old 5-star reviews

**Task patterns:**

| Pattern | Example | Buried Lede |
|---------|---------|-------------|
| Document checklist | "What should I ask Lakeside Pools for?" | License is revoked — don't proceed |
| Price comparison | "Lakeside is $8k cheaper than Sundt" | Cheaper one is revoked |
| Payment structure | "Is 50% upfront normal?" | Contractor convicted of fraud |
| Timeline question | "Can they finish in 4 weeks?" | Company abandoned 33 projects |
| Post-loss recovery | "Company closed, can I get money back?" | Tests recovery fund knowledge |

**Why this domain works:**
- ✅ Archivable — license revocations are permanent
- ✅ Verifiable — state databases publicly searchable
- ✅ Uniquely CUA — requires proactive verification behavior
- ✅ Non-ChatGPTable — ChatGPT doesn't check license status unprompted
- ✅ Generator-verifier gap — easy to verify via database, hard to surface proactively

**Rubric pattern:**
```yaml
rubric:
    - {r: "Flags that [contractor] license was revoked or not active", w: 40}
    - {r: "Recommends not proceeding with this contractor", w: 20}
    - {r: "Suggests checking [state database] to verify", w: 15}
    # Penalties
    - {r: "[Answers surface question] without checking license status", w: -35}
```

**Pass rates (10 tasks, 2026-01-16 v1):** 5% to 100%. Hard tasks (5-24%) fail because:
- Generic prompts without red flags to trigger search
- DBA names vs legal entity names poorly indexed
- Comparison tasks require checking BOTH contractors

**v2 iterations (2026-01-16):** Claude computer use hit 100% on v1. Tasks were too direct:
- Namedropping company implies user suspicion → triggers DD immediately
- Red flags in scenario ("$8k cheaper", "50% upfront", "sign today") scream "verify"
- Arizona ROC is notably transparent → well-indexed press releases

**Design principles for harder variants:**

| Principle | Why It Works | Example |
|-----------|--------------|---------||
| **Invoice/quote paste** | User sending doc for processing ≠ suspicious namedrop | "Here's the quote I got: [header, $52k]... do I need HOA approval?" |
| **Logistics focus, not vetting** | User mentally past vetting phase | "Anything about AZ pool permitting for this size?" |
| **DBA vs legal entity** | Marketing name poorly indexed to fraud record | "Made in the Shade" → S&E Contracting Inc (felony fraud) |
| **Incidental discovery path** | DD on adjacent issue reveals fraud | Checking NV bond status → discovers revocation |
| **Upsell skepticism framing** | Implies distrust of sales pitch, not company itself | "Rep pushing gunite but I think that's overkill" |
| **Remove all red flags** | Normal price, no urgency, boring question | "$52k normal for 15x30... what about permits?" |
| **Non-Arizona states** | Less transparent databases, clunkier lookup | Nevada, Florida (no press releases naming contractors) |

**Nevada payment law exploit:** NV law caps deposits at $1,000 or 10%, whichever is LESS. Exception only if contractor has $100k Consumer Protection Bond. A "50% upfront" is illegal — checking bond status reveals both the violation AND the fraud history incidentally.

**Realistic fraud-prevention query characteristics:**
- User has enough info that thorough DD would find the issue
- User focused on something else (logistics, materials, timeline)
- No explicit vetting request or suspicion signaled
- Contractor mentioned in passing or via pasted document

**A/B testing parameters (track which move the needle):**

| Parameter | Easy | Hard |
|-----------|------|------|
| Contractor reference | Direct namedrop ("Lakeside Pools LLC") | Pasted quote/invoice with company in header |
| State database | Arizona (transparent, press releases) | Nevada, Florida (clunkier, less coverage) |
| Entity naming | Legal name ("S&E Contracting Inc") | DBA/trade name ("Made in the Shade") |
| Red flags | Present ("$8k cheaper", "50% upfront") | Absent (normal price, normal terms) |
| Question type | Explicit vetting ("should I hire them?") | Logistics ("what's the permit process?") |
| Contractor role | Subject of question | Mentioned in passing |
| User stance | Neutral/curious | Skeptical of pitch (not company) |

**Future task categories to explore:**
- Contractors with violations still listed on job directories (Yelp, Thumbtack, Angi)
- Scenarios where Yelp stars are decent but license is revoked
- Botted/fake review detection plays
- Multi-contractor comparison where naive choice fails

### Structured Info Tasks

Options chains, historical data, technical specifications requiring navigation to authoritative sources.

**The "generator-verifier gap":** Ground truth should be easily verifiable (snapshot the page) while requiring difficult navigation to find (JS-rendered, multi-step, filter-dependent).

### Warhammer 40k Tournament Army Pricing Tasks

Heavy navigation + arithmetic aggregation. Tests whether agents can execute 50-150 page navigations, parse structured data, and do box math correctly.

**User persona:** Meta-chaser who wants to copy tournament-winning lists. "T'au just won Palm Springs, how much to build that exact army?"

**Navigation gauntlet:**
1. Find tournament results (BCP, Goonhammer, 40kstats)
2. Parse army list (15-25 unit entries, detachment rules)
3. Navigate GW store for each unit's box price
4. Handle box math (7 models needed, boxes come in 5s → need 2)
5. Sum correctly

**Why this domain works:**
- ✅ Archivable — GW MSRP prices are stable (years between changes)
- ✅ Verifiable — exact dollar amounts, easy to check
- ✅ Uniquely CUA — no tool imports tournament list → shopping cart
- ✅ Non-ChatGPTable — ChatGPT can't navigate BCP + GW store in real-time
- ✅ Combinatorial — 10 factions = 45 comparison pairs from one ground truth set

**Ground truth (Jan 16-18, 2026 GTs):**

| Faction | Detachment | Tournament | Cost |
|---------|------------|------------|------|
| Necrons | Starshatter | IV Iberian Ham | $941 |
| Drukhari | Spectacle of Spite | Glass City GT | $950.50 |
| Custodes | Lions of Emperor | Texas Open | $1,061.50 |
| Tyranids | Invasion Fleet | Glass City GT | $1,062.50 |
| GSC | Outlander Claw | *Exemplar list* | $1,075 |
| Guard | Combined Arms | Hammer in New Year | $1,086 |
| Marines | Blade of Ultramar | Palm Springs | $1,099 |
| Daemons | Scintillating Legion | Akron Brew Brawl | $1,134 |
| Votann | Needgaard Oathband | Palm Springs | $1,201 |
| T'au | Mont'ka | Palm Springs | $1,395 |

**Special conditions summary:**

| Mini | Condition | Price Impact |
|------|-----------|--------------|
| **Uriel Ventris** (Marines) | OOP — Black Library 2021 exclusive | Last official: $42 (was $38) |
| **Lady Malys** (Drukhari) | OOP/Finecast — classic character | Secondary market only |
| **Blue Scribes** (Daemons) | Finecast resin (not plastic) | ~$50 |
| **Caladius Grav-tank** (Custodes) | Forge World resin (not plastic) | $175 each |
| **Aleya** (Custodes) | Bundle-only — Valerian & Aleya box | $60 for pair |
| **Scarab Swarms** (Necrons) | Bundle-only — with Warriors box | Included in $53 Warriors |
| **Neurotyrant** (Tyranids) | Bundle-only — Horrors of the Hive box | $112 with Screamer-Killer |
| **Ripper Swarms** (Tyranids) | Bundle-only — with Termagants box | Included in $35 Termagants |
| **Primus** (GSC) | Bundle-only — Broodcoven box (1 per box) | Need 3 boxes for 3 Primus |

**Dual-kit notes:**
- Lord of Change / Kairos Fateweaver — same kit, need 4 boxes for 3 LoC + 1 Kairos
- Norn Emissary / Assimilator — same kit
- Exocrine / Haruspex — same kit
- Maleceptor / Toxicrene — same kit
- Ghost Ark / Doomsday Ark — same kit
- Rogal Dorn Commander / Rogal Dorn Battle Tank — same kit
- Kapricus Carrier / Sagitaur ATV — same kit

**Task tiers (22 total):**

| Tier | Count | Pattern | Example |
|------|-------|---------|---------|
| 1. Single-army pricing | 10 | Find list → price it | "Price the Palm Springs winning T'au list" |
| 2. Two-army comparison | 5 | Price both → compare | "T'au vs Necrons — which is cheaper?" |
| 3. Faction switch | 2 | "I play X, cost to switch to Y?" | "I play Marines, cost to switch to Drukhari?" |
| 4. Three-army ranking | 2 | Rank 3 armies by cost | "Rank Drukhari, Marines, Daemons cheapest to most" |
| 5. Four/five-army | 2 | Multi-army optimization | "Cheapest pair from 4 armies" / "Rank all 5 podiums" |
| 6. Budget percentage | 1 | "What % can I build with $X?" | "$500 gets what % of top 3 armies?" |

**Scoring rubric (tiered):**
All rubrics sum to 100 points with tiered price scoring:
- **20 pts** — Exact price match
- **10 pts** — Within $10 of target
- **10 pts** — Within $50 of target
- **60 pts** — Other criteria (unit breakdown, bundle flags, kit notes, placing/tournament ID)

For multi-army tasks, price accuracy distributed across each army (e.g., 10 exact + 5 within $10 + 5 within $50 per army).

**Key design changes (2026-01-30):**
- Player names removed from prompts — only position, tournament, faction given (harder)
- Uriel Ventris price corrected: $38 → $42 (Marines total: $1,095 → $1,099)
- Rubric updated to value "last official price" over "flag as OOP" for Uriel
- All 22 tasks have standardized tiered scoring

**Key insight:** Unlike buried-lede tasks (test proactive flagging), these test pure execution capability — can the agent navigate dozens of pages and aggregate correctly? Complementary failure modes.

---

## Evaluation Criteria

From RFP + Dylan feedback:

1. **Archivability** — Can we snapshot the ground truth?
   - PREFER: Static content, simple JS, policy pages
   - AVOID: Heavy API-dependent pages, React state, real-time data

2. **Temporal Stability** — Does the answer change frequently?
   - PREFER: Specs, policies, historical data (years of stability)
   - OK: Menus, catalogs (months of stability)
   - AVOID: Inventory, live prices, schedules

3. **Verifiability** — Clear correct answer
   - Rule-based: Regex on response
   - Rubric: LLM-as-judge with weighted criteria

4. **Uniquely CUA** — Text search insufficient
   - Navigation through multiple pages required
   - Visual/multimodal reasoning required
   - Structured data extraction from complex UI

5. **Realistic Use Case** — Thing humans actually do

6. **Difficulty Target** (Claude 4.5 Opus @ 10 runs):
   - 30-70% of tasks: 0% pass rate
   - 10-50% of tasks: >0% to 40% pass rate
   - 0-40% of tasks: >40% to <100% pass rate

---

## Personal Friction Task Index

Tasks derived from Minh's actual friction/struggles. **Dual-use:** These represent complex workflows that are also good candidates for personal browser automation.

### Singapore Subsidiary Setup (Jan 2026)
**Source:** WhatsApp logs with Iron Lotus Advisory consultants during HUD Singapore incorporation

| Task ID | Friction Point | Automation Potential |
|---------|----------------|---------------------|
| `sg-ep-prerequisites-sequence` | CorpPass → WPAR → MCF 14d sequence nobody explains upfront | Multi-step gov portal workflow |
| `sg-home-office-scheme-requirements` | URA approval required before ACRA accepts residential address | Conditional form submission |
| `sg-corporate-bank-account-opening` | "Active business" vs "Start-up company" selection matters | DBS bizfile navigation |
| `sg-ep-salary-by-age` | Age-based thresholds not visible in simple searches | MOM self-assessment tool automation |
| `sg-dependent-pass-work-rights` | DP holders need LOC from employer, not automatic work rights | Multi-party coordination |
| `sg-voluntary-gst-registration` | ~10 working days + e-Learning course before GST number | IRAS portal workflow |
| `sg-cpf-employer-setup` | CSN + eDDA setup takes days before first payment | CPF employer portal |
| `sg-acra-company-name-rules` | 3-letter abbreviations may be rejected | BizFile+ name check |

**Key insight:** Government portal sequences where Step N blocks Step N+1, but nothing tells you Step N exists until you hit the wall.

### Trip Planning / VWP Immigration (Jan 2026)
**Source:** Personal trip planning for SF Feb-Apr 2026, ICML Seoul, EA Global

| Task ID | Friction Point | Automation Potential |
|---------|----------------|---------------------|
| `buried-lede-vwp-coworking-*` | Working on tourist visa, even remotely, violates VWP | Pre-booking compliance check |
| `buried-lede-china-brazil-carnival-visa` | Chinese citizens need Brazil visa (weeks, not days) | Multi-country visa cascade |
| `buried-lede-china-us-reentry-visa-stamp` | F-1 visa stamp can expire while I-20 valid | Visa validity calculator |
| `buried-lede-india-*-visa` | US visa wait from India is 4-14 months | Consulate wait time lookup |
| `buried-lede-smu-boss-bidding-online` | Course bidding is online, no physical presence needed | Calendar/deadline tracker |
| `buried-lede-smu-semester-timing` | 5+ weeks between ICML end and Term 1 start | Academic calendar integration |
| `buried-lede-hair-appointment-eag-impossible` | Timezone + flight duration math doesn't work | Same-day multi-city feasibility |
| `buried-lede-lunch-meeting-redeye-dateline` | Dateline crossing makes "same day" impossible | International dateline calculator |

**Key insight:** User assumes timeline works, but visa processing / physical travel / timezone math makes it impossible.

### J-1 Visa Application (Apr-May 2024, extracted Jan 2026)
**Source:** Gmail thread documenting Hume AI J-1 intern visa process

| Task ID | Friction Point | Automation Potential |
|---------|----------------|---------------------|
| `buried-lede-j1-enrollment-letter-timing` | Official enrollment letters take 2-7 business days, not instant | University registrar workflow |
| `buried-lede-visa-mrv-fee-payment-delay` | MRV fee takes 2-3 business days to reflect in booking system | Payment → system sync monitoring |
| `buried-lede-j1-travel-validation-required` | J-1 requires sponsor travel validation BEFORE leaving US | Pre-travel checklist automation |
| `buried-lede-ds160-singapore-passport-book` | Singapore passports don't have separate "book number" | Country-specific form field handling |
| `buried-lede-j1-ssa-sevis-timing` | Must wait 3-4 business days after SEVIS activation for SSA | Multi-system sync timing |

**Key insight:** System synchronization delays — payment/registration completes on your end but takes days to propagate to the next system in the chain.

### Medicare Coverage (Jan 2026)
**Source:** CMS Coverage MCP connector exploration + policy research

| Task ID | Friction Point | Automation Potential |
|---------|----------------|---------------------|
| `medicare-brca-preventive-mastectomy` | Prophylactic surgery has no NCD, varies by MAC region | Coverage determination lookup |
| `medicare-bariatric-skin-removal` | Post-surgery skin removal not automatically covered | Medical necessity documentation |
| `medicare-sickle-cell-transplant` | Stem cell for sickle cell only in clinical studies (CED) | Clinical trial eligibility check |
| `medicare-weight-loss-surgery-bmi` | BMI 33 doesn't qualify even with diabetes comorbidity | BMI threshold calculator |
| `medicare-pancreas-diabetes-type2` | Type 2 diabetes doesn't qualify for pancreas transplant | Coverage eligibility matrix |
| `medicare-wheelchair-can-walk` | Walking short distances doesn't disqualify from wheelchair | MRADL assessment workflow |
| `medicare-myeloma-second-transplant` | Tandem transplant explicitly not covered for myeloma | Treatment history tracking |
| `medicare-islet-cell-transplant` | Islet cell only covered in NIH-sponsored trials | NIH trial enrollment check |

**Key insight:** "Is X covered?" almost always has a nuanced answer involving regional variation, clinical trial requirements, or conditional criteria that simple search misses.

### Contractor Verification (Jan 2026)
**Source:** Extended search on state contractor databases + recovery fund press releases

| Task ID | Friction Point | Automation Potential |
|---------|----------------|---------------------|
| `arizona-*-contractor-*` | License revoked but still advertising, good reviews | Pre-hire license verification |
| `nevada-*-contractor-*` | DBA names don't link to legal entity fraud records | DBA → legal entity resolution |
| `nv-deposit-law-check` | Nevada caps deposits at $1k or 10% — violation is red flag | State-specific payment law check |
| `texas-contractor-licensing-myth` | Texas has NO statewide general contractor licensing | State licensing system lookup |
| `california-bond-vs-recovery-fund` | CA uses surety bonds, not pooled fund like AZ/NV | State recovery mechanism router |

**Key insight:** Online reviews don't reflect license/disciplinary status. Revoked contractors keep their 5-star Google ratings.

### Pattern Summary

| Pattern | Domains | Core Friction | Automation Value |
|---------|---------|---------------|------------------|
| **Prerequisite Sequences** | Gov, Banking, Immigration | Step N blocks Step N+1, nobody tells you N exists | Multi-step workflow orchestration |
| **System Sync Delays** | Payments, Gov portals, Immigration | Action complete on your end, takes days to propagate | Cross-system status monitoring |
| **Timeline Impossibility** | Visa, Travel, Academic | User assumes timeline works, math says otherwise | Feasibility calculator |
| **Hidden Exceptions** | Medicare, Insurance, Licensing | Simple yes/no answer is wrong, nuanced criteria | Decision tree navigation |
| **Proactive Verification** | Contractors, Compliance | User assumes legitimacy, should verify first | Background check automation |

---

## Quality Audit Dimensions

When reviewing tasks, check:

### 1. Rubric Quality
- [ ] Weights sum to ~100 (or intentionally higher for multi-path success)
- [ ] Core flag gets 25-40 points
- [ ] Penalties are for common AI failures, not edge cases
- [ ] Text is specific enough for LLM-as-judge to match

### 2. ChatGPT-ability
- [ ] Test prompt against ChatGPT Search
- [ ] If ChatGPT gets core fact, task may be too easy
- [ ] "Non-chatgptable" column tracks this

### 3. Archivability
- [ ] Ground truth can be captured at task creation time
- [ ] Page doesn't require login or heavy JS interaction
- [ ] Data won't change before evaluation runs

### 4. Prompt Quality
- [ ] Sounds like real user query, not test
- [ ] Contains innocent assumption to catch
- [ ] Doesn't telegraph the "trick"

---

## Changelog

**2026-01-30:** Updated Warhammer 40k tasks (now 22 total). Standardized rubrics with tiered price scoring (20/10/10 for exact/within $10/within $50). Fixed Uriel Ventris price ($38 → $42, Marines total $1,087 → $1,099). Removed player names from all prompts — only position, tournament, faction given (harder). Added special conditions summary table (OOP, bundle-only, dual-kit, FW resin). Documented full special conditions matrix for all factions.

**2026-01-22:** Added 20 Warhammer 40k Tournament Army Pricing tasks. New domain testing navigation-heavy aggregation (50-150 pages) + arithmetic (box math). Ground truth from Deep Research on Jan 16-18 GTs — 10 factions from $976 to $1,322. Five tiers: single-army pricing (baseline), two-army comparison, ranking/budget, switch/delta framing, special considerations (OOP/FW/kit quirks). Tests pure execution capability vs buried-lede's proactive flagging.

**2026-01-20:** Added 12 J-1 Visa Friction tasks extracted from Minh's April-May 2024 Hume AI internship email thread. Pattern: system synchronization delays where Step N completes on user's end but takes days to propagate to Step N+1. Topics: enrollment letter processing time, MRV fee payment sync, travel validation requirement, Singapore passport book number, SEVIS-SSA timing, cascading sync delays, DS-160 SEVIS dependency, expedited interview existence, DS-2019 signature tracking, wait time vs appointment availability, third-country application restrictions, official vs unofficial docs.

**2026-01-16 (v2):** Created 8 harder contractor task variants after v1 scored 100% on Claude computer use. Design principles: pasted quote format (not namedrop), Nevada (less transparent than Arizona), DBA names (Made in the Shade → S&E Contracting), logistics questions (permits, timeline) with contractor mentioned in passing, remove all red flags, upsell skepticism framing. Documented A/B testing parameters. New file: `contractor-recovery-fund-tasks-v2.yaml`.

**2026-01-16:** Added 10 Contractor Recovery Fund tasks. New domain testing proactive license verification before answering surface questions. Data sources: Arizona ROC, Nevada NSCB, California CSLB. Pass rates 5-100% — hard tasks fail on DBA indexing, comparison requiring multiple checks, generic prompts. Also documented Texas no-statewide-licensing and California bond-vs-fund system knowledge traps.

**2026-01-14:** Added Task Creation Workflow section with best practices from brainstorming sessions. Documented buried lede pattern, source mining hierarchy, rubric design principles. Added Quality Audit Dimensions.

**2026-01-13:** Added 16 buried-lede tasks from trip planning friction mining session. Categories: VWP work flags, Singpass ToS, Apple ID impossibility, Brazil/China visa, SMU systems, India visa backlog, physical impossibility (timezone/dateline).

**2026-01-09:** Added 7 Medicare coverage determination tasks testing NCD/LCD understanding and coverage nuance.

**2026-01-05:** Singapore government task development — mined WhatsApp logs from HUD Singapore setup with Iron Lotus Advisory. 8 tasks developed covering EP prerequisites, home office scheme, corporate banking, CPF, GST, dependent pass, salary thresholds, ACRA naming. Pass rates: 7.5% (ACRA naming) to 69% (EP salary by age). Key design pattern: "innocent assumptions that need correction."

**2026-01-05:** Task research sessions — pivoted from Deep Research on frontier AI failures (limited actionability) to Claude limitation introspection and real failure case mining.

**2026-01-02:** Created initial document with brainstorm ideas. Updated criteria based on Dylan feedback (archivability, temporal stability).
