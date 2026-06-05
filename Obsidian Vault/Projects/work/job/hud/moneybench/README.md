# Moneybench

**Status:** Brainstorming / Early ideation  
**Last updated:** 2026-01-04

## What is this?

Exploration of AI agent benchmarks and businesses that generate **real P&L** — measurable unit economics, real-world transactions, autonomous operation. Not just speculation or synthetic tasks.

Inspired by Andon Labs' Vending Bench and the question: what if we built benchmarks that double as businesses?

## Core Documents

- **[Autonomous Commerce Ideas](./Autonomous%20Commerce%20Ideas.md)** — Working list of benchmark/business ideas with brainstorming frameworks
- **[Theory of Autonomous Economies](./Theory%20of%20Autonomous%20Economies.md)** — Speculative infrastructure document on high-autonomy economies (2040-2050)

---

## Key Thesis: Submersion

**Core metric:** Autonomous Expansion Rate = (Value Created / Human Intervention Events) × Submersion Duration

Firms that "stay submerged" (operate autonomously longer) expand faster. Autonomy is the growth rate multiplier. r/K selection for economic entities — early AI commerce favors r-selected (high autonomy, fast expansion) over K-selected (human-in-loop, careful growth).

---

## Brainstorming Frameworks

Six frames for generating ideas (detailed in [Autonomous Commerce Ideas](./Autonomous%20Commerce%20Ideas.md)):

### Frame 1: Future-Back
Work backwards from 2045 high-autonomy economy. What do humans still do? What are the new scarcities? What infrastructure must exist?

### Frame 2: Submersion Thesis
What extends autonomous operation time? What failure modes force human intervention?

### Frame 3: Consumer Expense Mapping
Map 2025 household expenses → transformative AI era. What gets cheaper? What stays expensive? What's new?

Key finding: ~60% of current expenses are embedded labor costs. Transportation, food, basic healthcare collapse. Housing stays expensive (land scarcity). Human-touch becomes luxury premium across all categories.

### Frame 4: Industry Deep Dives
Questions to ask:
- **Insurance:** What data would directly benefit your bottom line?
- **Data-rich industries:** What has lots of data that can't be effectively utilized yet?
- **Focus groups:** Who spends a lot on focus groups with long lead times?
- **Specialized knowledge:** What jobs pay for specialized knowledge that could be automated?

### Frame 5: Verification Feasibility
- **Verifiable:** Hardware compatibility, code execution, prediction markets
- **Semi-verifiable:** Negotiations, content performance
- **Non-verifiable but natural feedback:** Tasks where humans easily give feedback (meal satisfaction)

**NOTE:** Non-verifiable tasks are feasible if humans easily/naturally give feedback somewhere in the process.

### Frame 6: Personal Context & Messy Jobs
From [Minh's post](https://x.com/menhguin/status/2007782984569749682) responding to Nabeel Qureshi on white collar automation:

> "IMO, it's *personal context*. If you are paid for valuable and inaccessible/structurally hard to document *personal context* that only you could have and deploy in that situation, then you will survive."

The referenced Luis Garicano career advice: "Take the messy job... Artificial intelligence commodifies codified knowledge; methods do not interfere in a meaningful way with tacit knowledge."

**Key insight for idea selection:** Target tasks that are task-oriented (not messy/contextual), codifiable knowledge (not tacit), verifiable outcomes, low personal context requirements. This is why hardware procurement, prediction markets, and appliance control are good targets.

---

## Main Ideas (7 Developed)

### 1. Household Appliance Environments
Hook agents to smart home APIs (Home Assistant, SmartThings, etc.). Create standardized envs for common appliance categories. Benchmark on task chains (laundry coordination, HVAC optimization, security monitoring). Measure submersion time.

**Why good:** Real physical systems, APIs already exist, reproducible, natural task composition, recoverable failure modes, actual user demand.

### 2. Hardware Supply Procurement Benchmark
Deep research benchmark for hardware sourcing. Navigate unfamiliar websites, find items matching complex specs, execute purchase.

**Origin:** Phone repair shops using ChatGPT to find parts. "A huge chunk of the physical economy is ordering the right parts from one place to another."

**Why now:** Web agents + long-context crossed capability threshold in 2024-2025. This is tractable now but wasn't a year ago.

**Why good:** Verifiable (compatibility is testable), highly monetizable (billion-dollar market), practical first step to physical economy automation, low floor/high ceiling (simple electronics → semiconductor fab procurement).

### 3. BCI Agent Integration
Strap agents to brain-computer interfaces. Human bandwidth is bottleneck for agent performance. High bandwidth (>100 queries/min) could leapfrog preference data curation needs.

### 4. Autonomous Negotiation/Pricing Frameworks
Point camera at anything, negotiate value. Spectrum: Cal AI food macros → used goods pricing → M&A valuation.

**Key insight:** In AI-to-AI negotiation, selection pressure IS ground truth. Agents that get better prices survive. No external oracle needed.

### 5. Edge Compute Grabbers
AI autonomously establishing control/inference on any feasible device. Tests agent ability to expand computational footprint. Basically the "mesh compute substrate" from Theory doc as agent capability.

### 6. Events Trading Benchmark
Agent trading constrained to scheduled events (earnings, biotech trials, FOMC). Cleaner signal than general trading, verifiable outcomes, deep research in disguise.

### 7. Polymarket/Prediction Market Benchmark
Events trading on existing prediction market infrastructure. Escrow, settlement, dispute resolution already handled.

---

## Applied Ideas (Less Developed)

Need partnerships or specific datasets:

| Idea | Notes |
|------|-------|
| Property Management / Smart Home Debug | Home that runs and debugs itself. Need house to test or simulated env. |
| Agentic Tax Benchmark | Rules-based, verifiable (IRS accepts/rejects). Combos with financial analyst bench. |
| Automated Supermarket/Restaurant | Need partner. Logistics, perishables, health regulations. |
| Meal Prep Agent | Fitbit integration → nutrition → meal planning → grocery. Natural feedback (did they eat it?). |
| Trip Prep Agent | Personalized travel. Hard to measure (subjective quality). |
| Elder/Child Care Monitoring | Integrated home/health data, anomaly detection. Existing datasets probably. |
| Insurance Benchmarks | Ask insurers what data they'd value. Risk assessment, claims, fraud. |
| Agent Liability Insurance | New insurance category. How to price? Claims process? |
| Pangram Economic Impact | Scrape knowledge work, run through Pangram, correlate AI usage with value. |
| eBay Bench / Negotiation Dataset | Price estimation from negotiations. Need dense feedback (not eBay — try B2B, car sales, real estate). |

---

## Idea Categories (Quick Reference)

**Arbitrage with Friction:** Cross-platform resale, geographic arb, time arb, used goods flipping

**Service Vending Machines:** Lead gen, micro-SaaS support, rental property management, tax prep, ghost kitchens

**Content-to-Commerce:** Niche affiliate sites, TikTok Shop, programmatic SEO

**Negotiation-Core:** Used car buying, freelancer bidding, B2B procurement, salary negotiation

**Full Business Acquisition:** Buy and operate micro-businesses as RL environments (vending routes, laundromats, newsletters, tiny SaaS)

---

## Theory Document Summary

[Theory of Autonomous Economies](./Theory%20of%20Autonomous%20Economies.md) is a speculative ~4000 word document on high-autonomy economy infrastructure (2040-2050).

**Four Anchors:** Energy, Physics, Human Intent, Cryptographic Commitment

**Six-Layer Architecture:**
- **Layer 0: Compute Substrate** — The Mesh (edge/regional/deep tiers), agents migrate based on latency/cost, energy as base currency
- **Layer 1: Protocol Stack** — Agent Communication Protocol (ACP), Ledger Mesh (commitment, execution, reputation, ownership, objective ledgers)
- **Layer 2: Identity & Trust** — Agent identity as graph, web of trust, agent lineages
- **Layer 3: Objective Stack** — Objective Registration ledger, domain-specific objective languages, Alignment Tax, objective engineers
- **Layer 4: Economic Primitives** — Transactions as mini-contracts, continuous negotiation, commitment markets/derivatives
- **Layer 5: Human Interface** — Steering dashboards, attention markets, exception queues, override protocols
- **Layer 6: Emergent Structures** — Firms/markets/guilds/meshes, Dark Forest equilibrium, modeling cascades

**Human Role in 2045:** Set objectives, define constraints, handle exceptions, provide legitimacy, consume. Everything else is agents.

**New Scarcities:** Human attention (not labor), objective clarity (not capital), novel judgment (not information), adversarial robustness (not distribution)

**The Meaning Crisis:** Not unemployment but feeling "optional" — not load-bearing in the economy.

---

## Evaluation Criteria

From whiteboard + discussion:
- Real assets / monetary value (not just points)
- Not purely market dynamics / speculation
- Has real-world relevance
- High APM (benefits from speed)
- Benefits from structured input
- General enough to be surprising
- Clear unit economics
- Measurable feedback signal

---

## Open Questions

1. At what point are humans required? (liability, trust, physical tasks)
2. What's the right "size" of business to acquire/run?
3. Which verticals have the best signal-to-noise for learning?
4. How to handle 3rd party legal liability?
5. What's the minimum viable autonomy that's still interesting?

---

## Evidence / Viral Examples

**@pingthebird (Dec 2025):** Claude doing dishes autonomously for 18 hours. Cost more than a maid. Proves the loop works even if cost-inefficient now.

**@cyp_ll (Dec 2025):** Claude figured out how to control an oven by mocking undocumented API calls. 1.8M views.


