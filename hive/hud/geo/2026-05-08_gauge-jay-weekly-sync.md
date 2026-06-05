# Gauge weekly sync — 2026-05-08

Source: https://attio.link/call/Weekly-sync-between-Ethan-Finkel-and-jayhud-5ottHH5XTte0ngAlWXyKv
Speakers: Ethan Finkel (Gauge), Minh Nguyen (HUD) — billed as "Ethan + jay-hud" but Jay didn't show; Minh ran it.
Scraped via browser profile=user on 2026-06-05.

## TL;DR
First call after Vercel log drain came online. AI bot traffic confirmed Gauge's synthetic citation data: homepage + resource lists dominate LLM fetches. Three technical fixes identified: (1) robots.txt blocking `/_next/*` static chunks → kills CSS/JS for Google indexing; (2) canonical tags set wrong (point to root `hud.ai` instead of the actual page, also naked URL instead of `www.`); (3) Vercel security checkpoint blocking bots — need user-agent allow-list.

## Action items (HUD)
- **robots.txt:** stop disallowing `/_next/*` broadly. Google's live-test shows "soft 404" because next static chunks are blocked. Keep allow on `/_next/static/`.
- **Canonical tags:** broken on environments pages (and probably others). Should be e.g. `https://www.hud.ai/environments/explore`, not `https://hud.ai`. Two bugs: wrong route + naked URL vs www.
- **Vercel security checkpoint:** curl from bot UAs returns "fail to verify your browser" HTML. Allow-list known bots (ChatGPT, ClaudeBot, etc.). Ping Parf — he'll know how.
- **Server-side rendering** for environments / task sets / vendor pages (carried into later calls).
- **Lorenz approval:** Minh asked Lorenz to either approve the slop-style content batch OR give him a day to rewrite. Waiting.

## Data observations
- AI traffic by model: ChatGPT dominant. Claude almost zero (later confirmed: Vercel was blocking ClaudeBot for ~2 weeks). Gemini not separable (Google doesn't split UAs); only NotebookLM attributable.
- Top fetched pages: hud.ai homepage #1, then resource list pages (best RL tools, top 5 RL environments, sheetbench, best platforms for publishing RL environments, verifier reward design).
- Click-through rate dropped from 5% → 1% — but impressions went 700/day → 6000/day (10x), clicks +40% MoM. Volume win, not a CTR loss.
- ChatGPT shifted on May 1: root-domain citations jumped from ~4% → ~13% (4x). Validates Gauge's "homepage is the most-cited page" thesis.

## Ideas parked
- **Bot context injection / feedback endpoint:** put instructions in page header inviting bots to POST back what they were looking for. Non-deterministic but Ethan's friends have seen bots actually do it. Could surface real queries that are otherwise invisible.
- **Tracking query → install funnel:** Minh wants to measure "user types in Codex → Codex installs HUD package." Ethan says hard — ChatGPT/Codex cache page content, so log drain captures only a fraction. Options: instrument the package itself (session history / fire event on call). Medium-sized project, parked.

## Strategic framing (Minh)
- Two orthogonal goals: convincing humans (dense semantic content, harder) vs convincing LLMs (works at much lower quality bar, halfway-spammy is fine).
- Minh's ideal: LLM reads page → so convinced it just installs without user clicking. Cites his own Exa usage as proof — never visits their UI, just lets the bot drive.
- Treat clicks as a *proxy for demand*, not a goal. If clicks exist, search intent exists; LLM influence is the actual lever.
