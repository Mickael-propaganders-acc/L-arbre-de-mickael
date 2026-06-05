# Hermes Migration — Breakage-Risk Matrix

*Created 2026-06-01 during task #693 yolo-migration push.*

Ranked first by **likelihood of breaking on the OpenClaw → Hermes switch** (how tightly intertwined the integration is with OpenClaw's runtime/config surface), then by **how frequently I made real tool calls to it in the past 7 days**. Source for frequency: `~/.openclaw/agents/main/sessions/*.jsonl` scan, 349 sessions.

## TL;DR

- **Tier A (high break risk, high use):** Slack channel routing, browser-automation (`profile=user`), GOG, 1Password exec providers, OpenClaw CLI shell-outs, Honcho host-key, subagents/`sessions_spawn`.
- **Tier B (medium break risk):** crons, MCP-via-MCPorter, message tool's Slack-specific blocks (`slack_buttons`/`slack_select`), node-RPC (camera/screen/notif — already dormant on behemoth).
- **Tier C (low break risk, called separately):** Home Assistant, Oura, IBKR, Crypto.com, Pocket, Beeper, X — they go via `op read` → `curl`/SDK and don't care which agent runtime is calling.

## Frequency baseline (7d, `toolCall` events)

```
   3501  exec               (most integrations live here as shelled-out commands)
    471  process
    336  browser
    297  write
    226  read
    207  web_search
    189  edit
     96  message            (49 send, 40 read, 5 upload-file, 2 edit)
     70  cron               (32 add, 14 update, 8 list, 7 runs, 4 remove, …)
     69  sessions_spawn
     65  web_fetch
     50  gateway            (20 schema.lookup, 15 config.get, 9 restart, …)
     44  sessions_yield
     29  honcho_search_messages
     22  honcho_search_conclusions
     20  nodes              (18 status, 1 describe, 1 invoke)
     10  honcho_ask
```

Inside `exec` (top binaries / scripts), 7d:
```
325  cd ~/local/ehoy   (workspace pivots — agnostic)
311  ls   235  ssh   215  echo   179  grep   154  cat   121  python3
112  gog          ← will break (CLI lives in OpenClaw skill expectations)
112  op           ← change shape only (env vs exec providers)
107  /tmp/dr-env.sh  (daily review one-shot env)
106  openclaw     ← will literally not exist on Hermes
 62  tailscale    ← unaffected
 26  /tmp/1p-probe  (last yesterday's task scaffolding)
 18  brew
```

## The matrix

| # | Surface | Break risk | 7d call vol | Where it lives in OC | What changes on Hermes | Verification |
|---|---------|-----------|-------------|---|---|---|
| 1 | **Slack channel routing** (per-channel `requireMention: false`, allowlist 18 channels + 5 users + DMs) | **High** | 96 msg calls, ~all sessions | `~/.openclaw/openclaw.json` `channels.slack` (full block) | Hermes has `slack.allowed_channels` + `slack.channel_prompts` + `slack.require_mention` (single bool, not per-channel). Per Minh's call today: live with `require_mention: true` during soak; final swap = port full per-channel block. | Smoke: send to #main without `@carnie` and confirm reply lands |
| 2 | **`openclaw` CLI shell-outs** (`openclaw config`, `openclaw doctor`, `openclaw plugins`, `openclaw skills`) | **Will literally break** | 106 exec calls | scripts in `architecture/openclaw/*.md`, several skills | `openclaw` binary doesn't exist on Hermes. Replace with `hermes` CLI equivalents (`hermes config get|patch`, `hermes gateway status|restart`). Most scripts are *agent-discovered* not crontab, so this surfaces as recoverable errors during normal use. | `grep -rn "openclaw " architecture/ scripts/ skills/ \| wc -l` → set of call sites to port |
| 3 | **1Password exec providers** (`op-slack-bot/app/user`, `op-hud-api`, 14+ on Peter) | **Shape change required (not breaking)** | 112 op + 40 env-injected | `secrets.providers` block in openclaw.json | Hermes has no `exec`-provider config. Resolution flow moves up-stack to `op run --env-file ~/.hermes/.env.op` at launchd. Already implemented (see `architecture/hermes/1password-launchd.md`) and verified working for Lily. | `op-probe.sh` (below) — runs `op read` on each canonical ref + reports status code |
| 4 | **GOG (Google OAuth keyring)** | **High** — wrapped CLI | 112 exec calls | `gog` CLI uses `GOG_KEYRING_PASSWORD` env + keyring stored at OpenClaw vault | Need to confirm `gog` CLI is still on PATH from Hermes env. Keyring path unchanged. Only risk: `GOG_KEYRING_PASSWORD` env var must be in `~/.hermes/.env.op`. | `gog-probe.sh` — `gog -a minh1228@gmail.com calendar list --max 1` returns ≥1 event |
| 5 | **browser-automation** (`profile=user` Chrome, OpenClaw-managed Playwright server) | **High** | 336 calls (221 act, 61 tabs) | `~/.openclaw/browser/` runtime + plugin code | Hermes has its own browser tool with different driver shape (per `~/.hermes/config.yaml` browser block — engine: auto, cdp_url). Selector/refs likely portable but per-call signatures differ. | `browser-probe`: Hermes side — open a tab + read title |
| 6 | **`sessions_spawn` / subagents** | **High** — pattern but config-driven | 69 spawn + 44 yield calls | `agents.defaults.subagents` (timeout 7200, max 50/20) | Hermes has `agent.child_timeout_seconds: 600` + `max_concurrent_children: 3` + `orchestrator_enabled: true`. Minh greenlit raising to OC values. Also `subagent_auto_approve: false` (approval-gated). | Patch config + smoke: spawn a 60s subagent that writes a tmp file, confirm parent sees completion event |
| 7 | **Honcho** (cross-session memory, host-key + peer config) | **Medium** | 29 search-msg + 22 search-conc + 10 ask | OC plugin reads `HONCHO_HOST` from `plugins.entries.openclaw-honcho.config` + plugin auto-derives peer name | Hermes has its own Honcho plugin path. Per #693 P2 resolution: same workspace `openclaw`, same owner peer, new aiPeer `carnie-hermes`. | `honcho-probe.sh` — count recent observations in last 24h on owner peer |
| 8 | **Cron** (70 calls, 32 adds) | **Medium** | 70 calls 7d | OC `cron list/add/update/wake` first-class tool | Hermes has `cronjob` toolset (kanban-side and dispatch_in_gateway). API shape similar but exec semantics differ. Migration = export OC `cron list` → re-add on Hermes after switch. | `cron snapshot` already exists at `architecture/openclaw/cron-snapshot-2026-05-25.json`; refresh first |
| 9 | **`message` tool Slack extensions** (`slack_buttons`, `slack_select`, `trackToolCalls`) | **Medium** | within 96 msg calls | OC Slack plugin features | Hermes' messaging toolset is generic — Block Kit support unclear. Test via send-with-button → click → confirm interaction round-trip. | `slack-buttons-probe`: send a button, confirm click event observed |
| 10 | **MCP / `mcporter`** (configured servers) | **Medium** | rarely surfaced directly | `~/.openclaw/openclaw.json` `mcp` block | Hermes has native MCP support but config shape differs. Re-register each server. | `hermes mcp list` after migration, expected ≥ same count |
| 11 | **`nodes` tool** (camera/screen/notif/location/invoke) | **Medium → zero** | 20 calls (mostly status checks) | OC node-pairing protocol | Hermes has *no* nodes concept (only `google_meet/node` plugin pattern). Behemoth node already disconnected. Per #693: accept loss; HA covers location. | Skip — accepted loss |
| 12 | Tailscale (SSH-over-tailnet) | **Low** | 62 calls | OS-level | Tailnet unchanged. `ssh behemoth.tailcc8211.ts.net "command"` works the same. | `tailscale-probe`: `ssh minh-macbook-pro-behemoth.tailcc8211.ts.net "hostname"` |
| 13 | Home Assistant (long-lived token, REST) | **Low** | not in last 7d (background scripts) | `architecture/home-assistant.md` — pure curl with `HASS_TOKEN` | Unchanged. Hermes ships native HA tool + WS adapter (upside!), but our existing curl-based scripts continue working. | `ha-probe`: `curl -H "Authorization: Bearer $HASS_TOKEN" $HASS_URL/api/` → `{"message":"API running."}` |
| 14 | Oura | **Low** | not in last 7d | curl with PAT | Unchanged | `oura-probe`: GET `/v2/usercollection/personal_info` 200 |
| 15 | IBKR (Flex Query) | **Low** | not in last 7d | curl with token | Unchanged | `ibkr-probe`: Flex SendRequest → Success |
| 16 | Crypto.com, Pocket, X, Beeper, Reddit | **Low** | rare/none | each via own SDK | Unchanged (anomalies pre-existing, see 2026-05-31 1P probe sweep) | use existing `1p-probe` outputs as baseline; no fresh probe needed |
| 17 | TTS (`sag` / ElevenLabs) | **Low-medium** | rare | OC `tts` tool wrapping ElevenLabs | Hermes has `tts:` config block with multiple providers including ElevenLabs; should be drop-in. | smoke: `tts text "test"` returns audio attachment |

## Probe scripts

Located at `ehoy-data/raw/misc/hermes-migration-probes/` (probes live in `ehoy-data`, not the `ehoy` repo — same home as last sweep's `1p-scope-probe-task709-2026-05.py`). Each is idempotent, prints `PASS:` / `FAIL:` lines, exits 0 if all pass, non-zero count = failed probes.

```
ehoy-data/raw/misc/hermes-migration-probes/
├─ run-all.sh                 # orchestrator; runs every probe + summary
├─ op-probe.sh                # 1Password — read canonical refs
├─ gog-probe.sh               # Google OAuth via gog CLI
├─ tailscale-probe.sh         # ssh-over-tailnet to behemoth
├─ ha-probe.sh                # Home Assistant REST liveness
├─ slack-bot-probe.sh         # auth.test on bot/app/user tokens
├─ honcho-probe.sh            # API liveness + recent observations on owner peer
└─ README.md
```

Borrowed from yesterday's 1P probe (`ehoy-data/raw/misc/1p-scope-probe-task709-2026-05.py`) — same `op read` → live-endpoint pattern, but kept as small shell scripts so they're runnable from Hermes-side directly with no Python deps.

## Open verification work (after probes pass)

- Smoke a real subagent spawn from Hermes with `runTimeoutSeconds: 7200` applied (Minh greenlit raising)
- Click a slack-button on a test message to verify interactive round-trip
- Confirm Honcho `add_messages` from Hermes reaches the same workspace owner peer as OpenClaw

## What I'm NOT probing (deliberate)

- Anything in Tier C (HA/Oura/IBKR/Crypto/Pocket/X/Beeper) beyond a one-shot liveness — these don't care about the agent runtime, only that `op read` resolves the cred + a binary is on PATH. Last sweep was 2026-05-31; baseline is fresh.
- Slack-mode socket reconnect flap (#643) — pre-existing, will likely behave the same on Hermes.
- Browser-automation deep selectors — only a one-tab smoke. If we move to Hermes full-time we'll do a Tier A browser regression sweep separately.
