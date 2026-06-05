# HUD Careers Page — Ashby Embed Plan (v1)

*Drafted by Carnie 2026-05-26. Source: Ashby Knowledge Base — "Embedding Ashby Job Boards in an external Careers Page" (https://docs.ashbyhq.com/embedding-ashby-job-boards-in-an-external-careers-page). v1 scope per Jay 2026-05-26: embed-only, copy comes in v2.*

## Decision (v1)

Ship a minimal `hud.ai/careers` page that is just the Ashby job board embedded into the existing site. **No bespoke copy in v1.** Jay's framing for "why work here" → v2 once the doc is reviewed.

Rationale: Jay greenlit this in DM 2026-05-26 ("when we revamp site"). Embedded board = single source of truth (Ashby), no manual sync, no stale roles. Branded URL (`hud.ai/careers`) ≫ `jobs.ashbyhq.com/hud` for outbound cold-email confidence.

## Three Ashby integration routes (Ashby docs)

| Route | What it is | When to use | v1 pick |
|---|---|---|---|
| **Embed via script tag** | Drop a `<div>` + script; Ashby renders the board inside your page DOM. Single-page apps supported. | Most flexible, brand-consistent, supports custom CSS. **Default.** | ✅ |
| Lightweight JSON API + link-out | Fetch `jobPostings` JSON, render your own list, link to `jobs.ashbyhq.com/hud/<jid>` for actual application. | Want a fully custom listings UI but use Ashby for application form. | ❌ (overkill for v1) |
| Full API custom careers page | Build your own UI + application form via `jobPosting.list` + `applicationForm.submit`. | Total UX control, willing to maintain. | ❌ (overkill) |

## Setup steps (one-time, in Ashby admin)

1. **Ashby admin → Job Boards → Theme (Job Board)** → check **Allow Job Board Embedding**.
2. Set **Custom Jobs Page URL** = `https://hud.ai/careers` (so the back-button on each job post returns to our careers page, not the Ashby-hosted board).
3. (optional v1) Set **Override Job Postings' Back URL** to the same value.
4. (defer to v2) Allowed Custom CSS URLs — only needed when we want HUD-branded styling on the embedded board.

## Site code snippet (v1 — vanilla)

Place where the job board should render:
```html
<div class="ashby-job-board-embed" id="ashby_embed"></div>
```

At the bottom of the page `<body>`:
```html
<script src="https://jobs.ashbyhq.com/hud/embed?version=2"></script>
```

(Reference: Ashby's example script URL pattern `https://jobs.ashbyhq.com/<org-slug>/embed?version=2`. Org slug = `hud` based on the existing `jobs.ashbyhq.com/hud` board.)

### Optional v1 attributes
- `data-noChrome="true"` on the `<div>` → hides Ashby's own navigation, title and sidebar chrome. Use this so the embed visually integrates with hud.ai's existing layout.
- Skip `data-jid` / `data-tab` in v1 — those are for single-application embeds, not the full board.

## Routing / UTM gotchas (Ashby docs)

- If we use **Custom Tracking Links**, we must propagate the `utm_source` from the board URL onto deep-links into specific job postings.
- Deep links from external sources hit `hud.ai/careers?ashby_jid=<JID>`. **Our careers page must read `ashby_jid` and route to / scroll to the matching posting** or visitors bounce on the generic page. v1 acceptable workaround: rely on Ashby's own deep-link handling inside the embed (the script handles `ashby_jid` natively on the same page).

## v2 additions (after "why work here" doc is approved)

- Hero / mission section above the embed.
- "Why HUD" bullets — pulled from the approved doc.
- Custom CSS to match hud.ai brand (Ashby supports via `customCssUrl`).
- Team photos / culture section if Jay wants.
- Replace Ashby's default empty-state with HUD-branded "no roles currently open, but we keep an open application — drop us a note."

## Open questions for Jay / Minh

1. **Who owns the hud.ai site repo?** Carnie can draft the PR but needs the repo / access. Likely Jay or whoever built the current marketing site.
2. **Slug confirmation:** Ashby org slug is `hud`? (assumed from `jobs.ashbyhq.com/hud`).
3. **CSS in v1 or wait for v2?** Default: wait, ship native-Ashby-styled embed first, restyle after copy lands.

## Ship checklist (v1)

- [ ] Confirm Ashby admin → enable embedding + custom URL (Minh / Jay can do this in <5 min).
- [ ] Locate hud.ai site repo + branch / deploy story.
- [ ] PR: add `/careers` route with the snippet above + `data-noChrome` for clean integration.
- [ ] Smoke-test: open `/careers`, confirm board renders, click into a posting, confirm back button returns to `/careers` not `jobs.ashbyhq.com`.
- [ ] Update all outbound templates (`hive/hud/hiring/cold-outbound-template-2026-05.md`) to use `hud.ai/careers` instead of `jobs.ashbyhq.com/hud`. Keep Ashby URL as fallback for now.
- [ ] Update YC / LinkedIn / Twitter bio links to `hud.ai/careers` once live.
