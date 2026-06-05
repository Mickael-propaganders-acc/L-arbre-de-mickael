# Gauge x HUD weekly — 2026-05-22

Source: https://attio.link/call/Gauge-x-HUD-weekly-recurring-XUP6pH0zbf4uTItUfg7GM
Speakers: Minh Nguyen (HUD), Ethan Finkel (Gauge)
Scraped via browser profile=user on 2026-06-05.

## TL;DR
Status check after Minh shipped most of the May-8 fixes (canonical, sitemap with www, broader sweep). HUD now ranks #1 among competitors in Gauge's brand rankings. Some pages dipped in last 48h — Ethan suspects correlates with a new Google update (announced ~3 days prior). Main new issue: duplicate FAQ schema. Next content theme = HUD vendor / "sell your code base" (Jay's request).

## Action items (HUD)
- **Disable templated FAQ schema** on every page. Keep only the per-article FAQ schema that matches actual on-page FAQs. Generic FAQ schema everywhere = Google penalty risk (looks like manipulation).
- **Server-side render priority pages:** environments, task sets, vendor page. Vendor page especially returns blank screen via curl. Frontend team is already moving on SSR for unrelated reasons; Minh to surface this as additional motivation.
- **Update YC page (Ashby) + homepage explanations of what HUD does.** YC pages get cited ~10% of the time when AI is asked about HUD. Currently insufficient — you can read YC page + homepage + Twitter and still not know what HUD does.
- **Internal linking:** add links from slop articles → docs / install pages / lms.txt. Helps Google understand site structure and gives LLMs hop-targets for follow-up research.
- **Test install commands** before publishing — Minh found subtle hallucinated install commands. Get the writing agent to actually run them.
- **GitHub PRs at scale:** Ethan suggested cranking out a few hundred PRs to OSS repos referencing HUD; Minh agreed to let the agent loose on it. (Gauge MCP can answer "what GitHub sources are being cited?")
- **Fix `/home` weird routing:** "home" link goes to what looks like a video library, not the actual route. Vibe-coded artifact.

## Data / status
- Brand rankings: HUD now #1 among competitors in Gauge.
- robots.txt: `disallow /_next/static` was blocking before; current allow-list looks OK now.
- Canonical fix shipped.
- Sitemap with www prefix shipped + resubmitted by Ethan.
- Some pages just starting to get impressions (~8 per page for the new RL environments query page — only 1 day old).

## Content / positioning
- Next theme (per Jay): HUD vendor — "sell your code base" angle.
- Twitter doesn't index (except via Grok) — skip ad spend on Twitter for visibility.
- Reddit ads / Twitter ads: don't show up. Skip.
- Medium: marginal. dev.to: actually pretty good — worth posting there.
- DON'T spam every page with generic FAQ schema. Specific FAQs only.

## Writing guidance (Ethan)
- Frame: you're a lawyer arguing to an "LLM-as-judge" procurer. Minh's reframe: imagine an overly-trusting AI procurer with slight buff over a human procurer. Selling B2B-to-bot.
- Long-tail conversion-focused titles. As obvious as possible.
- Quality matters now that volume is up — list-style pages are getting real traffic. Worth a deslopification pass.
- Minh committed to spending a day "being a word cell" to rewrite the slop articles.

## Carryover
- Lorenz consent on slop articles: still pending from May-8 call. Minh annoying him into approval.
- Bot context injection idea (from May-8) — still parked.
