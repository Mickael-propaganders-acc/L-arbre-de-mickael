# scripts/luma/

Scrape Luma event guest lists (and event metadata) using a logged-in browser session.

## What & why

Luma exposes an **undocumented** authenticated endpoint that returns the full guest list of any event you can see:

```
GET https://api.luma.com/event/get-guest-list?event_api_id=evt-...&pagination_limit=100[&pagination_cursor=...]
```

Returns paginated JSON entries with each guest's profile: name, bio, website, timezone, last_online_at, and social handles (X / LinkedIn / Instagram / TikTok / YouTube). No API key, no service account — just a Luma session cookie.

**Gotchas** (the painful kind):

1. **Cookie domain mismatch.** `api.lu.ma/event/get-guest-list` returns 401 even when logged in. You *must* hit `api.luma.com/event/get-guest-list`. The luma.com cookie isn't sent to the lu.ma domain.
2. **The per-guest invite token (`?pk=g-...` in confirmation emails) does NOT unlock the API.** It's just the per-user proxy for ticket actions. You need a real session.
3. **Only profiled guests are returned.** Matches what the "X Going" popup shows on the event page (e.g. Future Internet Demos has 118 in the API even though more attended — the rest never completed a Luma profile).

Bonus unauthenticated helper: `https://api.lu.ma/url?url=<slug>` returns event metadata (including `api_id`). Handy for slug → event_api_id lookup without scraping the page.

## Files

- `scrape-guests.sh` — pulls one or more events. Reuses the logged-in `openclaw` browser profile via CDP. Defaults to running on the local node; pass `--node Minh-Macbook-Pro-Behemoth` to drive a remote node over Tailscale.
- `lookup-event.sh` — slug → event_api_id (uses the unauthenticated `api.lu.ma/url` endpoint).

## Usage

```bash
# 1. Make sure a browser is logged into Luma
openclaw browser start                                   # local
# (or)
openclaw browser start --node Minh-Macbook-Pro-Behemoth  # remote
# Then open https://luma.com/signin in that browser and sign in once.

# 2. Resolve a slug to an event_api_id
./lookup-event.sh qatufzkn
# -> evt-GwJXNkdfSprvRfs

# 3. Pull the guest list. Output is raw JSON to stdout.
./scrape-guests.sh evt-GwJXNkdfSprvRfs > /tmp/guests.json

# Multi-event (writes per-event files into a directory):
./scrape-guests.sh --out ~/local/ehoy-data/raw/luma/<event-slug>/ evt-XXX evt-YYY
```

Where the data lives: per long-standing convention, raw scrape outputs go in `~/local/ehoy-data/raw/luma/<event-slug>/`, not in this repo. See `architecture/ehoy-data.md`.

## When this breaks

If you start getting 401s back from `api.luma.com`, the session cookie expired. Open `https://luma.com/home` in the same browser profile and sign in again. The cookie is persistent in the openclaw browser's userDataDir (`~/.openclaw/browser/openclaw/user-data`), so "log in once forever" still applies.

If the endpoint shape changes (Luma rev'd their API), the network tab on `luma.com` while clicking the "X Going" popup will show the new shape. The endpoint name has been stable since at least 2024.

## Verified

- 2026-05-22 — pulled 366 / 415 / 118 guests across Kill your SaaS, Build or Die, Future Internet Demos. No rate limit observed at ~9 pages across three events.
