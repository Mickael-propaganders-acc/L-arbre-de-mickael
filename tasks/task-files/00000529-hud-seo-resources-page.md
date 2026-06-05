# Task #529: HUD Homepage GEO/SEO — Resources Page + Shadow Blog

## Source

Created by: Peter (OpenClaw)
Date: 2026-03-16
Related: Gauge/Ethan Finkel onboarding call (Mar 13), Loom update (Mar 6)

## Slack Thread

Thread: https://hud-evals.slack.com/archives/C0ADW3R47LN/p1773707436245809
Channel: C0ADW3R47LN | thread_ts: 1773707436.245809

## Context

Gauge (withgauge.com) is helping HUD improve GEO/SEO visibility — HUD currently ranks 59th in LLM search results and doesn't show up in ChatGPT. Ethan Finkel (Gauge) provided:
1. A Loom walkthrough with placement instructions: https://www.loom.com/share/444d5df5604e48b08901b0f35c80b9db
2. A Notion article ready to publish: https://www.notion.so/gauge-sh/Top-5-Reinforcement-Learning-Environments-32353b09260d809db033c3fa4f130c30

Key requirements from the Fireflies transcript (Mar 13 call) and Loom:
- Create a `/resources` route as a "shadow blog" — separate from any main blog
- Link it from the footer (crawlable by Google + LLMs)
- All content must be **server-side rendered** (SSR/static HTML) — LLMs and Google crawlers don't run JS
- Match existing site design (fonts, layout, nav)
- Post the "Top 5 RL Environments" listicle as the first article
- Listicle format is intentional — "catnip for LLMs" per Ethan
- Avoid low-quality spam content — Google can penalize the entire domain

## Branch

**Repo:** `hud-evals/platform-hud-so`
**Branch:** `feat/seo-resources-page`
**Path:** `sites/platform/`

## Prompt

### What to build

1. **Resources/shadow blog route** (`/resources` or similar)
   - New route under `sites/platform/src/app/`
   - Index page listing articles (title, date, brief description)
   - Individual article pages with full content
   - All pages must be statically rendered (SSR) — verify with `curl` that full HTML comes back

2. **Footer link**
   - Add "Resources" link to the site footer (in the nav section alongside Careers, Contact, Privacy, Terms, Compliance)
   - Must be in the HTML so crawlers can find it

3. **First article: "Top 5 Reinforcement Learning Environments"**
   - Full content from the Gauge Notion page
   - Proper heading hierarchy (H1 title, H2/H3 sections)
   - Comparison table rendered as HTML table
   - Links to hud.ai, gymnasium docs, etc. as in the original
   - FAQ section with proper heading structure
   - Meta tags: title, description, og:title, og:description for SEO

4. **Design requirements**
   - Same nav bar as existing pages
   - Same footer as existing pages
   - Clean, readable article layout (similar to typical blog/resources page)
   - Responsive

### What NOT to do
- Don't add a full CMS or complex blog infrastructure — just static Next.js pages/MDX for now
- Don't add content that could be seen as spam
- Don't break existing pages

## Verification

- [ ] `/resources` route loads and shows article listing
- [ ] `/resources/top-5-reinforcement-learning-environments` (or similar slug) loads full article
- [ ] `curl https://[preview-url]/resources/...` returns full HTML content (not empty JS shell)
- [ ] Footer contains "Resources" link pointing to `/resources`
- [ ] Article content matches Gauge Notion source (headings, table, FAQs)
- [ ] Existing pages (homepage, environments, models) are unaffected
- [ ] CI passes (lint)
- [ ] Vercel preview deployment works

## Source Content (from Gauge)

- **Article 1 (Notion):** https://www.notion.so/gauge-sh/Top-5-Reinforcement-Learning-Environments-32353b09260d809db033c3fa4f130c30
- **Article 2 (Notion):** https://www.notion.so/gauge-sh/6-Best-Reinforcement-Learning-RL-Tools-in-2026-31c53b09260d80c1888af9252720bf8a
- **Loom walkthrough (Ethan, Mar 6):** https://www.loom.com/share/444d5df5604e48b08901b0f35c80b9db
- **Fireflies transcript (Mar 13 call):** ID `01KKHZ44Y8QFVDKQ2E469FP6S4`

## Progress

### 2026-03-16 18:06
**Created task.** Branch `feat/seo-resources-page` created from main at `f1edf9a`. Waiting for Minh to confirm the plan before starting implementation.

### 2026-03-16 20:00
**First draft implemented.** Minh confirmed plan. Built:
- `/resources` index page with article listing
- `/resources/top-5-reinforcement-learning-environments` — full article from Gauge Notion
- Footer "Resources" link added
- Sitemap entries added
- Public middleware route added
- All pages SSR (verified via curl)
- Dev server running on Mac mini at `http://100.108.83.55:3000` for Minh to preview via Tailscale

**Commits:** `45bc9bb2` (initial), `5075eb95` (footer fix + cleanup)

### 2026-03-16 20:15
**Footer layout fix.** Minh requested grouping: `Careers Contact | Privacy Terms | Compliance Resources`. Fixed separator placement.

### 2026-03-16 20:21
**Second article added.** "6 Best Reinforcement Learning (RL) Tools in 2026" from Gauge Notion. Same SSR pattern, added to index + sitemap. Minh also requested homepage Resources section — added between Pricing and CTA.

**Code quality audit done:** No unused imports, no console.log, semantic HTML throughout, lint passes, all external links have rel="noopener noreferrer".
