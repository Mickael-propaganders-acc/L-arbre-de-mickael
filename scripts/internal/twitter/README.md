# scripts/internal/twitter

Programmatic X (formerly Twitter) API v2 scripts. Distinct from the periodic X GDPR archive at `ehoy-data/raw/x/<archive-date>/` which is a separate one-shot full export. (Bot-side convention: directory is `raw/x/` even though humans still say "Twitter" colloquially.)

*Last verified: 2026-05-24*

> *2026-05-24:* the `xurl`-based path (`archive-tweet.sh` below + `architecture/x-api.md`) is now the canonical X-API workflow. The `*.ts` scripts in this directory predate `xurl` and still work, but new agent code should call `archive-tweet.sh` for reads instead of building bespoke OAuth flows. The `.ts` files remain for DM export (which `xurl` covers too, but the existing structured output format is established).
>
> *2026-06-04:* **Do not fall back to the `browser` tool for x.com / twitter.com / fxtwitter.com URLs.** `xurl read <id>` (or `archive-tweet.sh <url>`) costs ~$0.005, free on 24h refetch, no rate-limit / Cloudflare risk. A browser session for the same single tweet wastes orders of magnitude more tokens and time. If `xurl` is 401-ing, recover via the reauth procedure in `architecture/x-api.md` — don't sidestep it with the browser unless Minh explicitly asks.

---

## Files

| File | Purpose | Run frequency |
|------|---------|---------------|
| `archive-tweet.sh` | Archive a single tweet (+optional replies, +media) to `ehoy-data/raw/x/saved-tweets/<id>.json`. Auto-routes to Behemoth over SSH if local `xurl` isn't authed. | Per shared X link (daily-review hook + ad-hoc) |
| `oauth-bootstrap.ts` | One-time OAuth 2.0 PKCE auth → stashes refresh_token in 1Password (predates `xurl`; kept for the `dm-export.ts` flow) | Once (re-run if refresh_token expires after ~6mo inactivity) |
| `dm-export.ts` | Headless: refresh access_token, paginate DM events with a participant, write JSON to `ehoy-data/raw/x/` | Ad-hoc or monthly cron |

## 1Password item

All credentials live in `Personal - Safe / X Developer API Key` (item id `deau452bv43l5ctswa7g52ff3u`). Fields:

- `credential` — client_secret (CONCEALED)
- `client_id` — OAuth 2.0 client id
- `refresh_token` — populated by `oauth-bootstrap.ts` (CONCEALED)
- `project_id`, `app_name`, `callback_url`, `app_permissions`, `tier` — metadata

## Required env vars

These should be in `~/.openclaw/.env.op` (Behemoth or wherever you run from):

```
X_CLIENT_ID=op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/client_id
X_CLIENT_SECRET=op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/credential
X_REFRESH_TOKEN=op://Personal - Safe/deau452bv43l5ctswa7g52ff3u/refresh_token
```

The third one only resolves after `oauth-bootstrap.ts` runs once. Until then, `dm-export.ts` will fail with a clear message.

## First run (bootstrap)

```bash
# From the ehoy repo root, on a machine with a browser (Behemoth, not Carnie mini)
op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/oauth-bootstrap.ts
```

- Pops your browser to `https://x.com/i/oauth2/authorize?...`
- You click "Authorize"
- Script captures the redirect on `localhost:8080/callback`
- Exchanges the code for access_token + refresh_token
- Writes refresh_token back to the 1Password item automatically

## Recurring use (export)

```bash
# Default: export DMs with Asuka (id 2758050649)
op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts

# By handle (resolves to id first)
op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts --handle VoidAsuka

# Custom output path
op run --env-file=~/.openclaw/.env.op -- npx tsx scripts/internal/twitter/dm-export.ts \
  --participant 2758050649 --out /tmp/foo.json
```

Output schema (JSON):

```json
{
  "participantId": "2758050649",
  "handle": "VoidAsuka",
  "exportedAt": "2026-05-11T19:40:00.000Z",
  "pageCount": 12,
  "eventCount": 1146,
  "events": [ /* DM event objects per X API v2 schema */ ],
  "includes": { "users": [...], "tweets": [...], "media": [...] }
}
```

## Cost notes

X API v2 is now Pay Per Use (added 2026-05). DM event reads are billed per call.
For one-off exports this is negligible; if a monthly cron is set up, monitor
spend on the developer portal billing dashboard.

## Scopes

The bootstrap requests these OAuth 2.0 scopes:
- `dm.read` — read DM events
- `users.read` — resolve handles to user ids
- `tweet.read` — resolve referenced tweets in DMs
- `offline.access` — get a refresh_token (otherwise the access_token expires in 2h and there's no way to renew without re-auth)

## Failure modes

- **Refresh token expired** (no use in ~6 months) → re-run `oauth-bootstrap.ts`.
- **App permissions wrong** (e.g. only "Read", missing "Direct messages") → fix in X dev portal, re-run bootstrap.
- **Rate limit** → `dm-export.ts` waits for the reset window automatically.
- **op CLI not available** → bootstrap will print the manual `op item edit` command for you to run on a machine that has op signed in.

## See also

- `architecture/x-api.md` — **canonical xurl setup, Behemoth-only host, cost model, hard write-restriction**
- `architecture/1password.md` — credential format conventions
- `architecture/custom-scripts-and-crons.md` — script registry
- `ehoy-data/raw/x/saved-tweets/` — per-tweet archive output
- `ehoy-data/raw/x/<archive-date>/` — periodic GDPR full export
- `scripts/archived/twitter/` — older one-off scripts that operated on the GDPR archive (not this API path)

## archive-tweet.sh quick reference

```bash
# Archive a single tweet (cheapest, ~$0.005)
~/local/ehoy/scripts/internal/twitter/archive-tweet.sh https://x.com/menhguin/status/2057969805496668188

# Or by raw id
~/local/ehoy/scripts/internal/twitter/archive-tweet.sh 2057969805496668188

# Archive with full reply tree (last 7 days only, ~$0.005 per reply)
~/local/ehoy/scripts/internal/twitter/archive-tweet.sh 2057969805496668188 --with-replies

# Force re-fetch (skips the idempotency check)
~/local/ehoy/scripts/internal/twitter/archive-tweet.sh 2057969805496668188 --force
```

Env var `X_API_VIA=local|behemoth|ssh` overrides host routing (default: prefer local if `xurl auth status` shows oauth2, else SSH to `Minh-Macbook-Pro-Behemoth`).
