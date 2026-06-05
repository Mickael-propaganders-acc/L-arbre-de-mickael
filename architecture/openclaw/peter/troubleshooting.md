# Peter Troubleshooting

*Last verified: 2026-05-13*

Symptom → fix reference for Peter-specific issues (Slack socket disconnects, GitHub push failures, Exa plugin, op-run-over-ssh, image attachments).

> **[CUSTOM]** Several entries here document custom workarounds (`~/.op-token` mirror, `.zshenv` Homebrew PATH fix, sharp dependency reinstall). See [../custom-scripts-and-crons.md](../custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Quick Diagnosis

```bash
# From Carnie (SSH to Peter's Mac Mini)
ssh peterbot@100.108.83.55 "openclaw gateway status; echo '---'; tail -10 ~/.openclaw/logs/gateway.err.log"

# Log paths
tail -20 ~/.openclaw/logs/gateway.err.log                    # stderr
tail -20 /tmp/openclaw/openclaw-$(date +%Y-%m-%d).log        # main log
```

## Common Issues

### Image attachments fail with `sharp` missing (2026-05-13)

**Status:** likely active (untested on Peter)
**Affects:** Peter — same shared-global-install exposure as Carnie. Not yet verified on Peter because the host was offline when Carnie hit this.

**Mechanism + symptom + reasoning:** See the canonical entry in [`../carnie/troubleshooting.md` — "Image attachments fail with sharp missing"](../carnie/troubleshooting.md#image-attachments-fail-with-sharp-missing-2026-05-13). Both Carnie and Peter use the same `/opt/homebrew/lib/node_modules/openclaw` global install pattern; the same root cause applies.

**Peter-specific workaround** (ssh-prefixed):
```bash
ssh peter-mac 'cd /opt/homebrew/lib/node_modules/openclaw && npm install sharp --no-save && openclaw gateway restart'
```
Verify by sending Peter an image attachment via Slack — should be visible to the model.

**Obsolescence signal:** `ssh peter-mac 'ls /opt/homebrew/lib/node_modules/openclaw/node_modules/sharp/package.json'` — if present, this entry doesn't apply.

---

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
**Mechanism:** Peter's `get-token.sh` uses installation ID `121051907` (hud-evals org). Tokens scoped to hud-evals can't access menhguin repos.

Formerly, `hud-evals/peter-bot:main` also had a classic branch protection rule (`required_approving_review_count: 1`) which blocked direct bot pushes — the original reason for it has been lost to time (likely a default safety setup when the repo was created 2026-02-12, around when Peter was first deployed; possibly to force a human checkpoint on Peter's autonomous pushes to its own workspace). On 2026-05-10, Minh confirmed he didn't remember the reason and we removed the protection ourselves so Peter can push directly to main again. *If something painful happens because of this, that's the lost reason — reinstate protection and add the rationale here.*
**Workaround:**
- Wrong org: `ssh peterbot@100.108.83.55 "gh auth switch --user menhguin"`
- ~~Branch protection: push to a feature branch instead of `main`.~~ (removed 2026-05-10; direct push to main works now)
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

### `op run` over ssh fails (tilde + token visibility) (2026-04-19)

**Status:** active
**Symptom:** `ssh peter-mac 'op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart'` fails with either `open ~/.openclaw/.env.op: no such file or directory` or `No accounts configured for use with 1Password CLI.`
**Affects:** Peter Mac Mini when invoking `op run` via non-interactive ssh from Carnie / other hosts.

**Mechanism:** Two compounding issues:
1. `op run --env-file=~/...` does **not** expand `~` — the path is passed to `op` as a literal string. Shell tilde expansion only happens on unquoted bare tokens in the caller's shell, not inside the remote double-quoted command.
2. `OP_SERVICE_ACCOUNT_TOKEN` lives **only** in the `ai.openclaw.gateway.plist` `EnvironmentVariables` dict — it's scoped to that LaunchAgent process, not user-wide. `launchctl getenv OP_SERVICE_ACCOUNT_TOKEN` returns empty, and non-interactive ssh (which skips `.zshrc` and `.zprofile`) sees no token.

**Workaround:** Two-part fix applied 2026-04-19:
1. **Always use `$HOME`, never `~`, in ssh'd `op run` commands:**
   ```bash
   ssh peter-mac 'op run --env-file=$HOME/.openclaw/.env.op -- openclaw gateway restart'
   ```
2. **Mirror the token into `~/.op-token` and source from `.zshenv`** (which *does* run for non-interactive ssh):
   ```bash
   # On Peter (one-time)
   TOKEN=$(/usr/libexec/PlistBuddy -c "Print :EnvironmentVariables:OP_SERVICE_ACCOUNT_TOKEN" \
     ~/Library/LaunchAgents/ai.openclaw.gateway.plist)
   umask 077
   echo "export OP_SERVICE_ACCOUNT_TOKEN='$TOKEN'" > ~/.op-token
   chmod 600 ~/.op-token
   cat >> ~/.zshenv << 'EOF'

   # OpenClaw 1Password service account token (mirrors plist for CLI/remote-op run usage)
   [ -f ~/.op-token ] && source ~/.op-token
   EOF
   ```
   No new disk-exposure surface: the token already exists in the plist in plaintext; `~/.op-token` is mode-600 and owned by `peterbot`.

**Obsolescence signal:** If (a) `op run` starts expanding `~` in `--env-file` paths, or (b) OpenClaw exposes `OP_SERVICE_ACCOUNT_TOKEN` via a shared mechanism readable by non-interactive ssh shells (e.g., `launchctl setenv` at login), the mirror file becomes unnecessary. Test: delete `~/.op-token`, remove the `.zshenv` source line, rerun the op-run restart command over ssh, confirm it still resolves secrets.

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
