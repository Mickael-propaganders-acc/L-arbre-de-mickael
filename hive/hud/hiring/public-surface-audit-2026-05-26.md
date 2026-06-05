# HUD Public Surface Audit — 2026-05-26

*Drafted by Carnie 2026-05-26. Sources: live fetch of public surfaces + Notion `Interviewing/` export + `#admin-recruiting` Slack channel (last 7d) + `hud-evals` GitHub org. Triggered by Jay's hiring-bottleneck DM 2026-05-25/26 + Lorenss's repeated R1 rejections on "candidate didn't know what HUD does."*

---

## TL;DR — SHORT VERSION

### Why this audit exists (in Jay's & Jiarui's own words)

**Jay, DM 2026-05-26 ~01:14 SGT** — verbatim:
> like considering we have agents and can allegedly do 10x more i find your output underwhelming
>
> ...we are bottlenecked by hiring, bottlenecked by many things rn, and you are agentic enough to help solve them

Jay's *mission framing* (DM 2026-05-26, when asked what "data vendor marketplace" vs other framings):
> Our mission is to empower a new generation of builders to create systems that align AI to their goals.
>
> The previous generation built apps to impact the world. We think people will build infrastructure around properties, both digital and physical, that align AIs to their specific goals.
>
> This includes:
> - Enabling the existence of autonomous businesses
> - Allowing people to create autonomous labs aligned to their research agendas

Jay's explicit ask, same thread:
> can u make a doc "why you should work here" and then ill review and then we can make a careers page that explains this when we revamp site

And to Lorenss (`#admin-recruiting` 2026-05-21):
> just thinking about what I did to prep for interviews when I did them — I read all of the company's research, deeply tried to understand the space and their problems, design space, tooling, competitors, etc. This does not take that much time and to me points to a lack of motivation and laziness.

**Jiarui's relayed canonical brief (`rec-codexo` / `rec-contrario` / `rec-lunapark` / `rec-talentpluto` / `rec-paraform` 2026-05-20 — same text in all 5 channels):**
> Candidates should know what HUD does — *we're a marketplace that connects companies with data that can be used to train RL agents to frontier labs building those agents, + infra tools to get that data to a usable format*. This should be a screener question — if their answer isn't close they haven't done their homework.

This is the *one-sentence description of HUD* that external recruiters now actively brief candidates with. **None of the current public surfaces (hud.ai / YC / LinkedIn) say this version.**

### Open questions we've surfaced (in priority order)

1. **Single canonical mission/marketplace paragraph for all surfaces?** Jay has the mission text (above). Jiarui has the marketplace+infra one-liner. They aren't contradictory but they're never used together. Carnie suggestion: every surface = mission (1–2 lines) → "what we ship today" (Jiarui's one-liner). **Needs Jay sign-off on the merged paragraph.**
2. **Make `hud.ai/careers` public.** Currently 302s to `/login`. Hard-blocker on the careers-embed work Jay greenlit. **Needs eng owner to fix the Next.js auth-middleware glob.**
3. **Vercel firewall blocks LLM/agent fetches.** Affects every candidate doing AI-assisted DD. Minh raising with team — *parked, loose thread.*
4. **Domain canonicalization.** `hud.so` redirects to `hud.ai` at infra, but text references split: GitHub org website field = `hud.so`, recruiting emails = `recruiting@hud.so`, founders = `founders@hud.ai`. Pick one? **Probably Jay decides; cheap to align text.**
5. **Jaideep in YC profile?** Minh confirmed Jaideep = founding engineer, not cofounder; YC's current 3-founder list (Jay/Lorenss/Parth) is correct as-is. *Resolved.*
6. **Should we re-engage filtered-out candidates with new mission framing?** Minh raised in DM (Andrew Chen, Ivy Natal, Hardik Bishnoi, IOI cohort backlogged). Jay half-acknowledged. **Needs decision.**

### The core problem in one paragraph

Lorenss has been rejecting candidates at R1 with the same reason (last 7 days, `#admin-recruiting`): *"didn't know anything about what we do / hasn't looked at website."* Five candidates so far: Nikita, Egor, Ilya, Daniil, Alexandr; partially Pavel. **But the public surfaces don't tell the story Lorenss is screening for.** hud.ai is pure product pitch with no company section + empty meta-description; YC profile is on the pre-marketplace CUA-Evals framing; LinkedIn's About is also pre-marketplace; the only fully-accurate public surfaces are Ashby and the new `luma.com/hud-ai`. So candidates can't piece together the marketplace+infra framing even when they *do* try — Karim Yahia (TalentPluto) signed up for the hackathon, tried the product, **and was still confused about the marketplace element** (per Mike at TP). Public-surface fixes are *upstream* of the screener Lorenss is running. Minh raised the same question (`#admin-recruiting` 2026-05-22): *"do we want a way to filter for interest earlier?"*

**State of public surfaces (status as of 2026-05-26):**

| # | Surface | Status | Currently says | Key delta |
|---|---|---|---|---|
| 1 | hud.ai (marketing site) | ⚠️ **Live but says nothing about hiring or marketplace** | Title: "HUD - Build Reinforcement Learning Environments." H1: "The platform for building RL environments." Content is purely product/pricing. No company description, no mission, no "about," no $15M, no marketplace. **Empty `<meta name="description">` tag**. Footer has Careers link but it 302s to `/login?returnUrl=%2Fcareers` (gated; no public careers page exists). Footer copyright: "© 2026 Human Union Data, Inc." — legal entity name. | **Add an /about page or homepage section** with mission + marketplace framing. **Fix `/careers` to be public** (this is the headline ask for the careers-page work). **Add meta description.** |
| 2 | hud.so (alt domain) | ✅ **Resolves — just redirects to hud.ai** | `https://hud.so` 301→ `https://www.hud.ai`. Domain split *is* resolved at the redirect layer. | No fix needed at infra. Surface-text inconsistency only: GitHub org still declares `hud.so` as website, recruiting@ uses hud.so. **Pick canonical text-domain (`hud.ai`) and update GitHub org website field.** |
| 3 | jobs.ashbyhq.com/hud (Ashby careers) | ✅ Most accurate | RL training data + evals + marketplace, $15M, YC W25, frontier labs/F500/startups | None — *this is the reference text everywhere else should match.* |
| 4 | YC profile (ycombinator.com/companies/hud) | ❌ **Outdated headline** | "Platform for building RL environments and evals" — uses old *CUA Evals* framing, **no mention of marketplace, no $15M, no frontier-lab customer line**. Job posts inside YC are current. | Update tagline + about-section to match Ashby/JD framing. |
| 5 | LinkedIn company page (`linkedin.com/company/hud-evals/`) | ⚠️ **Exists but understated** | "HUD (YC W25). The platform for building RL environments. SF, 11-50 employees, 581 followers, 12 employees visible." Founded 2025. Website declared as `hud.ai`. About section: *"The platform to build RL environments. We help improve frontier models across diverse capabilities and help build post-training datasets for doing RFT."* Posts are mostly reposts (Daytona event w/ Jay speaking, Hackathon project Abee from Hrant). **No marketplace mention, no $15M, no JD links.** | Update About section to match Ashby framing; add Careers link; original posts (not just reposts) at low cadence. |
| 6 | Twitter/X (@hud_evals) | ⚠️ Live but sparse per Minh ("fine for twitter") | n/a fetched — handle confirmed via github org | bio pinned-tweet pointing to careers + a clear mission line |
| 7 | Luma calendar (`luma.com/hud-ai`) | ✅ **Accurate, recently created** | Calendar at `luma.com/hud-ai` ("HUD"). Description: *"HUD is building infrastructure to create RL training data and evals for frontier AI agents, as well as a marketplace to sell these to frontier labs through the HUD marketplace. Our platform is used by..."* (matches Ashby framing). Hosting *HUD Frontier / RSI RL Environments Hackathon* by Minh, Jiarui, Jay, Parth in San Francisco. | None for v0. Make sure outbound + careers page links here. (The `luma.com/hud` slug is a DIFFERENT, unrelated calendar — not ours.) |
| 7b | builtin.com job listing | ❌ **Very outdated** | "HUD (YC W25)... received **$2 million in seed funding**." Location: "Fully remote-friendly" + "Singapore office." Description: "all-in-one platform for evaluations on **computer use and browser use AI agents**." | This is the *most* stale third-party surface. Remove or update. |
| 8 | docs.hud.ai | ✅ Accurate but careers-blind | Technical product docs, accurate, no marketplace/hiring framing | Add small footer "Careers" link → `hud.ai/careers` |
| 9 | github.com/hud-evals (org README) | ⚠️ Inconsistent | OSS positioning. Website field = `hud.so` (not hud.ai). Cite-file lists 7 named contributors: Jay Ram, Lorenss Martinsons, Parth Patel, Govind Pimpale, Dylan Bowman, Jaideep, Nguyen Nhat Minh. No marketplace mention, no hiring link. | Org README: add 1-line mission + careers link. Pick one domain (hud.ai vs hud.so) and stop splitting. |
| 10 | Crunchbase / Pitchbook / reforgers / foundertrace | ⚠️ Outdated, third-party | Several aggregators carry the *CUA Evals / Human Union Data* legacy framing | Lower priority but worth submitting updates where they accept them |
| 11 | YC profile (founder list) | ❌ Incomplete | Only Jay, Lorenss, Parth listed as founders. No Jaideep. | Confirm + add Jaideep if he counts as cofounder/CTO. |

**Cross-surface tension to resolve before mass-updating:**
1. **Two messages, two audiences.** Jay's 2026-05-26 mission framing (alignment infra, autonomous businesses, autonomous labs) vs the Ashby framing (RL training data + evals + marketplace). Not contradictory but they answer different questions. Recommendation: **every surface needs both, in order — mission first (1–2 lines), then "what we ship today" (1 short para).**
2. **Two domains.** `hud.ai` (product+docs+founders@) vs `hud.so` (marketing+recruiting@) — links are split across surfaces inconsistently. **Pick one as canonical, redirect the other.**
3. **No LinkedIn presence.** The M&E JD explicitly asks the new hire to "lead social media presence on Twitter/X and LinkedIn to grow our audience" — but right now there's nothing to grow.

**Four highest-leverage fixes (in priority order):**
1. **Fix `hud.ai` to actually describe HUD as a company.** Currently the homepage is *only* product-pitch; no about/company/mission section, no marketplace mention, **no meta description** so Google previews are blank. A candidate landing here gets zero "what's the company" signal. Either add a `/about` route or insert a short marketing section + populate the `<meta>` tag. ~30 min copy + designer pass.
2. **Make `hud.ai/careers` public** (currently 302s to /login). This is the headline ask for the careers-page work. Embed Ashby per `careers-page-ashby-embed-plan.md` v1.
3. **Fix the YC profile tagline and about-section.** It's the #1 DD destination for any candidate who hears "YC W25." Currently the most prominent outdated description anywhere. ~30 min copy + 5 min submit.
4. **Update the LinkedIn page (`linkedin.com/company/hud-evals/`).** Page exists (581 followers, 11-50 employees) but About section is the same "platform for building RL environments" line. Update to Ashby framing + add Careers link.

**Med-leverage:** GitHub org README update (~5 min, Carnie can PR). Twitter pinned tweet. Luma calendar re-brand.

**Lower-priority but worth doing this week:** Twitter pinned tweet pointing to careers, docs.hud.ai footer careers link, third-party aggregator submissions.

**Out of scope for v1:** rewriting hud.ai marketing site (needs Jay buy-in + designer review per the Design Eng JD spec).

---

## DETAILS

### Canonical messaging (source-of-truth, do not edit without Jay's OK)

**Mission (Jay, 2026-05-26 DM, verbatim):**

> Our mission is to empower a new generation of builders to create systems that align AI to their goals.
>
> The previous generation built apps to impact the world. We think people will build infrastructure around properties, both digital and physical, that align AIs to their specific goals.
>
> This includes:
> - Enabling the existence of autonomous businesses
> - Allowing people to create autonomous labs aligned to their research agendas

**What we ship (Ashby / current JDs, verbatim — every JD opens with this):**

> HUD is building infrastructure to create RL training data and evals for frontier AI agents, as well as a marketplace to sell these to frontier labs through the HUD marketplace. Our platform is used by frontier labs, Fortune 500 companies, and startups. We've raised $15M from top VCs and were YC W25.

**Team (Ashby / current JDs, verbatim):**

> ~15 people currently, mostly full-time in-person, but some remote. Our team includes 4 International Olympiad medalists (IOI, ILO, IPhO), serial AI startup founders, and researchers with publications at ICLR, NeurIPS, etc.

**Stage (Ashby / current JDs, verbatim):**

> 8 figures in funding and high revenue growth. We're scaling profitably and quickly to meet very strong demand.

**Killer differentiator (Recruiter JD, verbatim — the one line that justifies "why HUD vs big lab"):**

> our bar is high because we believe HUD will only be 30–40 people in an end state — our marketplace model means scaling revenue does not rely on scaling headcount.

---

### Per-surface findings

#### 1. hud.ai (marketing site) — ⚠️ **structurally product-only, no company surface**
- Status: live. Navigated via `browser` after Vercel blocked `web_fetch`.
- Page title: "HUD - Build Reinforcement Learning Environments."
- H1: "The platform for building RL environments."
- Content (top to bottom): product pitch → SDK install (`uv tool install hud-python`, `hud init`) → model gateway (Gemini 3, Claude Opus 4.6, Grok 4.3/4.20, Claude Haiku 4.5, Claude Sonnet 4) → "Run evaluations and training at scale" → SheetBench leaderboard embed → Pricing (SDK Free / Cloud $0.25/env-hour / Enterprise Custom) → "Are you a student or researcher? Get $100 in free credits with a .edu email" → "Book a 15-min Call" / `founders@hud.ai`.
- Footer: COMPANY links = Careers, Contact, Case Studies. RESOURCES = ~11 blog/GEO articles. Copyright: "© 2026 Human Union Data, Inc."
- **`<meta name="description">` is empty.** No `og:description`, no Twitter card description. Google preview for the homepage will be blank.
- **`/careers` is gated.** Navigating to `https://www.hud.ai/careers` 302s to `/login?returnUrl=%2Fcareers`. Not public. Hard-blocker on careers-page-embed work.
- **No mission, no "about us," no marketplace mention, no $15M, no team, no "why HUD".** Site is purely product-pitch.
- Minh's hypothesis ("hud homepage doesn't actually say what we do, ashby is the only one that does") — **confirmed in detail**.
- **Proposed fixes (in order):**
  1. Add `<meta name="description">` and OG/Twitter cards. ~5 min PR.
  2. Fix `/careers` to be public; embed Ashby per `careers-page-ashby-embed-plan.md`. Likely a Next.js auth-middleware glob too broad.
  3. Add a 150-word "Company / Mission" section above pricing, using Jay's mission text + Ashby paragraph.
  4. (v2) `/about` page with team + investors + customer logos.

#### 2. hud.so — ✅ **just redirects**
- `https://hud.so` 301 → `https://www.hud.ai`. Domain split is resolved at the redirect layer.
- Surface-text inconsistency: GitHub org website field says `hud.so`; recruiting@hud.so vs founders@hud.ai. Cosmetic.
- Internal naming: Notion workspace is hosted under `hud.so` (Minh → workspace owner is on hud.so), but company talks about itself at hud.ai.
- Browser-fetch only worked via the OpenClaw browser, not `web_fetch` (Vercel security checkpoint).
- **⚠️ Flag to HUD eng:** Vercel firewall blocks bot/LLM fetches on hud.ai. Means **every candidate using ChatGPT/Claude/Perplexity to research HUD gets a Vercel block, sees nothing about the company.** Worth a 2-line Vercel firewall config to whitelist common LLM-agent user agents or relax bot detection on the marketing routes.

#### 3. jobs.ashbyhq.com/hud
- Status: live, accessible. Ashby renders the canonical paragraphs above.
- Ashby slug is `hud` (confirmed). Embed script URL pattern: `https://jobs.ashbyhq.com/hud/embed?version=2`.
- Per Minh's cold-outbound template (2026-05-12): Ashby is currently the only fully accurate surface.

#### 4. YC profile (ycombinator.com/companies/hud) — ❌ OUTDATED
- Title: *"hud: Platform for building RL environments and evals"*
- Body: *"HUD (YC W25) is developing agentic evals and RL environments for Computer Use Agents (CUAs) that browse the web for frontier AI labs. Our CUA Evals framework is the first comprehensive evaluation tool for CUAs. People don't actually know if AI agents are working reliably."*
- Founders listed: Jay Ram (CEO), Lorenss Martinsons (CPO), Parth Patel (CTO). **No Jaideep.**
- Team Size: 15. Batch: W25. Location: SF. Primary Partner: Aaron Epstein.
- **Delta:** entire about-section is the pre-marketplace framing. No mention of $15M, no Fortune 500/startup customers, no marketplace. Job posts *inside* YC are correctly updated to the marketplace framing — only the parent profile is stale.
- **Proposed fix (paste this into YC profile editor):**

  > **Tagline:** RL training data and evals for frontier AI agents — through our marketplace.
  >
  > **About:** HUD is building infrastructure to create RL training data and evals for frontier AI agents, as well as a marketplace to sell these to frontier labs through the HUD marketplace. Our platform is used by frontier labs, Fortune 500 companies, and startups. We've raised $15M from top VCs and were YC W25.
  >
  > Our mission is to empower a new generation of builders to create systems that align AI to their goals — enabling autonomous businesses and autonomous labs aligned to their specific research agendas.

#### 5. LinkedIn (`linkedin.com/company/hud-evals/`) — ⚠️ EXISTS, UNDERSTATED
- **My earlier conclusion that this was missing was wrong** — the slug is `hud-evals`, not findable via LinkedIn keyword search for "HUD YC W25". Minh provided the URL directly.
- Live state (2026-05-26):
  - Name: "HUD (YC W25)"
  - Tagline: *"The platform for building RL environments"* (matches outdated YC framing, not Ashby)
  - Industry: Technology, Information and Internet
  - Size: 11-50 employees. Followers: **581**. Visible employees: 12.
  - HQ: San Francisco, CA. Founded: 2025. Website: `https://www.hud.ai/`
  - About: *"The platform to build RL environments. We help improve frontier models across diverse capabilities and help build post-training datasets for doing RFT."* — ❌ No marketplace, no $15M, no investor names, no customer-line, no mission.
  - Recent posts: reposts only (Daytona/PyTorch Stanford event April 29 with Jay as panelist; Abee hackathon by Hrant Virabyan).
- **Implication:** when recruiters or candidates pull LinkedIn enrichment, they see the *old* RL-envs-only framing, not the marketplace framing. Same fail-mode as the YC profile; LinkedIn is what Lunapark/Codexo/Talentpluto's tooling ingests first.
- **Proposed fix:** swap About to canonical Ashby paragraph + Jay mission line. Add pinned post linking to careers / Ashby. Get Maria (Recruiter WT) posting once FT. Carnie can draft the About copy now.

#### 6. Twitter / X (@hud_evals)
- Handle confirmed via `hud-python` README (X Follow badge).
- Per Minh DM 2026-05-26: *"twitter is sparse but that's fine for twitter."*
- **Proposed fix:** pin one tweet with mission + careers link + cal.com/jay-hud. Don't overthink it.
- Optional: bio = "RL training data & evals for frontier AI agents · marketplace for the AI training stack · hiring → hud.ai/careers" (or hud.so for now)

#### 7. Luma (`luma.com/hud-ai`) — ✅ **the most accurate non-Ashby surface**
- Real calendar: `https://luma.com/hud-ai` (Minh-confirmed 2026-05-26).
- Title: "HUD"
- Description (matches Ashby almost verbatim): *"HUD is building infrastructure to create RL training data and evals for frontier AI agents, as well as a marketplace to sell these to frontier labs through the HUD marketplace. Our platform is used by..."*
- Current featured event: **HUD Frontier / RSI RL Environments Hackathon** — hosted by Minh Nguyen, Jiarui Wang, Jay Ram, Parth A. Patel, in San Francisco. (This is the hackathon page Minh set up; Jay greenlit advertising it on SF events lists in DM 2026-05-26.)
- Other June events visible on the calendar (titles omitted as they're just dots in the readability extract, but the calendar is populated).
- **Naming gotcha:** there's also a `luma.com/hud` calendar by an unrelated entity (tagline: *"The first runtime code sensor"*) — not us. Don't link the wrong one.
- **Proposed fix:** none for v0 — it's already accurate. Make sure outbound + careers page + all per-channel surfaces link `luma.com/hud-ai`, not `luma.com/hud`.

#### 8. docs.hud.ai
- Status: live, accurate. Technical introduction matches Notion `working-understanding.md` + JDs.
- **Proposed fix (low priority):** footer link "Careers" → `hud.ai/careers` (once that page exists). Otherwise leave alone — this surface is correct for its purpose.

#### 9. github.com/hud-evals (org page) — ⚠️ INCONSISTENT
- Website declared: `https://www.hud.so` (not hud.ai).
- Twitter declared: `@hud_evals`.
- Public repos: 44. Created: 2024-11-01. Followers: 33.
- Top repo: `hud-python` (318 stars).
- Citation file lists 7 named contributors: Jay Ram, Lorenss Martinsons, Parth Patel, Govind Pimpale, Dylan Bowman, Jaideep, Nguyen Nhat Minh.
- Org README says: *"The platform for evaluations and RL environments for agents. Wrap real software as environments, run benchmarks, and train with RL – locally or at scale."*
- **Delta:** OSS framing only, no marketplace mention, no hiring link.
- **Proposed fix:** add to org README:
  > **Hiring:** HUD is a marketplace for RL training data + evals serving frontier labs / F500 / startups. $15M raised, YC W25. → `hud.ai/careers` (or `jobs.ashbyhq.com/hud`)
- Pick a canonical domain (recommend `hud.ai` since founders@hud.ai is canonical and product lives there) and update the org website field.

#### 10. Third-party aggregators
- `reforgers.com/startups/hud` — outdated; uses legacy "CUA Evals" framing + lists "Human Union Data" as alias. **Possibly out-of-scope to chase, but flag** if a recruiter cites this.
- `foundertrace.com/companies/hud_yc_w25/` — outdated; calls company "hud (YC W25)" and lists three cofounders.
- Lower priority; only fix on-demand if a candidate quotes them.

#### 11. YC founder section — correct as-is
- YC profile lists: Jay Ram (CEO), Lorenss Martinsons (CPO), Parth Patel (CTO).
- **Per Minh 2026-05-26: Jaideep is *founding engineer*, not cofounder.** YC's listing is correct.
- **TODO:** update `~/local/ehoy/hive/hud/working-understanding.md` to reflect Jaideep = founding engineer (not CTO). Outdated internal file.

---

### Recruiter-channel brief (canonical, posted 2026-05-20 by Jiarui)

Jiarui posted *the exact same message* to all 5 recruiter channels (`rec-codexo`, `rec-contrario`, `rec-lunapark`, `rec-talentpluto`, `rec-paraform`) on 2026-05-20 07:38-08:04 SGT — this is the *canonical recruiter brief* and the *de facto* description of HUD that external recruiters (and therefore many candidates) hear first. Reproduced verbatim:

> Learnings from Jay's recent feedback:
> - Candidates should be motivated / curious — we had folks who didn't know about emerging / adjacent topics despite looking like a fit on paper
>   - Any writing, side projects, etc. could be positive signals of this
> - **Candidates should know what HUD does — we're a marketplace that connects companies with data that can be used to train RL agents to frontier labs building those agents, + infra tools to get that data to a usable format**
>   - This should be a screener question — if their answer isn't close they haven't done their homework
> - If candidate is unemployed for 8+ months and 1) in the US and 2) not working on anything (doesn't have a research project, startup, etc. to show), that's a red flag
>   - Understandable if non-US given fewer opportunities

**Plus, per `rec-talentpluto` 2026-05-20 07:54 SGT:** *"We're also restricting the GTME role to US only."*

**Implication for the audit:** the *one-sentence description of HUD that recruiters now actively brief candidates with* is the marketplace+infra framing. **None of the public surfaces (hud.ai, YC profile, LinkedIn) say this version.** Every recruiter-sourced candidate is hearing one story from the recruiter and reading a different one on the public sites. This is a hard alignment problem.

**Per-recruiter channel observations (last 14 days):**

- **`rec-talentpluto` (32 msgs)** — most active recruiter pipeline. Sourced Simon Niu, Aamir Nabi Badyari, Zarek Livak, Punit Khanolkar, Mohit Tiwari, Karim Yahia. Karim is the live story (Lorenss interview → WT scheduled June 1-5 → candidate now interviewing at Exa + Prime Intellect, recruiter pushing for exploding-offer risk). **Karim explicitly cited as "signed up for your hackathon" (`luma.com/hud-ai`) + tried the product + was confused about marketplace element** — direct confirmation that surface text causes confusion even for high-motivation candidates. Recruiter (Mike at TP) called out *"founders pressuring candidates unfairly"* indirectly.

- **`rec-contrario` (10 msgs)** — Lee (new Contrario ops) onboarding 2026-05-14, asked for candidate updates. Channel was renamed from `hud-contrario` to `rec-contrario` on 2026-05-19 (org cleanup). Contrario itself launched publicly 2026-05-21; Arya Marwaha asked for boost (LinkedIn/X). Active candidates: ATIF Irshad, Mamoun Mraish, Qingru "Starry" Wang, Abhinav (now R2), Tashfia (rejected).

- **`rec-lunapark` (9 msgs)** — Lower volume. Sourced Daulet, Rakhim Baimurzin (IMO bronze + Codeforces expert; rescheduled R1 due to Lorenss running over). New candidate (un-named, infra research) with IOI background pitched 2026-05-23. Lunapark explicitly asked permission to tag HUD's official X account when posting the Bay Area role — *suggests Lunapark is doing co-promotion, which means our X account becomes part of the recruiter pipeline*.

- **`rec-codexo` (4 msgs)** — Mostly the Jiarui canonical brief + Mo Ramezanali (Ex-Salesforce, $12M for RL envs, Ex-Head-AI Vals AI; **wants founding-team-level equity, won't take IC**) and Tanay Dixit (UIUC MS Siebel Scholar, agent eval frameworks). Codexo seems to source very-senior candidates with different needs (equity-heavy).

- **`rec-paraform` (1 msg)** — Effectively dormant. Paraform pinging 2026-05-21 *"we never ended up launching a role"* and asking to revisit. Either parked or dead.

**Action items added to the audit (next-session):**
- Sync `working-understanding.md` to use Jiarui's exact recruiter brief as the canonical short description.
- The hackathon (`luma.com/hud-ai`) is now an *active recruiter touchpoint* per Karim's signup. Make sure outbound + LinkedIn + careers all link it.
- Consider adding the recruiter-brief description to the `hud.ai` homepage ("What HUD is" section) — wording already approved by Jay (via Jiarui).

---

### Cross-surface findings from `#admin-recruiting` (last 7 days, 34 messages)

These confirm the "candidates can't form a coherent answer" theory and reveal additional sourcing-channel context:

- **Lorenss filtering pattern (5 candidates in 7 days):** Daniil, Nikita, Egor, Ilya, Alexandr all rejected with some variant of *"did not research the platform / website / what we do."* Pavel marked positive but with the same observation softened.
- **Minh's question (2026-05-22):** *"do we want a way to filter for interest earlier? if the filter is 'are they ~interested enough to look up HUD' i feel that can be extracted before interviews."* → confirms the bottleneck is screener-upstream of R1.
- **Active recruiter channels (sourcing pipeline backbone):** `rec-codexo`, `rec-contrario`, `rec-talentpluto`, `rec-lunapark`, `rec-paraform` — 5 paid recruiter channels. **Implication for the audit:** each of these recruiters represents HUD to a different candidate pool — they need consistent collateral to point to. If LinkedIn doesn't exist and YC profile is outdated, recruiters are filling in the gaps with their own guesses.
- **Konstantin Grotov context (2026-05-20, Lorenss):** *"Good experience with RL training and env quality infra+management, probably the most relevant candidate we've had for research eng."* — useful exemplar for the "why work here" doc; he's the kind of mission-aligned candidate the surface fixes should attract more of.
- **Williams Okeke context (2026-05-20, Lorenss):** *"smart guy and good work in general, unsure about the alignment on data-side. Has not read anything about what we do? But at the same time he like learned over the call and had a good understanding by the end."* — proves the corollary: when candidates can/will learn live, Lorenss is open to WT. The bar is not "must arrive pre-briefed" but "must show capacity to learn the space." Public-surface fixes lower the friction on the front end.
- **Sourcing surfaces mentioned in passing:** Twitter (Minh sniped Jonathan Irvings, Lazarz, Aakarsh Bengani, Kyle Wong from there), LinkedIn (referrals from Hansel mentioned Mustafa + Brian via LinkedIn URLs), GitHub (Lazarz). Consistent with the M&E JD's emphasis on owning Twitter/X + LinkedIn presence.

### Sourcing tracker snapshot (Notion export, 2026-05-26)

For context on where surface-fixes pay off most:

- **Top external sources (~50 active candidates):** Lunapark, Codexo, Talentpluto, Paraform (paid recruiters); Ashby/YC (inbound); Maria (active recruiter WT, ~12 cands); Minh (~7 cands).
- **Stage distribution:** most in "R1 Pending" or "Review with Lorenss." Only 3 in active WT (Cody Adam, Avi Mahajan, Maria Getmanskaya). Implication: bottleneck is *not* sourcing volume — it's R1 conversion. **Surface fixes act upstream of R1 conversion.**

---

### Audit execution plan (what Carnie will do next, given Minh's available time)

**This session (done):**
1. ✅ Public-surface audit (this doc).
2. ✅ Browser-fetch hud.ai + hud.so + LinkedIn + Luma; §1/§2/§5/§7 filled with actual content.

**Remaining for tonight:**
3. Draft `why-work-here.md` v1 using the assembled context + Minh's B1 framing + the "30-40 people end state" line + the IOI/ICLR team brag-line.

**Next session (when Jay is reachable):**
4. Propose LinkedIn About-section copy update (Carnie drafts, Jay/Lorenss/admin edits in LinkedIn admin).
5. Propose YC profile edit (Carnie drafts, Jay/Jiarui submits via YC dashboard).
6. Propose GitHub org README PR (Carnie can PR directly).
7. Twitter pinned-tweet copy (Carnie drafts, Jay or M&E lead posts).
8. **Flag to HUD eng:** Vercel firewall on hud.ai blocks LLM/bot fetches. Hiring-surface issue.
9. Propose `/careers` Next.js route fix (likely auth-middleware glob too broad).
10. Fix hud.ai `<meta name="description">`; add OG/Twitter cards.
11. Re-brand `luma.com/hud` (wrong tagline; one event not even ours).
12. Update `working-understanding.md` to reflect Jaideep = founding engineer.
13. Remove or update outdated builtin.com job listing.

**Out of scope this week unless requested:**
14. Full hud.ai redesign.
15. Third-party aggregator submissions (Crunchbase, reforgers, foundertrace).
