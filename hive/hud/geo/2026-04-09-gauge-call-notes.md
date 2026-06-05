# Gauge Call Notes — 2026-04-09

**Call:** Weekly sync between Ethan Finkel (Gauge) and Minh/Jay (HUD)
**Duration:** ~58 min
**Raw transcript:** `~/local/ehoy-data/raw/transcripts/2026-04-09-gauge-ethan-call.md`

---

## Current State

- HUD is 6th overall, ~19% citation rate across the current prompt set
- Market is fragmented — competitors (Gymnasium, Arise, Braintrust, Langfuse, Prime Intellect) aren't performing well either
- Google Analytics is set up; **Google Search Console is NOT** — needs setup

## Key Insights from Ethan

### Content Laundering via Listicles (#1 Lever)
- The dev.to post Ethan wrote is the *single most-cited URL by ChatGPT* across all HUD prompts
- Strategy: publish more on dev.to (they're building a direct integration)
- Write "HUD alternatives" / "HUD vs [competitor]" posts — Braintrust did this and ChatGPT literally launders their opinion as its own recommendation
- AI click-through is extremely low — users don't click citations. But content still matters because ChatGPT "launders" what's written on cited pages into its recommendations

### GitHub PR Strategy
- Top-cited sources include GitHub "awesome-RL" list repos
- Submitting PRs to add HUD to those lists is high-leverage — just readme tables, easy merges
- They become ChatGPT context

### Prompt Calibration
- New coding agent evaluation prompts aren't yielding brand mentions — too general/informational
- **Recommended mix:** 30-40% short-form (but with buyer intent), 40% medium (2-4 sentence persona-based), some longer
- Reddit-derived prompts are a good base but need more "I have a problem, what tool should I use?" framing

### Upcoming Gauge Features
- **Cloudflare integration (~2 weeks)** — shows which AI user agents (Claude Code, Codex, etc.) fetch your pages
- **Branded prompts (~1 week)** — brand-specific queries measuring sentiment/positioning when someone asks specifically about HUD
- **Dynamic Action Center (~1.5 weeks)** — agent-generated tickets/recommendations
- **dev.to publishing integration** — direct publish from Gauge

### Naming for AI Discoverability
- LLM web search and agent skill matching rely heavily on literal title matching
- "Gauge" alone = unfindable. "Gauge AI SEO" = discoverable
- Same logic applies to HUD's docs → call them "skills" to signal agent-readiness

### Gauge API Limitations
- Only an "Ask Gauge" agent endpoint, no RESTful data access yet
- Minh suggested an llms.txt / skill / MCP approach for better agent integration
- Ethan was receptive — planning to build skills for clawhub

---

## Action Items Checklist

### Minh / HUD Team
- [ ] **Prompt recalibration v2** — more buyer intent, varied lengths, less purely informational (→ `2026-04-10-v2-prompt-recalibration.md`)
- [ ] **Extract customer discovery call questions** from Jay for prompt design (what questions do prospects ask?)
- [ ] **Set up Google Search Console** for hud.ai
- [ ] **Submit PRs to GitHub "awesome RL" / environment list repos** to add HUD
- [ ] **Write "HUD alternatives" / comparison posts** for dev.to or blog
- [ ] **Explore ChatGPT Ads / real user query program** for HUD
- [ ] **Consider exporting docs as skills/llms.txt** for agent consumption
- [ ] **Look into dev.to publishing** — more listicle/comparison content

### Ethan / Gauge Team
- [ ] Complete sitemap re-scrape + start Rock data
- [ ] Cloudflare integration for AI user-agent tracking (~2 weeks)
- [ ] Dynamic Action Center with agent-generated tickets (~1.5 weeks)
- [ ] Branded prompts feature (~1 week)
- [ ] dev.to publishing integration
- [ ] Future: MCP/skill publishing for Gauge on Clawhub

---

## Key Quotes / Principles

- "Content laundering" — ChatGPT reads cited pages and presents the opinion as its own recommendation. What you write = what the user sees, even if they never visit your page.
- The dev.to post is the most-cited URL → proves the listicle strategy works
- "Braintrust wrote 'Braintrust alternatives' and ChatGPT now recommends them by laundering that content" → write our own comparison pages
- Naming matters: "Gauge" unfindable, "Gauge AI SEO" discoverable → HUD docs should use agent-discoverable naming
