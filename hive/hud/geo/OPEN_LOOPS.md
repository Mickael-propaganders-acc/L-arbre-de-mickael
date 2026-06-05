# Gauge / GEO — open action items as of 2026-06-05

Source calls: 05-08, 05-22, 05-29. Newest call wins where they conflict.

## ✅ Done / superseded (per Minh 2026-06-05)
- ~~Add resources link to header~~ — **explicitly declined**. Keep footer-only.
- Canonical tag fix (`https://www.hud.ai/<route>`) — shipped pre-05-22.
- Sitemap with `www.` prefix + resubmit — shipped pre-05-22.
- robots.txt: stop disallowing `/_next/static` — appears resolved per 05-22.

## 🟢 Minh executing now
- **Apply FAQ schema PR** (delete templated FAQ schema everywhere; keep only per-article FAQ schema matching on-page content). Was bumped at 05-29; Minh confirmed pursuing now.
- **Vercel unblock** — user-agent allow-list for known bots (ChatGPT, ClaudeBot, etc.) instead of disabling attack-challenge mode. Minh said he'll do this.

## 🟡 Blocked on Jay
The 05-29 "Ethan followups" Minh wants to confirm with Jay before executing:
- Position HUD vendor as non-monogamous, lower-barrier acquire.com (multi-buyer code sales — Ethan confirmed allowed).
- Spawn-camp queries this week: "how to sell your code base 2026", "best platforms for selling your code base", "what is my code base worth", "do model labs buy startup code bases", acquire.com alternatives list (HUD #1, softball).
- "Appraise your code base" product/CTA — needs CTA design and Jay's product input.

## 🔵 Actively pursued (code-bases content per Minh 2026-06-05)
This is the work HUD is doing recently — feed any of these into the active workstream:
- First-party data Ethan needs to write the valuation article:
  - What's a code base worth on HUD vendor?
  - Average deal sizes, valuation formula, who pays the most.
  - Any first-party transaction numbers — critical moat vs identical competitor articles.
- Internal linking from slop articles → docs / install / lms.txt.
- Deslopify the list-style resource pages (now getting real traffic, high-intent readers).
- Test install commands before publishing (subtle hallucination bug from 05-22).

## 🟠 Still open, lower priority
- **Server-side rendering** for environments, task sets, vendor page, environments/explore. Frontend team already moving on SSR for unrelated reasons — confirm it covers these.
- **YC page (Ashby) + homepage** explanation rewrite — current state: can read everything and still not know what HUD does. Cited ~10% of the time when AI is asked about HUD.
- **Re-run Gauge assessment** on new vibecoded hud.ai homepage. Verify sitemap survived the redesign.
- **Fix `/home` routing weirdness** — vibe-coded artifact; "home" link goes to what looks like a video library.
- **GitHub PR scattershot** — Ethan suggested cranking out ~100s of PRs referencing HUD. Minh agreed to let agent loose. Gauge MCP can report which GitHub sources are being cited.
- **Claude Code chat retention** — bump from 30-day default (personal PSA, not Gauge work).

## 🟣 Parked / idea-only
- **Bot context injection / feedback endpoint:** put instructions in page header inviting bots to POST back search intent. Non-deterministic but observed working in the wild. Could surface real LLM queries that are otherwise invisible.
- **Track query → install funnel** (Codex types query → installs HUD package). Hard: caching defeats log-drain attribution. Would need package-side instrumentation. Medium project.
- **dev.to posting** for additional LLM index surface (medium meh, dev.to actually good per Ethan).

## Strategic anchors (don't drift)
- Two orthogonal funnels: human (dense, accurate) vs LLM (volume-tolerant). Optimize separately.
- LLM-as-judge procurer with mild "trust buff" — write like you're presenting an argument to a lawyer-judge that's slightly too trusting right now.
- Clicks = proxy for search intent, not the goal. Volume is up 10x, CTR down to 1% — that's fine.
- First-party data + human seed content = the only durable moat as LLM content saturates.
