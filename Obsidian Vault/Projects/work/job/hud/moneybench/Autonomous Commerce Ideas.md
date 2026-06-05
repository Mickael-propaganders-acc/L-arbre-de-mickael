# Autonomous Commerce Ideas

**Core thesis:** AI systems that generate real P&L, not just speculation. Measurable unit economics, real-world transactions, autonomous operation.

---

## Brainstorming Process & Generative Questions

This section captures the thinking process behind idea generation. Use these questions to generate more ideas:

### Frame 1: Future-Back
*What does a high-autonomy economy look like in 2045? Work backwards.*

- What do humans still do? (Liability, trust, physical presence, novel judgment)
- What does "owning a business" mean when agents do all execution?
- What are the new scarcities? (Human attention, objective clarity, novel judgment, adversarial robustness)
- What infrastructure primitives must exist? (See: Theory of Autonomous Economies doc)

### Frame 2: Submersion Thesis
*Autonomy is the growth rate multiplier. What extends submersion time?*

- How many consecutive decisions before human intervention?
- What failure modes force surfacing?
- What enables longer autonomous operation?

### Frame 3: Consumer Expense Mapping
*Take an average person's 2025 expenses. What changes?*

| Category | 2025 Monthly | Transformative AI | What changes |
|----------|--------------|-------------------|--------------|
| Housing | $1,800 | Similar or higher | Construction cheaper, but land still scarce |
| Transportation | $900 | $200-400 | Fully autonomous, fleet subscription |
| Food | $700 | $200-400 | Automated farming/logistics, human-cooked = luxury |
| Healthcare | $500 | Bifurcated | Routine free, human doctors = luxury |
| Insurance | $300 | $50-100 + new types | Agent liability, attention interruption insurance |
| Childcare/Education | $400 | Bifurcated | Knowledge free, socialization/human mentorship = premium |
| Entertainment | $250 | $50-100 base | Infinite content, human performance = premium |

**New expense categories:** Agent subscriptions, attention allocation, objective engineering, human-touch premium, compute allocation, reputation/trust fees.

### Frame 4: Industry Deep Dives
*Which industries have characteristics that make them good targets?*

Questions to ask:
- **Insurance companies:** What data would directly benefit your bottom line? What's currently hard to price?
- **Data-rich industries:** What has lots of data that can't be effectively utilized yet? (Academic, real-world, proprietary)
- **Focus group industries:** Who spends a lot on focus groups with long lead times? Where would real-time parseable data help?
- **Specialized knowledge jobs:** What jobs pay a lot for specialized knowledge that could be automated/augmented? (Hardware procurement, tax, legal research, medical diagnosis)

### Frame 5: Verification Feasibility
*What tasks have natural feedback loops?*

- **Verifiable:** Hardware compatibility, code execution, financial outcomes, prediction markets
- **Semi-verifiable:** Negotiations (counterparty accepts/rejects), content performance (engagement metrics)
- **Non-verifiable but natural feedback:** Tasks where humans easily/naturally give feedback somewhere in the process (meal satisfaction, trip quality)

**NOTE:** Non-verifiable tasks are feasible if humans easily/naturally give feedback somewhere in the process.

### Frame 6: Personal Context & Messy Jobs
*What's hard to automate? What survives?*

From [@menhguin](https://x.com/menhguin/status/2007782984569749682) (Jan 2026), responding to Nabeel Qureshi on white collar automation:

> "IMO, it's *personal context*. If you are paid for valuable and inaccessible/structurally hard to document *personal context* that only you could have and deploy in that situation, then you will survive."
>
> "ofc there are things like regulations and personal connections/brand and reputation that maybe will help. but in the long run, the weirder your *context* is to obtain (and you should not overestimate yourself), the better you'll do."

The referenced Luis Garicano career advice (Tyler Cowen, Jan 2026):
> "Take the messy job... The head of engineering at a manufacturing plant I know well must decide who to hire, which machines to buy, negotiate with the workers and the higher ups the solutions proposed, and mobilize the resources to redesign a production process. That task is extraordinarily hard to automate. Artificial intelligence commodifies codified knowledge; methods do not interfere in a meaningful way with tacit knowledge, where a much larger share of the value of messy jobs lies."

**Key insight for idea selection:** Target tasks that are:
- Task-oriented (not messy/contextual)
- Codifiable knowledge (not tacit)
- Verifiable outcomes
- Low personal context requirements

This is why hardware procurement, prediction markets, and appliance control are good targets — they're task-oriented, not relationship-oriented.

---

## Main Ideas (Developed)

### 1. Household Appliance Environments

**Insight:** HUD's strength is writing self-contained software environments. Andon spent time building a custom vending machine sim. But many real-world systems already have APIs.

**What if we just... hook up to common household appliances and create envs on top of existing smart home infrastructure?**

Target ecosystems:
- Home Assistant (open source, huge device support)
- SmartThings
- Google Home / Nest APIs
- Apple HomeKit
- MQTT-based devices
- Individual appliance APIs (ovens, washers, thermostats, etc.)

**Why this is interesting:**
1. Real physical systems, real consequences
2. APIs already exist - no hardware to build
3. Common enough that benchmarks are reproducible
4. Natural task chains (laundry = wash → dry → fold notification → scheduling)
5. Failure modes are recoverable (unlike driving)
6. Actual user demand (people want this)

**Example tasks:**
- Optimize HVAC for cost vs comfort
- Coordinate laundry with electricity pricing
- Manage grocery inventory + suggest recipes + control oven
- Security system + camera monitoring + alert triage

**The play:** Create standardized envs for common appliance categories. Let agents compete on task chains. Measure submersion time.

---

### 2. Hardware Supply Procurement Deep Research Benchmark

**Initial inspiration:** Phone repair shops pull out ChatGPT to debug and find parts. Elon says no AI in building Starship - true for assembly (humanoid robots not there yet), but procurement is different. A huge chunk of the physical economy is ordering the right parts from one place to another.

**Why supplier integration is tractable:**
- Buying complex hardware requires specialized knowledge learned via trial and error browsing random websites
- Not taught in uni, doesn't require creative reasoning - just knowing what's compatible with what
- Integration compatibility is verifiable
- If humans learn this way, AI can too

**Why now:**
Web agents + long-context crossed capability threshold in 2024-2025. "Navigate unfamiliar website, find specific item matching complex specs, execute purchase" is now tractable. A year ago it wasn't. Need benchmarks at the edge of agentic capabilities.

**Reasons for:**
1. **Economic impact** - Touches physical world, pushes capabilities beyond code
2. **LLMs are good at zero-shot retrieval + agentic search** - Geoguessr benchmark, gift finding, Cal AI calorie identification. Models already better than 90% of humans at visual search. Combine with long-running web search agents.
3. **Verifiable deep research benchmark** - Hardware integrations/compatibility are verifiable unlike most deep research
4. **Highly monetizable** - Market exists in billions but leaves purchaser to know exact specs. Large-scale hardware procurement search agent essentially doesn't exist.
5. **Practical first steps to economic automation** - Aside from robotics, procurement is huge. Perfect instant procurement → iterate closer to software speed
6. **No negatively affected middlemen** - Buyers spend hours/days searching. Sellers want satisfied matches. Platforms make buyers figure everything out.
7. **Low floor, high ceiling** - Start with simple electronics/home hardware. Scale to "literally procure a cutting edge semiconductor fab"

---

### 3. BCI Agent Integration

**Context:** Talking to a BCI dev, exploring strapping an agent to a brain-computer interface.

**Reasons:**
1. **Seems cool**
2. **Human bandwidth > agent capabilities as bottleneck** - Even maximally capable frontier agents are bottlenecked by user input speed
3. **High bandwidth could leapfrog preference data curation** - If BCI gets good, >100 queries/minute could disrupt need for careful data curation. Million useful bytes/day by volume.
4. **Less competition with existing workflows** - Humans prefer typing/browsing (slowly). With BCI, agents augment rather than compete with user behavior.
5. **Seems cool, and no AI agents company has directly tried BCI**

**The thesis:** Human bandwidth is currently the bottleneck for agent performance. BCI could unlock agent capabilities that are already there but constrained by I/O.

---

### 4. Autonomous Negotiation/Pricing Frameworks

**Core idea:** Point a camera at anything (or specify it) and negotiate a value. Scale from simple to arbitrarily complex.

**Spectrum:**
- **Simplest:** Cal AI — photo of food → macro breakdown (single-agent, ground truth verifiable)
- **Medium:** Used goods pricing — photo of item → fair market value → negotiate with counterparty
- **Complex:** M&A valuation — specify company → full due diligence → negotiate terms

**Key insight:** In AI-to-AI negotiation, you don't *need* external ground truth. You just need to measure what agents can negotiate for over time. An agent that consistently gets lower bids becomes less competitive vs. one getting higher bids. Selection pressure creates the ground truth.

**Extensions:**
- Multi-agent orderbooks — agents competing in continuous auctions
- Reputation-weighted negotiation — past performance affects bargaining position
- Adversarial pricing — agents try to extract maximum value from counterparties

**Why interesting:** Negotiation is where humans actually capture margin. Automating execution is table stakes; automating negotiation is where value lives.

---

### 5. Edge Compute Grabbers

**Core idea:** AI that can autonomously latch onto and utilize compute on any device that could feasibly support it.

**Related to:** Appliance environments idea, but applied to compute/inference itself rather than control.

**Example:** If DeepSeek could autonomously identify, authenticate with, and run inference on any smart fridge, Tesla, idle laptop, router — that would be... interesting.

**What this tests:**
- Device discovery and capability assessment
- Authentication/permission acquisition
- Workload distribution across heterogeneous compute
- Self-replication/expansion of compute footprint

**Why spicy:** This is basically the "mesh compute substrate" from the Theory doc, but as an agent capability rather than infrastructure. The agent that can grab more edge compute runs faster and cheaper.

**Benign framing:** Distributed inference optimization. Your agent figures out the cheapest way to run itself across available devices.

**Less benign framing:** Autonomous compute acquisition. Selection pressure for agents that can expand their own substrate.

**Concerns:** Obviously touches on security/consent issues. Benchmark version would need sandboxed/simulated device ecosystem.

---

### 6. Events Trading Benchmark

**Core idea:** Agent trading but constrained to predicting predetermined scheduled events. Deep research + financial analysis benchmark.

**Mechanics:**
- Hook up to trading events API (earnings calls, FOMC, biotech trial readouts, macro releases)
- Agent researches event, forms prediction, takes position
- Outcome is binary and verifiable
- Measure: prediction accuracy, information gathering efficiency, position sizing

**Why this framing:**
- **Verifiable:** Events happen or don't, numbers beat or miss
- **Scheduled:** Known calendar, can measure research depth vs. time constraint
- **Deep research benchmark:** Tests ability to synthesize disparate sources into actionable prediction
- **Not pure speculation:** Grounded in real-world outcomes, not just market dynamics

**Event types:**
- Earnings (beat/miss, guidance)
- Biotech (trial success/failure, FDA decisions)
- Macro (rate decisions, employment, inflation)
- Political (election outcomes, policy announcements)
- Corporate (M&A completion, executive changes)

**The benchmark:** Given event calendar + research tools + capital, how much alpha can agent generate?

---

### 7. Polymarket/Prediction Market Benchmark

**Core idea:** Events trading but specifically on prediction markets (Polymarket, Kalshi) which already have the infrastructure.

**Why prediction markets specifically:**
- Escrow already handled
- Settlement already handled
- Dispute resolution already handled
- Real money, real stakes
- Diverse event types (politics, sports, crypto, world events)

**Advantages:**
- Lower barrier than traditional trading (no broker, simpler execution)
- Binary outcomes = cleaner signal
- Existing liquidity
- Can test arbitrage between platforms (Polymarket vs. Kalshi vs. traditional markets)

**Benchmark angle:** Given prediction market portfolio + research tools + capital, measure: prediction accuracy, calibration, returns, information efficiency.

---

## Applied Ideas (Less Developed)

Ideas derived from the consumer expense mapping and industry deep dives. These need partnerships or specific datasets.

### Property Management / Smart Home Debug Agent

Home that runs and debugs itself autonomously.

**What's needed:** A house to test this on. Or: simulated home environment with realistic failure modes.

**Question:** Is there an automated way to create realistic home scenarios? Synthetic fault injection?

---

### Agentic Tax Benchmark

AI that does full tax preparation and optimization.

**Why tractable:** Rules-based domain, verifiable outcomes (IRS accepts/rejects), lots of edge cases to test.

**Existing angle:** HUD already has financial analyst spreadsheet bench — combos well.

---

### Automated Supermarket/Restaurant

Full autonomous operation of a food service business.

**What's needed:** Partner store/restaurant. Many are already halfway automated on customer service side.

**Interesting constraints:** Logistics, time-bound due to perishables, health regulations.

---

### Meal Prep Agent

Long-tail, personalized agent for nutrition management.

**Integration opportunity:** Fitbit/health tracker data → nutritional needs → meal planning → grocery ordering → recipe coordination.

**NOTE:** Non-verifiable tasks are feasible if humans easily/naturally give feedback somewhere in the process. Meal satisfaction has natural feedback (did they eat it? Did they reorder?).

---

### Trip Prep Agent

Long-tail, personalized travel planning agent.

**Challenge:** Hard to measure success. Trip quality is subjective.

**Possible metrics:** Rebooking rate, complaint rate, recommendation acceptance rate.

---

### Elder/Child Care Monitoring

Using integrated home/health data to identify when a child/elder is in trouble.

**What it tests:**
- Integration across data sources (home sensors, health monitors, cameras)
- False positive/false negative tradeoffs
- Urgency classification

**Data opportunity:** Probably existing datasets for this. Part integration test, part anomaly detection benchmark.

**Connection to future:** "Health monitoring subscription" — continuous passive monitoring, early detection, agent-coordinated care. Probably mandatory for insurance discounts.

---

### Insurance Benchmarks

**Unclear what makes most sense here, but noting for exploration.**

**Approach:** Ask insurance companies directly what data they'd find most valuable. It would directly benefit their bottom line.

**Possible angles:**
- Risk assessment from novel data sources
- Claims processing automation
- Fraud detection
- Real-time pricing adjustments

**Combos with:** Financial analyst spreadsheet bench.

---

### Agent Liability Insurance

**Not a benchmark, but an infrastructure idea.**

Mandatory coverage for when your agents cause harm. This is a new insurance category that will need to exist.

**Questions:**
- How do you price agent liability?
- What's the claims process?
- How do you verify agent behavior post-hoc?

---

### Pangram Economic Impact Benchmarks

**Idea:** Measure real-world economic impact of AI on knowledge work.

**Method:**
- Scrape large dataset of in-the-wild knowledge work
- Run through Pangram
- See how AI usage correlates with output value/quality

**Why interesting:** Empirical measurement of AI economic impact, not just benchmark performance.

---

### "eBay Bench" - Negotiation Dataset

Massive dataset of real-world marketplace negotiations. Objective: price estimation and negotiation optimization.

**Challenge:** Need dense feedback. eBay specifically might not have enough signal (often fixed price or simple auction).

**Better targets:** Platforms with more negotiation data — B2B marketplaces, car sales, real estate.

---

## Idea Categories (Original Lists)

### Arbitrage with Friction

| Idea | Mechanics | Why it's hard to arb |
|------|-----------|---------------------|
| Cross-platform resale | FB Marketplace ↔ eBay ↔ Craigslist. Spot mispriced items, negotiate purchase, relist | Communication latency, logistics coordination, trust-building |
| Geographic arbitrage | Japanese Yahoo Auctions → US eBay, Taobao → Amazon | Currency, shipping, listing localization, customs |
| Time arbitrage | Buy seasonal goods off-peak, hold, resell | Capital lockup, storage, demand prediction |
| Used goods flipping | Negotiate on marketplaces, flip for margin | Negotiation skill, condition assessment, pricing knowledge |

### Service Vending Machines

| Idea | Mechanics | Measurability |
|------|-----------|---------------|
| Lead gen as a service | Prospect, qualify, sell warm leads to SMBs | $/lead, conversion rate |
| Micro-SaaS support | Run customer support for multiple tiny products | $/resolution, CSAT |
| Rental property management | Pricing optimization, tenant comms, maintenance dispatch | Vacancy rate, NOI |
| AI tax prep / bookkeeping | Continuous bookkeeping for freelancers/SMBs | $/client/month, accuracy |
| Ghost kitchen operations | Menu optimization, order management, supplier negotiation | Margin per order |

### Content-to-Commerce

| Idea | Mechanics | Metric |
|------|-----------|--------|
| Niche affiliate sites | Find underserved queries, generate content, monetize | Revenue per article |
| TikTok Shop | Source products, generate content, fulfill | ROAS, margin |
| Programmatic SEO plays | Generate pages at scale for long-tail queries | Traffic → conversion |

### Negotiation-Core

| Idea | Mechanics | Why interesting |
|------|-----------|-----------------|
| Used car buying agent | Negotiate with dealers/private sellers, real budget | High stakes, adversarial, measurable |
| Freelancer bidding | Bid on Upwork/Fiverr, complete or subcontract | Revenue - cost = profit |
| B2B procurement | Negotiate supplier contracts for SMBs | Savings vs. baseline |
| Salary negotiation service | Negotiate job offers on behalf of candidates | % of increase |

### Full Business Acquisition

| Idea | Mechanics | Notes |
|------|-----------|-------|
| Acquire micro-business | Vending routes, laundromats, newsletters, tiny SaaS | Ultimate env. Real P&L, real decisions |
| AI-run Shopify store | Full dropshipping operation | End-to-end commerce |
| Newsletter acquisition | Buy small newsletter, grow it, monetize | Content + commerce |

### Spicy / Experimental

| Idea | Notes |
|------|-------|
| AI VC/angel sourcing | Partner with accelerator, AI does deal flow + screening |
| Polymarket research agent | Research → trade on prediction markets |
| Demand simulator | Generate synthetic demand for market testing |
| AI arbitration service | Resolve disputes for marketplaces |
| Hardware purchasing agent | Procurement optimization for specific verticals |

### From Original Doc (Unsorted)

- Robinhood / Roblox markets / Steam markets
- EVE Online economics
- Sneaker resale
- Real estate (which angle?)
- Immigration / college consulting
- Wetmarket operations
- Traffic police (???)
- AI therapist / AI religion
- Cold case detective
- Epstein emails RL environment (legal research)

---

## Evaluation Criteria

From the whiteboard:
- **Real assets / monetary value** (not just points)
- **Not purely market dynamics / speculation**
- **Has real-world relevance**

Additional:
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

## Submersion Thesis

**Core idea:** In a world where autonomous business processes approach zero marginal cost, actual P&L is less important than autonomous ability to operate and expand without human intervention.

If two firms have identical unit economics but Firm A runs 10x longer between human interventions, Firm A expands faster. **Autonomy is the growth rate multiplier.**

"Staying submerged" = operating without human oxygen.

Every time you surface (human intervention), you:
- Lose time (human latency >> agent latency)
- Hit scaling bottleneck (humans don't parallelize)
- Burn resources (human attention is expensive)

**r/K selection analogy:**
- r-selected: high reproduction, low parental investment → high autonomy, fast expansion
- K-selected: low reproduction, high parental investment → human-in-loop, careful growth

Early AI commerce = rapidly expanding frontier. **Submersion time is the dominant fitness trait.**

**Benchmark metric:**
$$\text{Autonomous Expansion Rate} = \frac{\text{Value Created}}{\text{Human Intervention Events}} \times \text{Submersion Duration}$$

Or: **How much value can you capture per unit of human attention?**

---

## Viral Examples / Evidence

**@pingthebird (Dec 16-17, 2025):**
- "This is real btw. It did everything by itself" - showing Claude in agent mode doing dishes
- "it cost more for Claude to do my dishes after 18 hours in agent mode than to hire a fucking maid"
- Key insight: cost-inefficient NOW but proves the loop works

**@cyp_ll (Dec 20, 2025):**
- "claude figured out how to control my oven"
- Wrote python code using requests library inline (`python -c`)
- **Mocked the API calls by itself** - figured out the interface without documentation
- 1.8M views, people losing their minds

The oven thing is important: Claude figured out an undocumented appliance API through exploration.