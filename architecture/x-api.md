# X (Twitter) API for ehoy agents

*Last verified: 2026-05-24*

Canonical setup for any X/Twitter API access from ehoy agents. Replaces the earlier ad-hoc `bird` (cookie-based) flow which risked banning the live `@menhguin` account.

> *Why a doc:* the previous setup mixed three things — `bird` (cookies → ban risk), the half-finished `dm-export.ts` flow (real OAuth2 but no read-tweet wrapper), and Slack link-unfurl shortcuts. Agents kept falling back to `bird` because no first-party CLI was wired up. This doc fixes that ambiguity by naming the one canonical path: *xurl on Behemoth, with a hard write-restriction at the X dev app level*.

---

## Topology

| Host | Has `xurl`? | Authed? | Role |
|------|------------|---------|------|
| *Carnie Mac mini* | ✅ v1.1.1 | ✅ OAuth2 PKCE | *X-API workhorse* — all reads/refreshes happen here |
| `Minh-Macbook-Pro-Behemoth` (MacBook Pro) | ✅ v1.1.1 | ✅ (auth source) | Original bootstrap machine; `~/.xurl` was scp'd from here to mini |
| Peter Mac mini | (not installed) | n/a | No X needs today |

*One-machine-active-at-a-time* is intentional: refresh tokens *rotate* on use, so if both machines auto-refresh, one wins and the other's `~/.xurl` becomes a 401-printer until reauth.

The *Mac mini is the active workhorse* as of 2026-05-24 03:18 UTC — once the X dev app was confirmed Read-tier (hard write-restriction at the API edge), we transferred auth there so the always-on cron host owns X access for the daily-review hook and any future autonomous workflows.

*Behemoth keeps its `~/.xurl` for now* as a recoverable backup, but should be considered passive — don't invoke `xurl` from Behemoth in normal flows. The next refresh on the mini will rotate the refresh token, after which Behemoth's stored token becomes invalid.

*If you need to re-establish Behemoth as workhorse later:* run `xurl auth oauth2 --app menhguin menhguin` on Behemoth (one-time browser tap), then move workflows back. Two parallel refresh chains will still conflict; pick one canonical host.

## App config (developer.x.com)

- *Client:* `amNhS3pu...:1:ci` (1Password: `Personal - Safe / X Developer API Key`, item id `deau452bv43l5ctswa7g52ff3u`)
- *App permissions:* **Read** *(hard write-restriction at the API edge)*
- *Type:* Web App / Automated App or Bot (Confidential client)
- *Callback URL:* `http://localhost:8080/callback` (xurl default)
- *Tier:* Pay Per Use v2

Read-tier app *does* allow OAuth2 `dm.read` scope despite the portal copy implying otherwise — verified 2026-05-24 (X docs misleading). So we get: read posts ✅, read DMs ✅, write anything ❌ (403 at the API edge regardless of what a client requests).

### X documentation gotchas encountered 2026-05-24

Flagging these here because future-us will hit the same confusion otherwise:

- *Portal radio "Read" implies no DM access.* The User Authentication Settings page presents *App permissions* as three radio options: `Read`, `Read and write`, `Read and write and Direct messages`. The naming strongly implies DM scope only comes with the third option. **Wrong.** OAuth 2.0 PKCE clients can request `dm.read` scope independently and get it granted under the `Read` tier. The "DM" in the radio label only refers to *write* DM capability (sending DMs). Verified by smoke test: app set to `Read`, `xurl dms -n 5` returns DM event objects successfully.
- *"OAuth 1.0a Authentication" label is misleading.* The App permissions section sits under a header that reads "OAuth 1.0a Authentication", suggesting it only affects OAuth 1.0a clients. **Wrong.** This permission caps OAuth 2.0 scopes too — it's an app-level cap that applies to all auth flows.
- *"Generate OAuth 2.0 Access Token" modal is separate from xurl's flow.* That modal mints one-off bearer tokens for manual scripts. xurl uses PKCE with its own scope request, ignoring the modal's checkboxes entirely. Close the modal without generating; xurl auth oauth2 does its own thing.
- *Documented scope requirements don't match observed grants.* Various X dev docs list `tweet.moderate.write` and `dm.read` as requiring "Read and write and DM" tier. In practice, `dm.read` works on Read tier. `tweet.moderate.write` we didn't test but presumably remains write-gated.

Moral: *test what scopes actually grant under your app config*, don't trust the portal copy. The Pay-Per-Use cost of testing a scope request is zero (failed requests are free).

## Auth lifecycle

```
One-time bootstrap (Behemoth, your hands):
  xurl auth oauth2 --app menhguin menhguin
  → browser → click "Authorize app" → tokens land in ~/.xurl
  → never need to repeat unless: X revokes grant, refresh chain breaks,
    or app client_id changes

Recurring (silent, xurl-internal):
  access_token expires after ~2h
  xurl automatically POSTs refresh_token → /2/oauth2/token
  new access_token + new refresh_token returned
  ~/.xurl updated in place
  → zero human involvement, ever
```

*Refresh ≠ reauth.* The browser tap is once-per-app-lifetime, not per-call. The earlier "we have to browser-auth every use" framing was based on no-tooling-installed, not on actual flow shape.

## Canonical entry points

For any agent code that needs X data:

| Need | Tool |
|------|------|
| Single tweet by URL/ID | `scripts/internal/twitter/archive-tweet.sh <id-or-url>` |
| Tweet + full reply tree | `scripts/internal/twitter/archive-tweet.sh <id> --with-replies` |
| DMs (existing structured export) | `scripts/internal/twitter/dm-export.ts` |
| Arbitrary X v2 endpoint | `xurl /2/...` *(run locally on the mini — it's the workhorse)* |

*Don't* use:
- `bird` — cookie-based, risks `@menhguin` ban/throttle. Allowed only for interactive Minh-driven testing, never autonomous.
- raw `curl` against api.twitter.com — bypass the auth wrapper, breaks refresh.
- `tweet-cli`, `openclaw-plugin-x`, `clawbird`, etc — third-party wrappers we'd need to maintain.
- *The `browser` tool, to load an x.com / twitter.com / fxtwitter.com URL.* `xurl read <id>` is ~$0.005, free on 24h refetch, and won't get rate-limited. A browser session for the same job burns orders of magnitude more tokens. The only legitimate fallback path is: `xurl` is 401-ing → follow the **Reauth procedure** below; do not detour through the browser unless Minh explicitly asks.

## Cost model

X API v2 Pay-Per-Use, billed per tweet/user object returned:

| Action | Cost | Notes |
|--------|------|-------|
| Single tweet | ~$0.005 | |
| User profile | ~$0.001 | |
| 100-reply thread | ~$0.50 | conversation_id search returns 1 obj per reply |
| 1000-reply conversation | ~$5.00 | `archive-tweet.sh` caps at 10 pages × 100 = 1000 max |
| DM page (5 events) | ~$0.025 | |
| Refetch same id within 24h UTC | *free* | X dedup window |
| Failed request (4xx/5xx) | *free* | smoke tests don't bleed money |

*Practical implication:* the daily-review hook archiving N tweets/day is bounded — even at 20 shared X links/day, that's $0.10/day = ~$3/month. The big cost only hits if we `--with-replies` on viral threads, which we should do consciously (the script defaults to single-tweet for this reason).

To check spend: `xurl /2/usage/tweets` (locally on the mini) returns current-month consumption against your spending limit.

*Full-archive search (>7 days back) is not available on PPU.* Pro tier ($5K/mo) only. For older threads we fall back to: existing GDPR archive in `ehoy-data/raw/x/twitter-*/` (Minh's own posts only), or accept we can't get the data, or scrape via `bird` if Minh-supervised.

## Daily-review hook

`crons/daily-review.md` Phase 3 grep+archive step: any x.com / twitter.com / fxtwitter.com URL surfaced by Phase 2 sub-agents → `archive-tweet.sh <url>` (single-tweet by default; agent passes `--with-replies` only when the day's discussion clearly hinges on the comment tree).

The script is idempotent — re-archiving an existing `<id>.json` is a no-op unless `--force` is passed, so re-running the daily review is safe.

## Failure modes

| Symptom | Cause | Fix |
|---------|-------|-----|
| `archive-tweet.sh` returns 401 | `~/.xurl` token revoked / refresh chain broken | Re-bootstrap on Behemoth (browser tap), then scp to mini — see *Reauth procedure* below |
| Replies search returns 0 / 404 | Tweet >7 days old | Out of recent-search window. Accept loss or use GDPR archive. |
| `xurl` not on PATH after reboot | npm/brew install removed | Re-install: `cd /tmp && curl -sL https://github.com/xdevplatform/xurl/releases/download/v1.1.1/xurl_Darwin_arm64.tar.gz \| tar xz && sudo mv xurl /opt/homebrew/bin/` |
| Mini's `xurl` returns 401 | refresh chain broken (often: somebody ran `xurl` on Behemoth and rotated the token out from under the mini) | Reauth on Behemoth + scp to mini (see below). *Don't run `xurl` on Behemoth in normal flows.* |
| Agent keeps trying `ssh Behemoth 'xurl ...'` and 401-ing | Stale doc pattern in agent's head | The mini is the workhorse — call `xurl` locally. Behemoth is passive backup only. |

## Reauth procedure (full)

Reauth requires a browser tap (xurl uses Bubble Tea TUI → needs an interactive terminal). Mac mini is headless, so reauth happens on Behemoth, then `~/.xurl` is transferred to the mini.

```bash
# 1. On Behemoth (your terminal, browser available):
xurl auth oauth2 --app menhguin menhguin
# (click "Authorize app" in the browser tab that opens)

# 2. Smoke test from Behemoth:
xurl whoami | head -5     # → @menhguin profile JSON
xurl read 2057969805496668188 | head -10   # → tweet object

# 3. Transfer auth to Mac mini (the active workhorse):
scp Minh-Macbook-Pro-Behemoth:.xurl ~/.xurl    # run from Mac mini
# Verify on mini:
xurl auth status | grep oauth2:    # → "oauth2: menhguin"
xurl whoami                         # → your profile
xurl dms -n 1                       # → DM access confirms full scope

# 4. Smoke test archive-tweet.sh end-to-end:
~/local/ehoy/scripts/internal/twitter/archive-tweet.sh 2057969805496668188 --force
ls -la ~/local/ehoy-data/raw/x/saved-tweets/2057969805496668188.json
```

## Decisions log

- *2026-05-23 night:* discovered ehoy had been using `bird` (cookie scraping) when the official `xurl` CLI was already bundled with OpenClaw at `/opt/homebrew/lib/node_modules/openclaw/skills/xurl/SKILL.md`. The skill required the `xurl` binary which was never installed.
- *2026-05-24:* installed `xurl` v1.1.1 on Behemoth, OAuth2 PKCE bootstrap, configured X dev app as **Read** (hard write-restriction). Verified DM read works under Read-tier despite portal copy saying otherwise.
- *2026-05-24:* added `archive-tweet.sh` as the canonical read wrapper, wired into daily-review Phase 3 hook.
- *2026-05-24 03:18 UTC:* migrated active host to Carnie Mac mini via `scp Minh-Macbook-Pro-Behemoth:.xurl ~/.xurl` once Read-tier hard-write-restriction was confirmed. Mac mini is the always-on cron host, so owning X-API there means the daily-review hook + any future autonomous workflows don't need an SSH hop. Behemoth retained as recoverable backup (but next refresh will invalidate its stored token).
- *Considered and rejected:* second X dev app for parallel Mac mini access — adds management surface, doesn't actually help. One canonical host is simpler.

## Bookmarks endpoint cap status

- *2026-05-24 (first probe, monthly-finance cron):* Root bookmarks endpoint `/2/users/{id}/bookmarks?max_results=50` returned **8696 unique tweets** across 175 paginated pages (`next_token` chain terminated normally). **No 800-cap observed — verdict: uncapped (or cap raised well beyond 800).** Folder endpoint `/2/users/{id}/bookmarks/folders/{folder_id}` only supports `[id, folder_id]` query params (no `tweet.fields`, `expansions`, `max_results`, or `pagination_token`); returns up to 20 IDs per folder with no pagination — for full per-tweet data per folder, cross-reference IDs against the root dump.
- *Cost note:* 8696 bookmarks × $0.001 + 5376 unique authors × $0.010 = ~$62.46 estimated for this run. Higher than the prompt's $25 ceiling — surfaced to #automations. Future runs should consider dropping `expansions=author_id&user.fields=...` to skip the author-expansion cost (the bookmark IDs alone get us $8.70/month).

### Pagination bug: `max_results=100` silently truncates

**Always use `max_results=50` (NOT 100) on `/2/users/{id}/bookmarks`.**

- *Symptom:* At `max_results=100`, X's API stops emitting `next_token` after the first ~1–2 pages. The response *looks* terminal (no `next_token`, no error) so naive clients assume "done" and return a tiny fraction of bookmarks.
  - *2026-05-23 evidence (first attempt, ehoy export):* with `max_results=100`, root endpoint returned **98 tweets then stopped** — misread at the time as a 100-ish hard cap on the endpoint itself. Combined with 20×20 folder dump → only 403 unique. Wrong reading.
  - *2026-05-24 evidence (cap-probe rerun):* same account, same auth, switched to `max_results=50` → **8696 tweets** across 175 pages, terminated naturally. ~22× more data from one parameter change.
- *Confirmed bug, not a tier/account thing:* X devcommunity thread <https://devcommunity.x.com/t/bookmarks-api-v2-stops-paginating-after-3-pages-no-next-token-returned/257339> (Feb 2026); X staff documented workaround = drop `max_results` below 100. Public gist (Feb 2026, peterc/7f3d55d…) explicitly caps at 50 with the comment "X API barfs doing batches of 100".
- *Why this is counterintuitive:* lower `max_results` returns *more total data* because the bug is in `next_token` generation at the page-size=100 boundary, not in the underlying bookmark store. Per-call we get less; across pages we get vastly more because pagination doesn't stall.
- *Action:* `scripts/internal/twitter/` bookmark exporters should hardcode `max_results=50` and add a safety-check assertion if final page count < expected. Do *not* parameterize this — it's a footgun.

## See also

- `scripts/internal/twitter/README.md` — script registry for this directory
- `scripts/internal/twitter/archive-tweet.sh` — canonical archive script
- `architecture/1password.md` — credential storage conventions
- `crons/daily-review.md` Phase 3 — X-link archiving hook
- xurl SKILL.md: `/opt/homebrew/lib/node_modules/openclaw/skills/xurl/SKILL.md`
- xurl upstream: https://github.com/xdevplatform/xurl
