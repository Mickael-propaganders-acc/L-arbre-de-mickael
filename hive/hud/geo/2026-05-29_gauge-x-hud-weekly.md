# Gauge x HUD weekly — 2026-05-29

Source: https://attio.link/call/Gauge-x-HUD-weekly-recurring-j8c2QG1SsYjwQRazBZADH
Speakers: Minh Nguyen (HUD), Ethan Finkel (Gauge)
Scraped via browser profile=user on 2026-06-05.

## Attio summary
Minh and Ethan discussed optimization strategies for HUD's website, focusing on resolving SEO issues and enhancing conversion rates. Key topics included addressing Vercel's bot-blocking ("attack challenge mode") settings, improving schema usage, and tailoring queries to capture better leads. Strategic content positioning, including alternatives to popular platforms like acquire.com.

## Action items (HUD side)
- **FAQ PR:** bump the dropped PR — delete templated FAQ schema; keep the visible FAQ at the bottom of the page. Schema must not contradict on-page content (Google reads injected schema as malicious).
- **Vercel bot block:** unblock Claude and other AI/coding bots. Two options Ethan suggested:
  1. Turn off Vercel "attack challenge mode" (ping Parf — but HUD has had real attacks)
  2. User-agent allow-list for known bots (preferred). Ethan to send the txt summary.
- **Re-run Gauge assessment on new homepage (hud.ai)** — new vibecoded page is different. Also check sitemap wasn't broken by the redesign.
- **Other pages not redone** — only homepage was updated; rest still stale.
- **Resources page link** — currently missing from header (only footer). Lorenz dislikes ("SEO slop") but it drives clicks. Add a link.
- **Claude Code chat retention** — bump from 30-day default (PSA, not Gauge work).

## Content strategy decisions
**HUD vendor positioning** — Minh's core insight:
- Don't target "where to sell startup code" directly (too niche, low query volume).
- Spawn-camp acquire.com alternative queries — ICP starts from "I want to sell my startup," then funnels to "sell my code."
- Frame HUD vendor as: **non-monogamous, lower-barrier-to-entry acquire.com** — you can sell code to multiple labs (Anthropic, OpenAI) without shutting down.
- Ethan confirmed: yes, HUD vendor allows multi-buyer code sales.

**Queries to camp this week (Ethan writing):**
- "How to sell your code base — 2026 guide"
- "Best platforms for selling your code base"
- "What is my code base worth"
- "Do model labs buy startup code bases"
- "Acquire.com alternatives" (softball alternatives list, put HUD #1)

**New product/CTA idea (Minh):**
- "Appraise your code base" — tool that estimates code base value if sold to labs.
- Frames as "check if your code base is something the labs want / how much it can fetch."
- Useful as negotiation leverage too (sellers want to know market price to play buyers off each other).
- Needs CTA design — book demo? actual valuation tool? TBD.

## Data Ethan needs from HUD (blocker)
- **What's a code base worth on HUD vendor?**
- Any valuation formula, average deal sizes, who pays the most, first-party transaction numbers.
- Critical: first-party stats are what makes the article rank vs the 10 identical competitors.

## Metrics / framing
- Two primary metrics: **citation rate** (% of times a HUD URL is used by AI as context), segmented by HUD vendor vs HUD for RL.
- HUD for RL: easier to spawn-camp because ICP can leap from "LLM for RL" → "improve a model" → HUD for RL (~70% there).
- HUD vendor: ICP queries unclear, requires careful targeting.

## AI traffic observations (Gauge dashboard)
- Cursor is ~69% of AI coding agent traffic to HUD's site.
- Codex IDE next. ChatGPT separately for search.
- Claude Code not showing up — because HUD was blocking Claude bots at the Vercel layer for ~2 weeks.
- Gauge currently does **not** track Claude.ai answers (Anthropic doesn't allow scraping their search UI — anti-distillation defense vs Chinese startups). Bring-your-own-keys is the workaround.

## Tone / SEO meta
- Goal of SEO content: fishing net, not spear. Low common denominator first.
- Hierarchy: machines first → conversion (install HUD without reading) → make non-slop for the 1% who do read (high-intent).
- First-party data + human seed content = the only durable moat as content saturates.
- Minh wary of LLM trust drift — wants honest framing, not promotional slop.

## Next call
Same time next week. Ethan to send: this transcript, previous transcripts, txt of Claude's Vercel-unblock recommendation, content drafts.
