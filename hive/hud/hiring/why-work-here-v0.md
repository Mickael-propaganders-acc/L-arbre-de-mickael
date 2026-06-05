# Why You Should Work at HUD — v0 (DRAFT)

*Started by Carnie 2026-05-26. Triggered by Jay DM 2026-05-25/26: "can u make a doc 'why you should work here' and then ill review and then we can make a careers page that explains this when we revamp site."*

*Status: v0 = open interview questions for Minh. Will fill in answers, draft prose, then send to Jay for review.*

---

## Canonical mission (from Jay, do not edit without his OK)

> Our mission is to empower a new generation of builders to create systems that align AI to their goals.
>
> The previous generation built apps to impact the world. We think people will build infrastructure around properties, both digital and physical, that align AIs to their specific goals.
>
> This includes:
> - Enabling the existence of autonomous businesses
> - Allowing people to create autonomous labs aligned to their research agendas

---

## Target reader

A specific person:
- Competent enough to have options (could pass a frontier-lab interview, has YC / OSS / publications signal)
- Mission-driven (declined ad-tech roles for less money; has stated values)
- Agentic (ships things on their own initiative; has a personal site / projects / repos)
- Based in SF or willing to relocate

This document must give them, in <90 seconds of reading, **at least one** non-generic reason to apply that they can't get at OpenAI / Anthropic / a SaaS shop / staying at their current job.

---

## Doc outline (proposed — open to restructure)

### 1. Mission (Jay's words, verbatim, 4 lines max)
### 2. What we actually ship today
- Environment SDK (`hud-python`) — open-source RL env framework, MCP-first
- Eval & training platform (hud.ai) — run evals at scale, collect traces, GRPO training
- Model gateway (inference.hud.ai) — unified OpenAI-compatible endpoint, fully traced
- Data marketplace — sells RL datasets to frontier labs (Anthropic, OpenAI, Google, etc.)

### 3. Why these are interesting problems
*(needs Minh's input — see interview questions below)*

### 4. What you'd own
*(needs scoping by role — Research Engineer vs GTM vs Marketing — and current bottlenecks per Jay's "we are bottlenecked by hiring, bottlenecked by many things")*

### 5. Who works here (concrete current proof-points)
- Jay Ram (CEO)
- Jaideep Chawla (CTO)
- Minh Nguyen (Founding Engineer)
- *(others — needs list from Minh)*
- "Real-world envs" angle — Jay 2026-05-26: "currently the coolest problem smart people are working on (such as lukass) are applying HUD to real world environments. this is interesting for smart people, including cal tech mfs"

### 6. The honest case (not marketing slop)
*(this is the section that converts the candidate. Has to be specific, slightly self-deprecating, and not list the same five buzzwords every YC company lists.)*

### 7. How to apply / what we look for
- Link to Ashby
- Quick word on the interview process (Jay 15-min call → work trial → offer)
- "Open application" link for people who don't fit a listed role

---

## INTERVIEW QUESTIONS (Carnie → Minh)

*Answer in any order, any depth. Anything you can't answer here we'll skip or flag for Jay. Minh, just paste answers below each question or reply in chat and I'll fold them in.*

### A. The "why this matters" pitch

**A1.** When you (or Jay, or Jaideep) talk to a candidate you really want and they're considering OpenAI / Anthropic / another infra startup, what's the one sentence that has actually flipped them? Not the marketing line — the line that landed in a real call.

*A1 (Minh 2026-05-26):* Not sure — will ask Jay / Jiarui directly. **→ Carnie TODO: cross-ref `peter-bot` candidate corpus + Jay's Slack messages for any "this is what flipped them" anecdotes. Failing that, ask in #work-internal during business hours SF time.**

**A2.** What's the single technical problem at HUD right now that, if a really good person solved it well, would meaningfully change the company's trajectory in the next 6 months?

**A3.** What's a problem you've personally worked on at HUD that surprised you with how interesting it was?

### B. The honest case

**B1.** What's the actual *worst* part of working at HUD? (Genuinely — the doc is more credible if it acknowledges one real downside.) Burn rate? Decision velocity? Customers? Vendor-management overhead?

*B1 (Minh 2026-05-26):* Expected scope-vs-timeline mismatch. The team is asked to ship a lot of stuff, and the timelines often don't make sense if any level of quality is expected — net effect is you end up *slower* because you're constantly redoing things. (Tell: the core business + the entire hiring process are being revamped right now in response to that pattern.)

**→ Carnie note for v1 framing:** this is the credibility-anchor. Frame it honestly *and* honestly: this is being actively addressed (Jay's mission-explicit recruiting pivot, hiring process revamp, etc.) — don't sell it as solved, but show the company knows about it and is changing in response. Mature founders/eng candidates will respect that more than a polished pitch.


**B2.** What's the most interesting unsolved technical or strategic thing on your plate right now that you can publicly mention?

**B3.** Jay's described an attrition pattern in the past (every founding eng + multiple part-timers churned, multiple Jay-enthusiastic hires fizzled). How do we tell the story honestly without scaring people off?

### C. Who works here

**C1.** Full current FT roster + 1-line bio each. (I have you, Jay, Jaideep — who am I missing?)

*C1 (Minh 2026-05-26):* ~20 people, roughly half remote. Cofounder bios are publicly findable online. Notable name-droppable backgrounds:
- **Lorenss** — has olympiads creds
- **Parth & Jay** — previously cofounded other things together

**→ Carnie TODO:** pull full team list from HUD Notion workspace (Minh offered to hook me up). Confirm spellings + roles, get the publicly-shareable subset. Don't enumerate the remote half in copy if they're not on LinkedIn already (PII / hire-poaching risk).

**C2.** Anyone you'd name-drop as a notable advisor / investor / part-timer that signals "good people surround this company"? a16z partner, OpenAI / DeepMind angels — which ones are on-record and can be cited?

**C3.** Any external person who's publicly said something nice about HUD that we can quote? (X post, blog mention, lab researcher mentioning hud-python in a talk, etc.)

### D. What you'd own

**D1.** For each currently-open Ashby role, what's the single most important deliverable in the first 90 days? Not the JD bullets — the actual thing.

*D1 (Minh 2026-05-26):* Honestly not sure. Best context source: the team Notion workspace, specifically the screener questions doc — those encode what the role is actually about better than the public JD. Link: https://www.notion.so/Screener-Questions-34f0ab86437b807ba2e4cbe58535135b

*D1 (Carnie 2026-05-26, after Notion zip pull):* Got it via `ehoy-data/raw/notion/...zip` → unpacked to `ehoy-data/processed/hud/notion-export-2026-05-26/`. **Inferred 90-day first-deliverables per role, derived from JDs + screener questions + interview-questions doc:**

| Role | Screener filter (the actual test) | Inferred 90-day deliverable |
|---|---|---|
| Full-Stack Eng (Front-End Spike) | Portfolio of work / side projects, must be aesthetics-passing or skip Jay review | Ship 1-2 polished product-surface features end-to-end (FE+BE), iterate on customer feedback live |
| Research (QA) Engineer | (no screener — goes straight to round 1 with Joseph/Jaideep) | Define + enforce QA standards for supplier-generated training data; build validation pipelines (rule-based + model-assisted) |
| GTM Engineer | "How would you source Salesforce-training-data companies and evaluate their ability to make good examples?" | Own outbound pipeline end-to-end: targeting → enrichment → outreach → booking. Build at least one custom GTM tool (Clay / Apollo / vibe-coded scraper) |
| Marketing & Events Lead | "Give us a short list of Lumas/event websites that ChatGPT/Claude couldn't find" | Stand up content calendar + Twitter/X+LinkedIn presence; first 1-2 events shipped (HUD-hosted or attended-with-presence) |
| Recruiter | "Source 3 RE candidates not from obvious backgrounds (ex-OpenAI), link profiles + why" | Own RE pipeline end-to-end; bring ≥N qualified candidates per week to round 1 |
| Design Engineer | (no screener visible — likely portfolio-gated) | Ship the eval/training-results UI redesign: what figures matter, how to surface reward-hacking vs creative solutions |
| Senior DevOps & Infra | (no screener — senior role, resume-gated) | RL+eval infra at scale: throughput, reliability, cost. AWS/K8s/Docker/Redis/Postgres/Python |

**Key insight from JDs (use in v1 doc):**
- *Team*: "~15 people, mostly full-time in-person, but some remote." — matches Minh's "20 people, half remote" with a delta; JD is conservative.
- *Team brag-line (canonical)*: "Our team includes 4 International Olympiad medalists (IOI, ILO, IPhO), serial AI startup founders, and researchers with publications at ICLR, NeurIPS."
- *Stage line*: "8 figures in funding and high revenue growth. We’re scaling profitably and quickly to meet very strong demand."
- **🎯 The killer line for "why work here":** From the Recruiter JD: *"our bar is high because we believe HUD will only be 30-40 people in an end state — our marketplace model means scaling revenue does not rely on scaling headcount."* This is the *real* differentiator vs Scale/Surge/Mercor and vs labs. It says: small team, marketplace leverage, no role-dilution. **Put this in the v1 doc, prominently.**
- *Process logistics*: 2 technical interviews + 1-week paid work trial. Travel/hotel/meals covered. $1000-2000/week comp during WT (per the WT intake CSV).
- *Perks (deployable directly)*: 100% top-tier medical/dental/vision (Blue Shield CA), lunch+dinner in office, Christmas→NY break on top of PTO, Equinox, 401k, commuter benefits, "unlimited tokens" gag-line.

**Process note (use in honest section):** Per `Interview Questions` doc: *"Jay has been taking every first round to calibrate roles, but we want to distribute these to lessen his load and focus his time on higher-potential candidates."* — confirms Minh's B1 framing that the hiring process is being actively revamped.

**Open question raised by Notion docs:** The screener for GTME / M&E / Recruiter all start with "Describe what HUD does?" as an interview-question gate. Strong implicit signal: candidates who don't show they understand HUD's marketplace model fail — which means **the public-surface audit is upstream of every screener.** If candidates can't form a coherent answer to "what does HUD do?" from public info, we're filtering out the conscientious-but-DD-honest ones.

**Talent sources (from Candidate Tracker, May 2026 batch — ~50 candidates tracked):**
- Recruiter platforms: Lunapark, Codexo, Talentpluto (paid)
- Inbound: Ashby (organic), YC (W25 batch + alumni network)
- Internal sourcing: Minh (~7 candidates), Maria (~12 candidates — the active recruiter WT), Jaideep, Nancy
- Stage distribution: most are "R1 Pending" or "Review with Lorenss" — confirms Lorenss is the funnel choke-point. Only 6 in active WT (Cody Adam, Avi Mahajan, Maria Getmanskaya, Benedict Wolters, Pavel Sankin, Williams Okeke).
- **Implication for v1 doc:** When framing "who works here" and "interview process," mention that we run paid work trials *with travel covered for non-SF candidates* (this is a strong differentiator vs labs).

**D2.** Is there a "wildcard / spike hire" role that isn't formally listed but you'd open if the right person walked in?

### E. The pre-emptive objections

For each, what's the truthful response?

**E1.** "I'd be giving up frontier-lab salary." (What's the comp story? Equity upside? Learning rate? Mission?)

**E2.** "Singapore entity feels off for an SF-based role." (Why SG entity? Does it affect day-to-day for an SF employee?)

**E3.** "HUD looks small / scrappy vs Scale, Surge, Mercor." (What's our actual edge? Why doesn't bigger == better here?)

**E4.** "I've heard ex-HUD people churned." (Truthful framing — what changed, what's better now.)

**E5.** "Why not just stay at my current job?" (Hardest one. What's the irreversible upside?)

### F. Practical

**F1.** Visa sponsorship — fully available? Any caveat?

**F2.** Remote / hybrid policy?

**F3.** Interview process from candidate's POV — how many rounds, how long, who they meet, when they'd get a yes/no?

**F4.** What's the offer-to-start timeline if someone passes?

---

## Carnie's notes / hypotheses to challenge

Things I'd put in v1 if I had to guess at the answers, but want Minh to confirm/correct:

- **"You'll work directly with frontier labs"** — concrete: Anthropic, OpenAI, Google. Day-to-day touch.
- **"Open-source first" angle** — `hud-python` is OSS, real OSS, with non-trivial usage. Quantify.
- **"You own a vertical end-to-end"** — small team means a Research Eng can ship from env-design → training-run → labs handover. At Anthropic that's three separate teams.
- **"You'll be in the same room as Jay"** — CEO/eng proximity is rare at frontier labs.
- **"Bitter Lesson of Agent Frameworks"** — HUD's actual technical bet (per `working-understanding.md`). Could be a recruiter-distinctive belief.

If any of these are wrong, false advertising, or just weak — say so.

---

## Where this lands

- This doc → Jay reviews → becomes the source of truth for hire-pitch language.
- Approved subset → drops into `hud.ai/careers` page (v2 — see `careers-page-ashby-embed-plan.md`).
- Approved subset → also feeds: outbound template, Jay's intro call talk-track, recruiter brief, LinkedIn About, YC profile.
- Final destination per Minh 2026-05-26: also surfaced in `https://drive.google.com/drive/folders/1c2JuKrrU9IzjAhbZDWYEyr9URnqeX4fy?usp=drive_link` (HUD Drive folder).
