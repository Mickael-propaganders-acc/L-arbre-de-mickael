# GEO / AI SEO — Gauge Partnership

HUD's AI visibility optimization via Gauge (withgauge.com).

## Key Files

| File | What |
|------|------|
| `2026-04-10-ai-search-reverse-engineering.md` | How every major AI search agent works under the hood |
| `2026-04-09-gauge-call-notes.md` | Ethan call notes + action items checklist |
| `2026-04-10-v2-prompt-recalibration.md` | Instructions for v2 prompt changes |
| `2026-04-10-gauge-v2-prompts.csv` | v2 prompt set with tracked changes |
| `gauge-default-prompt.md` | The default category prompt submitted to Gauge |
| `2026-04-08-gauge-final-prompts.csv` | v1 final prompt set (uploaded to Gauge) |
| `2026-04-08-gauge-final-prompts.md` | v1 prompts in readable markdown |
| `2026-04-08-gauge-prompt-suggestions.md` | Gap analysis that produced v1 |
| `2026-04-08-gauge-reddit-title-analysis.md` | 329 relevant Reddit threads scored |
| `2026-04-08-gauge-reddit-post-extracts.md` | 47 scraped Reddit posts (body text) |
| `2026-04-08-reddit-clawhub-skills-list` | Reddit/Clawhub skills data |

## External Data

- **Raw transcript:** `~/local/ehoy-data/raw/transcripts/2026-04-09-gauge-ethan-call.md`
- **Gauge API:** MCP at `https://app.withgauge.com/mcp` (Bearer auth, key in 1Password `Work - Safe/Gauge API Key`)
- **Fireflies API:** GraphQL at `api.fireflies.ai/graphql` (key in 1Password `Work - Safe/Fireflies API Key`)

## Current Metrics (early Apr 2026)

- HUD visibility: ~15%, citation rate: ~26%
- 214 active prompts across 10 topics (v2, from 163 in v1)
- 6 AI models monitored, 11 competitors tracked

## Action Items — Week of Apr 9-16

### Infrastructure (do first)
- [ ] **Set up Google Search Console** for hud.ai — critical for Gemini visibility (2B+ users via AI Overviews)
- [ ] **Verify Bing indexing** via Bing Webmaster Tools — gates ChatGPT (60.2%) + Copilot (12.8%)
- [ ] **Check robots.txt** — ensure all AI crawlers allowed (OAI-SearchBot, Claude-SearchBot, Bingbot, PerplexityBot)
- [ ] **Verify Brave indexing** — HUD needs to be in Brave's index for Claude visibility (4.9%, fastest growing)

### Content (Gauge call recommendations)
- [ ] **Apply v2 prompts in Gauge** — use `2026-04-10-v2-prompt-recalibration.md` as guide, add 53 new prompts, remove 2
- [ ] **Add keywords for new categories** — cat 3 (Eval-to-Train Pipeline) and cat 9 (Comparison/Differentiation) need keyword sets. Source TBD (Google Keyword Planner, Ahrefs, Gauge suggestions)
- [ ] **Publish comparison articles** on dev.to — "HUD alternatives", "HUD vs Braintrust", etc. (content laundering strategy)
- [ ] **Submit PRs to GitHub "awesome RL" / environment list repos** to add HUD
- [ ] **Write "HUD alternatives" / comparison posts** for blog/dev.to

### Prompt & Positioning
- [ ] **Extract customer discovery call questions** from Jay — what questions do prospects actually ask? → new prompts
- [ ] **Optimize page titles on docs.hud.ai** — title is the one field that survives every AI search pipeline
- [ ] **Optimize opening paragraphs** — Brave snippet (150-300 chars) is the pitch for OpenClaw/coding agents

### Research & Future
- [ ] **Explore ChatGPT Ads / real user query program** for HUD
- [ ] **Explore getting docs.hud.ai on Claude's preapproved domain list** — removes 125-char quote limit
- [ ] **Consider Brave LLM Context API** — returns pre-extracted text chunks, may improve Claude/OpenClaw results
- [ ] **Set up Cloudflare integration** when Gauge ships it (~2 weeks) — see which AI user agents fetch HUD pages

### Key Insight from AI Search Analysis
All major AI search pipelines strip structured data (JSON-LD, Open Graph, microdata). The LLM only sees **visible prose + page title + URL**. Write for the LLM reader, not the schema parser. See `2026-04-10-ai-search-reverse-engineering.md` for full analysis.
