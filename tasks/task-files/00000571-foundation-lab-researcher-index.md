# Task #569 — Foundation Lab Researcher Index: Data Demand Intelligence

**Status:** todo
**Assigned:** agent (carnie)
**Created:** 2026-03-28
**Origin:** Jay ↔ Minh voice memo 2026-03-28 11:47 (ehoy-data/raw/voice-recordings/Jay-Ram-and-Minh-2026-03-28-1147.txt)
**Slack Thread:** https://menhguin.slack.com/archives/C0ADLG386VA/p1774735483013879
**Priority:** P1 — Jay explicitly said "priority number one" in the call

---

## Context

HUD has a growing supply of data vendors who want to sell data. The bottleneck is demand-side intelligence — knowing what each foundation lab actually needs to buy. Jay wants a comprehensive index of researchers at every major foundation lab to predict their data procurement needs. This feeds directly into HUD's data marketplace revenue engine: more precise demand intelligence → better vendor matching → more deals → Series B fundraising velocity.

Jay's exact framing: "I need you to index every single researcher at every single foundation lab and figure out what they do, what their previous research is, what data they would buy." He also wants this to support event invite targeting — knowing which researchers to invite to get alpha on upcoming data needs.

Jay wants an 80/20 of this today. The full system can iterate, but the initial index needs to be actionable.

## Objective

Build a structured, queryable index of researchers at foundation AI labs with predicted data procurement needs, sorted by lab funding capacity.

### Done-when

**End goal:** Structured dataset (CSV/JSON) covering researchers at top-15 foundation labs with: identity info, research direction, predicted data needs, confidence level. Jay can use it to prioritize outreach and match data vendors.

**Next milestone:** Initial index for top-3 priority labs (OpenAI, Anthropic, top Chinese lab) with ≥10 researchers each, including predicted data needs.

## Labs to Index (sorted by funding/spend capacity)

### Tier 1 — Western Majors
1. **OpenAI** — Jay explicitly named
2. **Anthropic** — Jay explicitly named
3. **Google DeepMind**
4. **Meta FAIR**
5. **xAI** — Jay explicitly named

### Tier 2 — Big Tech AI
6. **Amazon** (AGI team / Alexa LLM)
7. **Microsoft Research** (+ Phi team)
8. **Apple** (MLR)

### Tier 3 — Chinese Labs (Jay: "prioritise the Chinese researchers... they do good research")
9. **Moonshot AI / Kimi** — Jay explicitly named
10. **DeepSeek**
11. **Zhipu AI / GLM** — Jay explicitly named
12. **MiniMax** — Jay explicitly named
13. **ByteDance / Doubao**
14. **Baidu / ERNIE**
15. **01.AI (Yi)**

### Tier 4 — Funded Startups
16. **Mistral** — Jay knows people here; explicitly discussed
17. **Cohere**
18. **AI21 Labs**
19. **Reka**
20. **Reflection AI** — Jay mentioned "Tom, the data lead"

## Per-Researcher Schema

For each researcher, collect:

| Field | Description | Source Priority |
|-------|-------------|----------------|
| `name` | Full name | LinkedIn, company page |
| `lab` | Company/lab | Company page |
| `role` | Current title/position | LinkedIn |
| `team` | Specific team (pre-training, post-training, data, multimodal, etc.) | LinkedIn, papers |
| `linkedin_url` | Profile link | Search |
| `twitter_url` | X/Twitter handle | Search |
| `scholar_url` | Google Scholar profile | Search |
| `recent_papers` | Last 3-5 papers (title, date, arxiv link) | Scholar, Semantic Scholar |
| `research_themes` | Key research areas (e.g., "RLHF, constitutional AI, reward modeling") | Papers + bio |
| `predicted_data_needs` | What data types this researcher's work would require | **Inference from research direction** |
| `confidence` | Low/Medium/High — how confident is the prediction | Agent assessment |
| `notes` | Any additional context (known to Jay/Minh, event connection, etc.) | Memory, transcript |

## Demand Prediction Signals

Jay identified these signals for predicting what labs buy:

1. **Product roadmap** — "if they're really pushing coding, they need coding data. If they're pushing audio models, they need audio data." The product direction implies data needs more than the research papers do.
2. **Researcher hiring patterns** — "researchers tend to get hired because their previous thing is aligned with the company's new direction"
3. **Data company job postings** — Scale AI, Surge AI, Appen, Toloka, etc. Their hiring signals what labs are outsourcing. Jay: "those guys basically just outsource from the labs"
4. **LinkedIn bios + Twitter** — combine signals across platforms
5. **Recent papers** — what the researcher worked on → what data that work requires

## Execution Plan

### Phase 1: Lab Researcher Discovery
For each lab, identify researchers via:
- Company "team" / "research" pages
- Recent paper authorship (search arxiv for papers affiliated with each lab)
- LinkedIn search (company + "research" / "scientist" / "engineer" / "pre-training" / "data")
- Twitter/X bios mentioning the lab

### Phase 2: Profile Enrichment
For each researcher:
- Pull recent papers from Google Scholar / Semantic Scholar API
- Extract research themes
- Cross-reference with lab's known product direction
- Generate predicted data needs

### Phase 3: Data Company Cross-Reference
Scrape/search job postings and public signals from:
- Scale AI
- Surge AI
- Appen
- Toloka
- Labelbox
- Any other data vendors in HUD's network

Map these to lab demand patterns.

### Phase 4: Output & Formatting
- Structured CSV: one row per researcher
- JSON version for programmatic access
- Summary report per lab: "Lab X is likely buying [data types] because [evidence]"
- Store in ehoy-data or ehoy task output directory

## Parallelization Strategy

Embarrassingly parallel by lab. Each lab can be indexed independently:
- Spawn one subagent per lab (or per tier)
- Each subagent does discovery + enrichment for their assigned lab
- Aggregation agent merges outputs and does cross-reference analysis

## Constraints & Notes

- Jay has insider knowledge he can backcheck against — this is a first pass, not final truth
- Chinese researchers: Jay noted "Chinese people are cheap but they'll tell you what's good" — but primary goal is to find labs with money to spend on data
- Jay explicitly deprioritized Gemini researchers ("I would not do Gemini... not all of them")
- Jay knows people at Mistral (pre-training lead) — flag those for warm intros
- Reflection AI — Jay mentioned "Tom, the data lead" — flag for direct outreach
- Asuka is apparently doing data sales to Anthropic, Kimi, GLM, MiniMax — note overlap

## Progress

*(Agent fills this in during execution)*


## Data Sources

Finalized 2026-03-28 after discussion. Architecture: raw dump first (no scoring/filtering at collection), then ACH-style hypothesis formation against the evidence.

### Source 1: Researcher Index (per lab)
**What:** Every identifiable researcher at each target lab
**Fields:** Name, role, team, LinkedIn URL, Twitter/X handle, Google Scholar ID
**Enrichment per researcher:**
- Last 3-5 papers (title, date, arxiv link, abstract, co-authors)
- Recent tweets (last ~100 tweets, not just bio)
- LinkedIn activity where accessible (role changes, new connections)
**Why:** Foundation layer. Aggregated research output across a team reveals direction. Individual researchers leak intent through what they publish and post. Also serves Jay's secondary goal of knowing who to invite to events.
**Scrapability:** High via Scholar API, Semantic Scholar API, Twitter API/scraping, LinkedIn (harder, may need browser-based)

### Source 2: Job Postings (lab career pages)
**What:** Every open role at each target lab
**Fields:** Title, team/org, full description text, required skills, seniority level, date posted, source URL
**Enrichment:**
- Inferred capability domain (code, math, audio, vision, multilingual, RL/agentic, safety, data curation, etc.)
- Build vs. scale signal (senior = new initiative, junior/volume = scaling existing)
- Any mention of "data", "annotation", "evaluation", "vendor" in description
**Why:** Job postings are the lab's own declaration of what they're investing in. Volume of postings per domain = investment intensity. Seniority mix = maturity of initiative.
**Scrapability:** High via Greenhouse, Lever, Workday, Ashby (structured APIs). Also LinkedIn Jobs.
**Also include:** Hiring tweets from researchers/managers ("we're growing the team", "hiring for X") -- softer signals but often appear before formal postings.

### Source 3: Recent Hires + Researcher Mobility
**What:** People who joined each lab in the last 6-12 months
**Fields:** Name, previous org, previous role, current role at new lab, date of move, research background
**Why:** Who a lab poaches reveals what capability they're building. The source org and the hire's prior research tells you exactly what expertise transferred. Highest-alpha leading indicator: 3-6 month lead time, low alpha decay.
**Scrapability:** Medium via LinkedIn, supplemented by Twitter announcements ("excited to join X!")

### Source 4: Product + Roadmap Signals
**What:** Public signals about each lab's product direction
**Sub-sources:**
- Blog posts (official company blog, research blog)
- API/docs changes (new endpoints, new modalities, pricing changes)
- Beta/preview features (what's in testing)
- App store changelogs (mobile app updates leak features)
- Developer documentation (sometimes published before announcement)
- SDK/library updates (new input types, new capabilities)
- Model cards / system cards (safety evaluations reveal trained capabilities)
**Why:** Product direction directly implies data needs for the next iteration. "We launched a coding agent" means next version needs better code data.
**Scrapability:** High via RSS, web scraping, app store APIs

### Source 5: Rumors, Leaks, Internal Memos
**What:** Non-official signals about lab direction
**Sub-sources:**
- Tech press (The Information, Semafor, Bloomberg AI, Reuters)
- Reddit/HN threads (employees sometimes leak direction)
- Glassdoor reviews (occasionally mention projects)
- Leaked internal memos (when they surface publicly)
- Conference hallway chatter (Jay's in-person intel, not scrapable but should be captured when available)
**Why:** Rumors are noisy but sometimes the highest-signal source. An internal memo leak about "Project X focused on video understanding" is worth more than 50 job postings.
**Scrapability:** Medium via press articles, Reddit/HN search. Quality varies wildly. Tag confidence level on each item.
**Caveat:** Confirmation bias risk is highest here. Must be treated as hypotheses to test, not evidence to confirm.

### Source 6: Data Company Signals (Scale, Surge, Mercor, Appen, Toloka, Labelbox)
**What:** Job postings, blog posts, product launches, and hiring patterns at data vendors
**Fields:** Posting title, domain expertise required, date, source company
**Why:** Data companies are market makers -- their behavior reflects aggregate lab demand. "Hiring PhD mathematicians for annotation" = some lab is buying math data.
**Attribution challenge:** Hard to map specific postings to specific labs. Mercor/Scale don't usually say who the client is. Coincident-to-lagging indicator with attribution problem. Best used to validate hypotheses formed from other sources, not to generate them.
**Scrapability:** High via career pages, blog posts
**Ground truth approach:** When Jay has private knowledge of which lab a data company is serving, annotate that in the dataset to build attribution heuristics over time.

### Source 7: Acquisitions, Partnerships, Investments
**What:** M&A activity, strategic partnerships, corporate venture investments
**Fields:** Acquiring lab, target company, date, deal type, domain/capability acquired
**Why:** Acquisitions are the highest-commitment signal -- a lab literally bought a capability. Partnerships (especially with data companies or domain-specific startups) reveal data access deals.
**Scrapability:** High via Crunchbase, PitchBook, press releases, SEC filings (for public cos)

### Sources NOT Included (and why)
- **Patent filings** -- too noisy, too lagging. Most AI labs don't patent aggressively.
- **Compute procurement** -- reveals investment scale but not data type. Useful for sizing opportunity, not predicting what to sell.
- **Benchmark gaps** -- too public, lagging (model already trained), gaming is rampant. Low alpha.

---

## Analysis Framework: ACH (Analysis of Competing Hypotheses)

After raw data dump, apply ACH per lab:

1. **Generate hypotheses** about the lab's product direction / data needs
   - e.g., H1: "Anthropic's next major push is agentic tool use"
   - e.g., H2: "Anthropic's next major push is multimodal (vision+audio)"
   - e.g., H3: "Anthropic's next major push is enterprise/security"

2. **For each piece of evidence in the dump, check against ALL hypotheses**
   - Does this evidence support H1? H2? H3? Is it neutral?
   - Critically: look for evidence that DISCONFIRMS hypotheses (key innovation of ACH -- fights confirmation bias)

3. **The hypothesis with the least disconfirming evidence wins**
   - Not the most confirming evidence -- the least disconfirming. This distinction matters.

4. **Jay overlays private information** on top of the ACH matrix
   - In-person conversations, insider knowledge, relationship intel
   - The framework gives him a structured place to add his alpha

This means the raw dump must be high-coverage and unfiltered -- because ACH needs evidence that might disconfirm the "obvious" hypothesis. If we only collect evidence supporting the expected direction, the framework fails.


## Deep Research Queries (Finalized 2026-03-28)

Run via `deep_researcher_start` on Exa. 4 parallel queries.

### Query 1: Data Vendor Postings (Market-Level Demand Signal)

CONTEXT: We are an RL environment platform and data provider trying to understand what types of training data the top AI labs are currently procuring, so we can inform our own data offering priorities. Data annotation vendors like Scale AI, Surge AI, Mercor, and Appen serve as intermediaries — when a lab needs a specific type of data (e.g., PhD-level math annotations, multilingual text, code review), they contract these vendors to recruit and manage annotators. By analyzing what these vendors are currently hiring for, we can reverse-engineer what the labs are buying without needing direct access to the labs themselves. We need quantitative signals — posting counts, pay rates, domain breakdowns — not just qualitative descriptions.

QUERY: For Scale AI (including their Outlier expert platform), Surge AI, Mercor, Appen, and Toloka:
1. What domain-specific annotator/contractor roles are they currently posting for? Break down by domain: code/software, mathematics/reasoning, science (bio/chem/physics), medical, legal, multilingual/translation, creative writing, audio/speech, image/video, and general.
2. What are the posted pay rates for each domain? Note any premiums that suggest urgent demand.
3. How many active postings exist per domain (approximate counts)?
4. Any signals about which specific labs these postings serve (client mentions, project descriptions, required clearances)?
5. What has changed in the last 6 months — which domains are growing vs. declining in posting volume?

### Query 2: Lab Job Postings (Hiring as Intent Signal)

CONTEXT: We are an RL environment platform and data provider analyzing frontier AI labs' hiring patterns as a leading indicator of their product direction and data needs, to inform our own data offering priorities. When a lab posts job openings, the role descriptions often contain specific details about what they're building — domain expertise requirements, team descriptions, and project context that reveal strategic priorities months before products launch. We want to quantify this: how many roles, in which domains, at what seniority levels, and with what urgency. This helps us predict which types of training data each lab will need to procure in the next 6-12 months.

QUERY: For OpenAI, Anthropic, Google DeepMind, Meta AI, and xAI — analyze their current job postings (careers pages, LinkedIn, Greenhouse/Lever boards):
1. Total number of open AI/ML/data roles at each lab.
2. Breakdown by function: research, engineering, data operations/annotation, evaluation, product, applied.
3. Which specific technical domains appear most frequently in job descriptions? (code generation, mathematical reasoning, multimodal, agents/tool-use, safety/alignment, infrastructure, multilingual)
4. Seniority distribution per domain (intern/junior/mid/senior/staff/director+).
5. Any urgency signals: signing bonuses, "immediate start", multiple identical postings, re-posted roles.
6. Notable new teams or initiatives revealed by job postings (e.g., "joining our new Agents team" or "building our video understanding platform").

### Query 3: Model Marketing Copy + Benchmark Priorities (Per Lab)

CONTEXT: We are an RL environment platform and data provider trying to understand what capabilities each frontier lab is investing in, so we can align our data offerings to their priorities. When frontier labs announce new models, their marketing copy and benchmark selections reveal what they invested in during training. A lab that highlights coding benchmarks (HumanEval, SWE-bench) invested heavily in code data. A lab that emphasizes multilingual benchmarks invested in multilingual corpora. By systematically analyzing what each lab chooses to publicize — and importantly, what they don't mention — we can map their data investment priorities. We want specific benchmark names, scores, and deltas vs. previous models.

QUERY: For each of these labs — Meta AI, Google DeepMind, OpenAI, Anthropic, and xAI:
1. List their last 2-3 major model releases (2025-2026) with dates.
2. For each release: which benchmarks did they highlight in the announcement blog post? List specific benchmark names and scores.
3. What capabilities did the marketing copy emphasize most? (coding, reasoning, agents, multimodal, multilingual, safety, long-context, speed/efficiency)
4. What was the performance delta vs. their previous model on key benchmarks? Large jumps indicate heavy investment in that domain.
5. What did they NOT mention or downplay? (Absence of certain benchmarks can indicate areas they didn't prioritize.)
6. Include URLs to the announcement blog posts.

### Query 4: Leaks, Rumors, and Undisclosed Data Deals

CONTEXT: We are an RL environment platform and data provider trying to understand the full landscape of AI lab data procurement, including information that isn't publicly announced, to inform our data offering priorities. The most valuable competitive intelligence about AI lab data procurement is often non-public. Internal memos that leak, employee social media posts, investigative journalism from outlets like The Information, Semafor, and Bloomberg, and even legal filings from data licensing disputes — these sources reveal what labs won't say publicly about their training data strategy. We're looking for any breadcrumbs that reveal which labs are buying what data, from whom, at what scale, and what controversies have emerged around data sourcing.

QUERY: What significant leaks, rumors, investigative reports, or undisclosed deals related to AI training data procurement have surfaced in 2025-2026?
1. Leaked internal documents about training data strategy from any major lab.
2. Investigative journalism about data licensing deals (The Information, Semafor, Bloomberg, NYT, Reuters coverage).
3. Employee social media posts that reveal data procurement details (Twitter/X, LinkedIn, Reddit).
4. Legal filings, lawsuits, or regulatory disclosures related to training data sourcing.
5. Data vendor employee posts or reviews that mention specific lab clients or project details.
6. Any estimates of annual data procurement budgets by lab.
Cover OpenAI, Anthropic, Google/DeepMind, Meta, xAI, and any other labs where significant data procurement intel has surfaced.
