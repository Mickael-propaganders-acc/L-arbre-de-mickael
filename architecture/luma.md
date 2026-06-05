# Luma scraping

*Last verified: 2026-05-26*

How ehoy agents pull event guest lists (and event metadata) from Luma — the undocumented `api.luma.com/event/get-guest-list` endpoint, driven via CDP from a logged-in openclaw browser tab. This doc is the canonical reference; `scripts/luma/README.md` is the in-tree quick-start, and `architecture/custom-scripts-and-crons.md` has the registry row.

> **[CUSTOM]** This file documents a custom scraping flow (`scripts/luma/`) against an undocumented Luma API. See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

---

## Overview

Luma exposes an undocumented authenticated endpoint that returns the full guest list of any event you can see while signed in. No API key, no service account, no developer portal — just a normal `luma.com` session cookie.

```
GET https://api.luma.com/event/get-guest-list?event_api_id=evt-...&pagination_limit=100[&pagination_cursor=...]
```

Returns paginated JSON; each entry is one guest with profile fields: `name`, `bio_short`, `website`, `timezone`, `last_online_at`, and social handles (`x_handle`, `linkedin_handle`, `instagram_handle`, `tiktok_handle`, `youtube_handle`). Only guests who completed a Luma profile appear (matches the on-page "X Going" popup count).

## How it works

The flow is *not* a raw HTTP fetch. A bare `curl` (or any out-of-browser HTTP client) won't carry the right cookies, and the cookie domain is fussy — so we drive the request from inside a logged-in `luma.com` tab in the openclaw browser:

1. **One-time bootstrap** — `openclaw browser start` (locally or `--node Minh-Macbook-Pro-Behemoth` for remote). Open `https://luma.com/signin` in that profile and sign in once. The session cookie persists in `~/.openclaw/browser/openclaw/user-data` until Luma rotates it (months).

2. **CDP-driven fetch** — `scripts/luma/scrape-guests.sh` connects to the openclaw browser's CDP HTTP endpoint, pinned to `127.0.0.1:18800` locally (or `<tailscale-host>:18800` with `--node`). It finds (or opens, via `openclaw browser open --url https://luma.com/home`) a `luma.com` tab, then uses a small Node helper (`_cdp-fetch.js` + the `ws` package, lazy-installed into `~/.openclaw/cache/luma-scrape/`) to call `Runtime.evaluate` with a `fetch()` against `api.luma.com/event/get-guest-list?...`. Cookies are sent because the request originates in a same-origin page context.

3. **Pagination** — the helper loops `pagination_cursor` until the API stops returning one, concatenates entries into a single `{entries: [...]}` payload, and writes it as one JSON file per event.

4. **Slug → event_api_id** — `scripts/luma/lookup-event.sh` hits the unauthenticated `https://api.lu.ma/url?url=<slug>` to resolve `luma.com/<slug>` → `evt-...`. Handy because you usually have the slug, not the api_id.

5. **Output convention** — raw scrapes land in `~/local/ehoy-data/raw/luma/<event-slug>/guest-list.json` per the `architecture/ehoy-data.md` raw-data convention (raw inputs live in `ehoy-data`, not in this repo). Downstream pipelines (e.g. `scripts/hud-rerank/<run>/01-build-candidates-from-luma.py` for the 2026-05-22 hud-hiring batch) stitch the per-event JSONs into a single deduped `candidates.jsonl` keyed on `luma-<api_id>`, with `events_attended[]` + `events_count` rolled up so multi-event attendees can be weighted later.

## Quick start

```bash
# 1. Make sure a browser is logged in
openclaw browser start                                   # local
# or: openclaw browser start --node Minh-Macbook-Pro-Behemoth  # remote
# Then open https://luma.com/signin in that browser and sign in once.

# 2. Resolve slug → event_api_id
./scripts/luma/lookup-event.sh qatufzkn
# -> evt-GwJXNkdfSprvRfs

# 3. Pull guest list(s). With --out, writes <DIR>/<evt-id>.json per event.
./scripts/luma/scrape-guests.sh --out ~/local/ehoy-data/raw/luma/kill-your-saas/ evt-XXX
# Single event, no --out: writes raw JSON to stdout.
```

## Known sharp edges (Chesterton's Fence)

### Cookie domain: `api.luma.com` vs `api.lu.ma`

**Status:** active
**Symptom:** 401 from `api.lu.ma/event/get-guest-list` even when fully signed into `luma.com`.
**Error:** `HTTP 401 Unauthorized`
**Affects:** any HTTP client hitting the wrong domain; observed in CDP-driven fetches as well.

**Mechanism:** Luma operates two hostnames — `luma.com` (current) and `lu.ma` (legacy). The session cookie is set on `luma.com` only, so requests to `api.lu.ma` are unauthenticated regardless of how you make them. The browser doesn't transparently bridge the two; you have to hit the correct apex.

**Workaround:** always use `api.luma.com/event/get-guest-list`. The `lookup-event.sh` helper hits `api.lu.ma/url` — that's fine because that endpoint is *unauthenticated* (no cookie needed).

**Obsolescence signal:** if Luma deprecates `lu.ma` entirely, this stops being a footgun. Until then it stays active.

### Invite tokens (`?pk=g-...`) don't unlock the API

**Status:** active
**Symptom:** Treating the `?pk=` query param from a confirmation email as auth → 401.
**Affects:** anyone trying to scrape without a real signed-in session.

**Mechanism:** The `pk=g-...` token is a per-user proxy for ticket actions (RSVP, cancel, etc.), not an API auth credential. The guest-list endpoint requires a session cookie, full stop.

**Workaround:** sign into the openclaw browser profile once; reuse the cookie.

### Coverage cap (profiled attendees only)

**Status:** active (known limitation, not a bug)
**Symptom:** API guest count < total RSVP count shown on event page.

**Mechanism:** Only guests who created a Luma profile appear in `entries[]`. Matches the on-page "X Going" popup, not the raw RSVP count. Anonymous / no-profile attendees are invisible to the API.

**Workaround:** none — accept the cap. Document the gap when reporting (e.g. the 2026-05-22 batch: 366 / 415 / 118 profiled guests across Kill your SaaS / Build or Die / Future Internet Demos, 760 unique after dedupe).

### Session cookie expiry → 401s

**Status:** active
**Symptom:** Scrape starts returning 401 from `api.luma.com` after weeks/months of working.
**Affects:** the openclaw browser profile that holds the Luma session.

**Mechanism:** Luma's session cookie has a finite lifetime; eventually it expires or gets invalidated server-side.

**Workaround:** open `https://luma.com/home` in the same openclaw browser profile (local or remote node via `openclaw browser open --node ... --url https://luma.com/home`), sign in again. Cookie repersists in `~/.openclaw/browser/openclaw/user-data`. Once-per-(N months) chore, not per-run.

**Obsolescence signal:** if Luma ships a real public API with a long-lived service token, retire this whole flow.

### Endpoint shape drift

**Status:** stale (no drift observed since ≥2024)
**Symptom:** Scraper returns malformed / empty payloads after a Luma deploy.

**Mechanism:** The endpoint is undocumented; nothing prevents Luma from changing the response shape, query params, or path.

**Workaround:** open devtools on the event page in the openclaw browser, click the "X Going" popup, inspect the network tab to find the new shape, update `_cdp-fetch.js` and `01-build-candidates-from-luma.py` accordingly.

**Obsolescence signal:** monitor scrape-guests.sh runs; first malformed-payload incident promotes this entry to active.

## Files

| File | Role |
|------|------|
| `scripts/luma/scrape-guests.sh` | Main scraper. Connects to openclaw browser CDP, drives `fetch()` from a luma.com tab. |
| `scripts/luma/_cdp-fetch.js` | Node helper: opens a websocket to the CDP debugger target, sends `Runtime.evaluate` with a paginated `fetch()` loop. |
| `scripts/luma/lookup-event.sh` | Slug → `evt-...` resolver, hits the unauthenticated `api.lu.ma/url` endpoint. |
| `scripts/luma/README.md` | In-tree quick start; mostly a pointer to this doc plus the gotcha list. |
| `~/.openclaw/cache/luma-scrape/` | Side dir for the lazy-installed `ws` npm dep. Safe to nuke; re-installs on next run. |
| `~/.openclaw/browser/openclaw/user-data/` | Persistent openclaw browser profile holding the Luma session cookie. |

## Dependencies

- `node` (any v18+) — for `_cdp-fetch.js`.
- `npm` — to lazy-install `ws` on first run.
- `openclaw browser` (chromium-based, v144+) — must be running locally or on the named `--node`.
- A live `luma.com` session in that browser profile.
- `python3` — small inline blocks for JSON parsing and entry counting.
- `curl` — to probe the CDP HTTP endpoint at `127.0.0.1:18800` (or `<host>:18800`).

## Cross-references

- `scripts/luma/README.md` — quick start, deliberately short.
- `architecture/custom-scripts-and-crons.md` § `luma/scrape-guests.sh + luma/lookup-event.sh` — registry row.
- `architecture/ehoy-data.md` — convention for where raw scrapes land (`ehoy-data/raw/<source>/<slug>/`).
- `hive/hud/hiring/README.md` — first downstream consumer; the 2026-05-22 hud-hiring rerank batch (`scripts/hud-rerank/2026-05-22-luma-attendees/`).
