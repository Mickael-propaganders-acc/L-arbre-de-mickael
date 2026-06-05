# Peter Troubleshooting

*Last verified: 2026-04-03*

## Quick Diagnosis

```bash
# From Carnie (SSH to Peter's Mac Mini)
ssh peterbot@100.108.83.55 "openclaw gateway status; echo '---'; tail -10 ~/.openclaw/logs/gateway.err.log"

# Log paths
tail -20 ~/.openclaw/logs/gateway.err.log                    # stderr
tail -20 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log        # main log
```

## Common Issues

### Agent not responding (gateway down) (2026-02-23)

**Status:** active
**Symptom:** Peter doesn't respond to Slack messages. No errors visible in Slack.
**Affects:** Peter Mac Mini.
**Mechanism:** Gateway process crashed or was killed (e.g., by auto-update, OOM, or manual stop). LaunchAgent should restart it, but sometimes fails.
**Workaround:**
```bash
ssh peterbot@100.108.83.55 "openclaw gateway restart"
```
**Obsolescence signal:** If OpenClaw adds health-check auto-restart with guaranteed recovery, this becomes less frequent. Test: kill gateway process and verify LaunchAgent restarts it within 10s.

---

### Agent not responding (Slack socket disconnected) (2026-02-23)

**Status:** active
**Symptom:** Peter doesn't respond to Slack messages. Gateway status shows running but Slack connection is stale.
**Affects:** Peter Mac Mini.
**Mechanism:** Slack's Socket Mode WebSocket can silently disconnect without the gateway detecting it. The gateway thinks it's connected but messages aren't flowing.
**Workaround:** Check `gateway.err.log` for Slack connection errors. Gateway restart reconnects:
```bash
ssh peterbot@100.108.83.55 "openclaw gateway restart"
```
**Obsolescence signal:** If OpenClaw adds Slack heartbeat monitoring with auto-reconnect, this should self-heal. Test: disconnect network briefly and verify gateway reconnects within 60s.

---

### Gateway crash-loop (2026-02-23)

**Status:** active
**Symptom:** Gateway repeatedly starts and crashes. `openclaw gateway status` shows it restarting.
**Affects:** Peter Mac Mini.
**Mechanism:** Usually caused by invalid `openclaw.json` config (malformed JSON, bad plugin references, missing API keys). Peter's gateway is loopback-only — simpler than Carnie's setup.
**Workaround:**
```bash
ssh peterbot@100.108.83.55 "openclaw gateway restart"
```
If persistent, check for invalid config:
```bash
ssh peterbot@100.108.83.55 "cat ~/.openclaw/openclaw.json | python3 -c 'import sys,json; print(json.dumps(json.load(sys.stdin).get(\"gateway\",{}), indent=2))'"
```
**Obsolescence signal:** If OpenClaw adds config validation on startup with clear error messages, debugging becomes easier. Test: introduce a typo in `openclaw.json` and verify the error message points to the exact issue.

---

### GitHub push fails (403 or "Repository not found") (2026-03-01)

**Status:** active
**Symptom:** `git push` returns 403 Forbidden or "Repository not found" error.
**Error:** `remote: Permission to hud-evals/repo.git denied` or `Repository not found`
**Affects:** Peter Mac Mini when pushing to repos outside hud-evals org.
**Mechanism:** Peter's `get-token.sh` uses installation ID `121051907` (hud-evals org). Tokens scoped to hud-evals can't access menhguin repos. Separately, branch protection on `main` blocks bot pushes.
**Workaround:**
- Wrong org: `ssh peterbot@100.108.83.55 "gh auth switch --user menhguin"`
- Branch protection: push to a feature branch instead of `main`.
**Obsolescence signal:** If Peter's GitHub App is installed on menhguin org too, the org-scope issue resolves. Test: `gh api /installation/repositories` and verify menhguin repos appear.

---

### Exa plugin broken (#557) (2026-03-15)

**Status:** active
**Symptom:** Exa web search plugin fails silently or throws errors on Peter Mac Mini.
**Error:** Plugin initialization failure (env vars not resolved)
**Affects:** Peter Mac Mini only (launchd environment).
**Mechanism:** LaunchAgent processes don't inherit the full shell environment. Exa plugin relies on environment variables (`EXA_API_KEY`) that aren't available in the launchd context.
**Workaround:** Use web search via Carnie, or install mcporter on Peter to provide env vars to launchd.
**Obsolescence signal:** If OpenClaw resolves launchd env passthrough (tracked as #557), or if Exa plugin reads from `openclaw.json` instead of env vars, this resolves. Test: `ssh peter-mac 'openclaw plugin test exa'`.

---

### Device pairing issues (loopback) (2026-02-23)

**Status:** active
**Symptom:** Gateway demands device pairing after restart, blocking connections.
**Affects:** Peter Mac Mini (rare due to loopback-only config).
**Mechanism:** OpenClaw's device identity store can become stale after restarts. Loopback-only config makes this rare but not impossible.
**Workaround:**
```bash
ssh peterbot@100.108.83.55 "openclaw config set gateway.auth.mode none && openclaw gateway restart"
```
**Obsolescence signal:** If OpenClaw ships persistent identity that survives restarts cleanly, this becomes irrelevant. Test: restart gateway 3x and verify no pairing prompts.

---

### Slack WebSocket pong timeout (2026-04-03)

**Status:** active
**Symptom:** Repeated warnings in gateway.err.log: "A pong wasn't received from the server before the timeout of 5000ms!"
**Error:** WebSocket pong timeout across multiple connections
**Affects:** Peter Mac Mini, possibly all OpenClaw instances with Slack
**Mechanism:** Slack's WebSocket connection expects periodic pong responses. Under load or network latency, the 5000ms timeout can be exceeded, causing the connection to drop and reconnect.
**Workaround:** Gateway restart clears stale connections. Usually self-recovers within minutes.
**Obsolescence signal:** If OpenClaw increases the pong timeout or Slack changes their WebSocket requirements, this may resolve. Test: monitor logs for 24h after gateway restart — if no pong timeouts, consider resolved.

---

## Gateway Bind Config

| Host | Bind | Why |
|------|------|-----|
| Peter Mac Mini | `loopback` | No remote nodes needed |
| Peter VPS (fallback) | `loopback` | Same |

---

## Peter-Specific Context

- Peter runs on a separate Mac Mini from Carnie (`peters-mac-mini`)
- Standalone gateway (migrated from node on Carnie's gateway, 2026-03-23)
- Primary use: HUD hiring automation (Ashby, Resend, Slack)
- GitHub auth: `hud-ai-agents[bot]` for hud-evals repos, `menhguin` PAT as fallback
- Slack: HUD workspace only

## Diagnostic Commands

```bash
# From Carnie
ssh peterbot@100.108.83.55 "openclaw gateway status"
ssh peterbot@100.108.83.55 "tail -20 ~/.openclaw/logs/gateway.err.log"          # stderr
ssh peterbot@100.108.83.55 "tail -20 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log"  # main log
ssh peterbot@100.108.83.55 "gh auth status"
ssh peterbot@100.108.83.55 "df -h"
```
