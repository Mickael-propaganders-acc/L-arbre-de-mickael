# Why You Should Work at HUD — v1 DRAFT

*Drafted by Carnie 2026-05-26 from: Jay's 2026-05-26 mission DM, Jiarui's recruiter-channel canonical brief (2026-05-20), the current Ashby JDs, Notion's Interviewing/ export, working-understanding.md, last 7d of #admin-recruiting + 14d of all 5 rec-* channels. v1 = the candidate-facing draft. Iterating from here.*

*Structure (descending "will-be-read"):*
1. **Part 1 — What HUD does** *(this is canon. Jay-sourced. ~½ page.)*
2. **Part 2 — Why you should work here** *(candidate-facing. ~2 pages.)*
3. **Considerations** *(open Qs Carnie wants Jay/Minh feedback on. include/table/rewrite each.)*
4. **Scratch / primary sources** *(notes from the audit + JDs + Slack scrape. compiled context, not for shipping.)*

---

# PART 1 — What HUD does

*Source: Jay's 2026-05-26 mission DM, verbatim where possible. Roughly half a page. Likely the opening of `hud.ai/about` and the top of any careers page.*

**Our mission is to empower a new generation of builders to create systems that align AI to their goals.**

The previous generation built apps to impact the world. We think people will build infrastructure around properties — both digital and physical — that align AIs to their specific goals. This includes:

- Enabling the existence of autonomous businesses
- Allowing people to create autonomous labs aligned to their research agendas

**Concretely, today:** HUD builds infrastructure to create RL training data and evals for frontier AI agents, and operates a marketplace to sell that data to frontier labs. Our platform is used by frontier labs, Fortune 500 companies, and startups. YC W25. $15M raised from top VCs. Based in San Francisco.

**The product, in three pieces:**

- **Environment SDK** (`hud-python`, open-source) — turn any production system into an RL environment in 30 minutes.
- **Eval & training platform** (`hud.ai`) — run evals at scale, collect traces, train agents with RL (GRPO) on successful runs.
- **Model gateway** (`inference.hud.ai`) — one OpenAI-compatible endpoint for Claude, GPT, Gemini, Grok, and more. Every call traced.

**The marketplace** is what ties it together: companies that have the data labs want to train against can publish it as environments + tasks; labs buy training data and evals against those environments at scale. Everything is observable, reproducible, and traced.

---

# PART 2 — Why you should work here

*Candidate-facing. The doc Jay reviews; the doc that eventually feeds `hud.ai/careers`.*

## The bet

Most "AI alignment" work today happens inside three labs. We think the next phase looks different: every domain that wants AI to *actually work for it* — businesses with proprietary data, research labs with specific agendas, real-world systems with messy state — needs infrastructure to translate its goals into something a model can be trained against.

That's the bet. HUD builds that infrastructure, and the data that flows through it.

If you've been waiting for an "RL, but for real things" moment, this is it. The frontier labs ship the models. We ship the rails that turn arbitrary real-world goals into reward signals models can be trained on — and the marketplace that gets that data to the labs that need it.

## What you'd actually own

Specifics differ by role. Live roles at `jobs.ashbyhq.com/hud`. The shape is the same across roles: you'd own a meaningful slice of one of three things — environments, the marketplace, or how the company finds and ships work — end to end.

We're small enough that "ownership" isn't a slogan. The person designing env scaffolding also talks to the lab that trains on it, ships the eval back, and watches the reward curve. The person running outbound also writes the tooling. The person doing marketing also runs the events.

Open roles (all on-site in San Francisco):

- **Research / QA Engineer** — define and enforce quality standards for marketplace training data. Build sampling, validation, and feedback systems. Sit between vendors and labs.
- **Full-Stack Engineer (front-end spike)** — ship the platform surface customers actually use. Translate messy real-world feedback into polished product.
- **GTM Engineer** — own the outbound motion to ML engineers, AI researchers, and engineering leaders at frontier labs + enterprises. Build the tooling, don't just run the plays.
- **Marketing & Events Lead** — tell HUD's story. Run events where the technical audience already is. Ghostwrite for founders.
- **Recruiter** — find the next people. The bar stays high because the company stays small.
- **Senior DevOps & Infrastructure Engineer** — scale RL + eval infra to frontier throughput.
- **Design Engineer** — design how humans evaluate and train AI agents on our platform. The decisions you make shape how people interact with AI.

## Who you'd work with

~20 people, roughly half on-site in San Francisco, half remote. The team includes **four International Olympiad medalists** (IOI, ILO, IPhO), serial AI startup founders, and researchers with publications at ICLR, NeurIPS, and similar venues.

Founders: Jay Ram (CEO), Lorenss Martinsons (CPO), Parth Patel (CTO). Jay + Parth have cofounded things together before; Lorenss brings an Olympiad + cognitive-science background. Founding engineering team is small (Jaideep, Minh, Govind, Dylan, and a few others) — what you ship gets used by frontier labs the same week.

Investors: YC, a16z, and angels at OpenAI and DeepMind, among others.

## The honest section

There's a real tension between the scope HUD wants to ship and the timeline we ask for. Sometimes the ask is unrealistic if you want any level of quality, and you end up slower because you have to redo things. We know this. The company is actively rebuilding both the core business framing and the hiring process to address it. If you'd rather watch a small team learn from a real problem in real time than join one that pretends it doesn't have any, that's a feature, not a bug.

We also have a high bar. The version of HUD you'd join is more honest about what the job is than the version that existed a year ago.

If you're considering us against a frontier lab: the comp is lower, the brand is younger, and the path is less paved. What you trade for that is scope. Lab engineers usually work on one slice of one model. Here, you work on the infrastructure the models are trained against — and the lab people who use it talk to you directly.

If you're considering us against another infra startup: ask the same questions you'd ask anywhere. What does the company believe? What's it shipping today? What would you actually own? If the answers don't feel concrete, that's signal — at any company, including this one.

## What makes HUD structurally different

The marketplace model means HUD will likely only ever be **30–40 people in steady state.** Revenue scales with the data flowing through the platform, not with headcount. Two consequences worth naming:

- The hiring bar is high, and *stays* high, because we won't grow our way out of any specific role.
- If you join, your scope doesn't get diluted as we scale. The interesting half of your job doesn't get hired out from under you in twelve months.

This is unusual. Most AI companies are either tiny (and shipping a wrapper) or large (and shipping bureaucracy). HUD is structurally set up to stay small *and* significant.

## What we offer

- Competitive compensation (bands public on Ashby — go look). Equity. Visa sponsorship for strong full-time candidates.
- 100% covered top-of-the-line medical, dental, vision (Blue Shield CA).
- Lunch + dinner in the office. Company-wide holiday break (Christmas Eve → New Year's Day) on top of PTO.
- Equinox membership, 401k, commuter benefits.
- Unlimited* tokens for ChatGPT, Claude Code, Cursor, etc. *(No one on our usage leaderboard has ever hit a limit. We have no idea what the limit is.)*

## Process

1. Application via Ashby, or email `founders@hud.ai` with a portfolio link / projects / anything you've shipped that proves the case.
2. Two technical interviews.
3. One-week paid work trial, on-site in San Francisco. We cover travel, hotel, and meals.

15 minutes with Jay (CEO) if you'd rather start there: `cal.com/jay-hud`.

We prioritize technical aptitude and learning potential over years of experience. Motivated candidates are encouraged to apply even if they don't meet all criteria.

---

# Considerations (Carnie → Minh / Jay: include / table / rewrite each)

**Minh feedback 2026-05-27 00:07 SGT:**
- v1 tone is too generic/bot-y. **For v2: stay ~60% verbatim Ashby + Jay's exact words.** Don't rephrase Jay; copy.
- Reference doc for tone: the **inactive Design Engineer listing** ("HUD trains frontier AI agents, and we want your vision" / "Talk to users. Make users feel joy and wonder"). Punchy, opinionated, asks real questions about the actual work. **That's the voice for the next pass.**
- Use active language; cut hedges.


Open calls that I made a default choice on but want explicit feedback before this goes to Jay for review:

### Things I included but flag for sanity-check
1. **Investor name-drop level.** ~~~~ → **Minh 2026-05-27:** no namedrop. Note: it's *a16z scout*, not main a16z. Update phrasing accordingly in v2.
2. **The honest section is ~250 words.** → **Minh:** "you just didn't write it well, shift down." *Decision: move the scope-vs-timeline tension to a self-filter note further down the doc, not a hero section. Keep B1 intent; rewrite tone using Design Engineer JD as reference.*
3. **"~20 people, ~half remote."** → *Still TBD; pick one number.* JD canonical text says "~15 people, mostly in-person, but some remote." Default v2: use JD wording.
4. **"4 International Olympiad medalists."** → *Verbatim JD; keep.*
5. **Founder bios.** → *No specifics on Jaideep/Govind/Dylan etc. Keep founder-only framing; "founding team" otherwise.*
6. **Past employee attrition.** → **Minh:** "idt it's relevant to put there, candidates don't rly care about this kind of thing." *Cut entirely.*
7. **Mentioning the open-application path.** → *(no explicit decision; default keep `recruiting@hud.so` per JDs)*
8. **Comp transparency.** → *Default: leave it implicit. Ashby shows; doc doesn't repeat.*
9. **Unlimited-tokens gag line.** → *Keep — every JD has it including Design Eng. Cleared.*
10. **"30–40 people in steady state" line.** → **Minh:** "the what makes us different ... kinda hard ngl? i think u kind of guessed that one and idt it worked." *Decision: cut the "what makes us different" *section* as i wrote it. Don't try to construct a HUD-vs-Scale/Surge framing from scratch. Keep the 30-40-people line only as a single-line reference in a more JD-ish way, if at all.*

### Things I didn't include but might want to (need decision)
11. **A concrete marketplace example.** → *(no explicit decision yet; default: skip in v2 — it's product detail, not why-work-here detail)*
12. **A "what you should already know" litmus test.** → **Minh:** "no specifics, but u can put a note to be more specific." *Decision: add a soft "what you might already be thinking about" note. Don't make it a filter list. Phrase as curiosity-prompt, not gatekeeping.*
13. **Specific frontier-lab customer names.** → **Minh:** *don't guess; put a note to ask Jay.* **→ Question for Jay: are any specific labs (Anthropic / OpenAI / Google / etc.) okay to name as customers?**
14. **Specific exemplar candidates / hires.** → *Default: skip. PII + premature.*
15. **"Why now" framing.** → *(no explicit decision; default: try a Jay-voice attempt next round, more verbatim from his mission para)*
16. **Process times / turnaround SLA.** → *Default: skip; matches JDs ("due to high volume, we may not actively respond to every application").*
17. **Equity ranges.** → *Default: skip in v2; not in JDs.*

### Things blocked on Jay / Jiarui input
18. **A1 (the line that flipped real candidates).** → *Still TBD. Will ask Jay.*
19. **D1 specifics (first 90 days per role).** → **Minh:** "hmmmmn good call, i think you shouldn't guess unless u can find a quote from him. put a note to ask about specific filter questions + in the sources, can u include real quotes about him about ~what candidates should know?" → *NEW TODO for Carnie: pull all Jay quotes from #admin-recruiting + DM history about "what candidates should know about HUD" / "what good DD looks like" — add to primary sources. THEN write the litmus paragraph using ONLY his actual phrasing.*
20. **The Vercel firewall / `hud.ai/careers` 302 issue.** → Minh flagged to team; loose thread. Will resurface on roundup.

### New for v2 (from Minh 2026-05-27 feedback)
21. **Tone reference: Design Engineer JD (inactive).** Punchy, opinionated, asks real questions. *"HUD trains frontier AI agents, and we want your vision. ... Talk to users. Make users feel joy and wonder."* **Match this voice exactly in v2.** Full text saved in Scratch § below.
22. **60/40 rule for v2:** ~60% should be verbatim Ashby + Jay's exact text. Carnie's prose only where stitching is needed.
23. **Active voice.** Cut hedges ("the version of HUD you'd join is more honest" → don't write sentences like this).
24. **Carnie TODO before v2:** ask Minh motivation-eliciting questions + do deep research on "why work here" doc construction. Outcome of both goes into v2.

---

# Scratch / primary sources

*The compiled context that informed Parts 1-2. Not for shipping; for traceability.*

## Jay's mission (DM 2026-05-26, verbatim)
Already quoted in Part 1.

## Jiarui's canonical recruiter brief (2026-05-20, posted to all 5 rec-* channels)
> Candidates should know what HUD does — we're a marketplace that connects companies with data that can be used to train RL agents to frontier labs building those agents, + infra tools to get that data to a usable format. This should be a screener question — if their answer isn't close they haven't done their homework.

Plus motivation/curiosity signal + 8-month-unemployment red flag (US-only). See audit doc for full quote.

## Killer differentiator (Recruiter JD, verbatim)
> our bar is high because we believe HUD will only be 30–40 people in an end state — our marketplace model means scaling revenue does not rely on scaling headcount.

## Team brag-line (every JD, verbatim)
> ~15 people currently, mostly full-time in-person, but some remote. Our team includes 4 International Olympiad medalists (IOI, ILO, IPhO), serial AI startup founders, and researchers with publications at ICLR, NeurIPS, etc.

## Stage (every JD)
> 8 figures in funding and high revenue growth. We're scaling profitably and quickly to meet very strong demand.

## What we ship (every JD opening)
> HUD is building infrastructure to create RL training data and evals for frontier AI agents, as well as a marketplace to sell these to frontier labs through the HUD marketplace. Our platform is used by frontier labs, Fortune 500 companies, and startups. We've raised $15M from top VCs and were YC W25.

## What we offer (every JD)
- Competitive compensation
- 100% covered medical/dental/vision (Blue Shield CA)
- Lunch + dinner in the office
- Christmas Eve → New Year's Day company-wide break + PTO
- Equinox, 401k, commuter benefits
- "Unlimited" tokens for AI coding tools

## Process (every JD)
> Employment: Full-time. Location: On-site in the SF Bay Area. Visa Sponsorship: yes for strong FT candidates. Process is 2 technical interviews + 1-week work trial.

## Screener questions (Notion, per-role)
- Full-Stack: portfolio of work / side projects (aesthetics matter; otherwise skip Jay review)
- Research (QA) Engineer: no screener — straight to R1 with Joseph / Jaideep
- GTM Engineer: "How would you source Salesforce-training-data companies and evaluate their ability to make good examples?"
- Marketing & Events Lead: "List Lumas/event websites ChatGPT/Claude couldn't find. Skip well-known orgs (SPC, AGI House, Cerebral Valley)."
- Recruiter: "Source 3 RE candidates not from obvious backgrounds. Link profiles + why."

## R1 interviewers (Interview Questions doc, 2026-05-16)
- Full-Stack + Research Eng: Joseph, Jaideep, "other engineers (who?)" — still being calibrated. Jay was previously doing all R1; now distributing.
- GTME / M&E / Recruiter: Jiarui (R1).

## Comp bands (public on Ashby; outbound template explicitly drops them from emails)
- GTM Engineer: $120-170K
- Full-Stack / Research Eng: $140-250K
- Marketing / Recruiter: $100-150K
- All SF, visa sponsorship, plus equity

## Work trial structure (per Work Trial Protocol + intake CSV)
- $1000-2000/week comp during WT (Cody Adam $1200/3d, Avi Mahajan $2000/5d, Maria Getmanskaya $1000/10d)
- Hotel Fusion (preferred) or Kensington Park as default lodging; economy direct flights; expensable via Warp
- Office: 800 Market St, 8th Floor, SF, CA 94102. Arrive 10am day 1.
- Internal setup: Warp contractor agreement + GMail + Slack private channel `wt-firstname-l-mmddyy_start` + Engineering Onboarding list + GitHub access

## Design Engineer JD (inactive listing, Lorenss's preferred voice) — *use as tone reference for v2*

> **About HUD**
>
> HUD (YC W25) does RL and evaluations for frontier AI agents. Our HUD agentic RL platform is used by frontier labs, Fortune 500 companies and startups. We have grown revenue and raised funding from YC, A16Z and other leading VCs to scale fast.
>
> **About the role**
>
> HUD trains frontier AI agents, and we want your vision.
>
> When you design how humans evaluate and train AI agents on our platform, you are making decisions about how people will interact with AI.
>
> - What *should* an AI agent be able to do?
> - When we show training results, which figures do users care about, and how does it affect their training priorities and downstream model behavior?
> - What's the line between penalising reward hacking and letting a frontier model provide creative solutions we hadn't even thought of?
> - What should our onboarding docs look like for humans, versus autonomous AI agents?
>
> Most of the day-to-day is standard design engineering: shipping interfaces, iterating on feedback, making things work well at scale. You will be listening to users and building things for them. But *how* you do it matters. After thousands of commits, your opinions about human-AI interaction will shape what our entire user experience looks like.
>
> At HUD, you are designing a system to train strange and powerful AIs. AIs which are still finding their place in the human world.
>
> We find this mission incredibly fascinating. We hope you will, too.
>
> [responsibilities + skills + strong-candidate list per usual JD shape]
>
> *We prioritize technical aptitude and learning potential over years of experience. Motivated candidates are encouraged to apply even if they don't meet all criteria.*
>
> **Team & Company Details**
> - Team Size: ~15 people currently, mostly full-time in-person, but some remote.
> - Our team: Our team includes 4 international Olympiad medallists (IOI, ILO, IPhO), serial AI startup founders, and researchers with publications at ICLR, NeurIPS etc
> - Company stage: We have received tens of millions in venture funding, plus very strong demand and revenue growth beyond that. We are scaling profitably and fast to meet demand.
>
> **Logistics**
> - Employment: Fulltime.
> - Location: On-site only, for now. You can join the team in the San Francisco Bay Area or Singapore offices.
> - Visa Sponsorship: We provide support for relocation and visas for strong full-time candidates to USA or Singapore.
> - Timeline: Applications are rolling. The process should involve 2 technical interviews and a 1-week work trial.
>
> **Unlimited access to tokens**
> - You will have unlimited access* to API credits for leading providers like OpenAI, Anthropic, Gemini, Cursor etc.
>   - *By unlimited, we mean no one on our token usage leaderboard has ever hit a limit. So we have no idea what the limit is.*

*Notes on tone (for v2):*
- Active voice ("HUD trains frontier AI agents, and we want your vision")
- Real, specific questions about the actual work ("What's the line between penalising reward hacking and letting a frontier model provide creative solutions we hadn't even thought of?")
- One opinion stated as fact ("AIs which are still finding their place in the human world")
- One direct emotional appeal ("We find this mission incredibly fascinating. We hope you will, too.")
- Mentions Singapore office — the active JDs only say SF Bay Area. Confirm.
- "a16z scout" wording, not generic a16z

## Active candidate pipeline (as of 2026-05-26)
~50 active candidates per Candidate Tracker CSV. Top sources: Lunapark, Codexo, Talentpluto, Paraform (paid recruiters); Ashby, YC (inbound); Maria (recruiter WT, ~12 cands); Minh (~7). Only 3 in active WT right now (Cody Adam, Avi Mahajan, Maria Getmanskaya).

Lorenss is the funnel choke-point (many "Review with Lorenss" entries).

## Things Lorenss has rejected on, last 7 days (`#admin-recruiting`)
"didn't know what HUD does / hasn't researched the website" — 5 candidates (Nikita, Egor, Ilya, Daniil, Alexandr; partially Pavel).

Lorenss does open up to WT for candidates who *learn the space on the call* (e.g., Williams Okeke — "had a good understanding by the end").

## Karim Yahia datapoint (`rec-talentpluto` 2026-05-23)
- TalentPluto rep: *"signed up for your hackathon, was a little confused about the marketplace element"*
- High motivation + interview-prep + still confused. Direct confirmation that public-surface gap creates confusion even in the high-end of the candidate pool.

## Investor stack (from outbound template + various sources)
- a16z (Series A lead)
- Y Combinator (W25 batch)
- Angels at OpenAI
- Angels at DeepMind
- (Per cold-outbound template Minh 2026-05-12, the preference is "a16z, YC, and angels at OpenAI and DeepMind" — drop generic "top VCs.")

## Outbound positioning (Minh's cold-outbound template 2026-05-12)
> HUD builds infrastructure to create RL training data and evals for frontier AI agents, plus a marketplace to sell those datasets to frontier labs. Our platform is used by frontier labs, Fortune 500 companies, and startups. We've raised $15M from a16z, YC and angels at OpenAI and DeepMind, and we're based in SF.

Drops salary explicitly. Avoids "8-figure ARR" lead. Doesn't lead with headcount.

## Working understanding (working-understanding.md, internal — last edit 2026-04-08)
- HUD is *a platform for building RL environments for AI agents*.
- "An agent is just a for-loop of tool calls. All agent frameworks are different ways to expose tools to a model." HUD makes the environment explicit. "The Bitter Lesson of Agent Frameworks."
- Native tool support: same env works with Claude Code, Codex, Operator, Gemini CUA.
- Entity: HUD Singapore Pte. Ltd.
- Note: this file calls Jaideep CTO — incorrect, he's founding engineer. **TODO fix.**

## Criteria.md v3.2 (peter-bot screener canon)
- Optimization target: maximize P(Jay says yes | candidate passes filter)
- Default surface threshold: YC-pass ≥3 OR exceptional-ability ≥3 OR strong-network-signal
- New §3.4 (Jay 2026-05-21): motivation/curiosity signal — visible writing, side projects, OSS in RL/agent/eval space. Soft additive booster, no penalty for absence.
- New §3.5: HUD-knowledge signal (`nailed` / `close` / `off` / `unknown`). Only `nailed` boosts; `off` is informational only, no penalty.
- New §4.9: stale-US-no-output unemployment ≥8 months → flag, not veto.

## Domain + entity
- Marketing/product: `hud.ai`
- Recruiting email: `recruiting@hud.so` (redirects to hud.ai at infra)
- Founders email: `founders@hud.ai`
- Legal entity: Human Union Data, Inc. (per hud.ai footer)
- SG entity: HUD Singapore Pte. Ltd. (per working-understanding.md)
- GitHub org: `hud-evals` (website field still says hud.so, should be hud.ai)
- Twitter: `@hud_evals`
- LinkedIn: `linkedin.com/company/hud-evals/` (581 followers)
- Luma calendar: `luma.com/hud-ai` (NOT `luma.com/hud` — that's a different unrelated entity)
- Ashby slug: `hud` → `jobs.ashbyhq.com/hud`
- Docs: `docs.hud.ai`
- Cal: `cal.com/jay-hud`

## Recruiter channel summary (last 14d)
- `rec-talentpluto` (32 msgs, most active) — Karim Yahia is the live story
- `rec-contrario` (10 msgs) — Lee new ops contact; Contrario launched 2026-05-21
- `rec-lunapark` (9 msgs) — Rakhim Baimurzin (IMO bronze + Codeforces expert) + un-named infra IOI candidate
- `rec-codexo` (4 msgs) — Mo Ramezanali (ex-Salesforce $12M RL env lead, wants founding-team equity), Tanay Dixit (UIUC, 1200+ citations)
- `rec-paraform` (1 msg) — dormant; pinged 2026-05-21 to revive

## Specific events HUD shows up at (LinkedIn + Luma scrape)
- April 29: Daytona + FounderCoHo "AI Researchers Stanford" event — Jay panelist
- Active hackathon at `luma.com/hud-ai` (HUD Frontier / RSI RL Environments Hackathon) — hosts: Minh, Jiarui, Jay, Parth
- (M&E hire would own ongoing pipeline; right now ad-hoc)
