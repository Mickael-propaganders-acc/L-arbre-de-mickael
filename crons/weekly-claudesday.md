# Weekly Claudesday — Update & Maintenance

> 🛑 **DO NOT AUTONOMOUSLY UPDATE PACKAGES OR DEPENDENCIES.** 🛑
>
> **No package, dependency, plugin, skill, or binary may be installed, upgraded, downgraded, or reinstalled without an explicit Slack approval reply from Minh (<@U08HLS86GJK>) tagged in the proposal message for that specific surface.**
>
> This rule applies to: `brew install/upgrade`, `npm install/update/install -g`, `pip install`, `uv pip install`, `openclaw plugins install/update`, `openclaw skills update`, `gem`, `cargo`, `pipx`, and any other package manager. It applies whether the cron is firing on schedule, an agent is troubleshooting, or you think it would obviously be fine. If in doubt, propose and wait.
>
> The only safe install during this cron is `osv-scanner` itself (Phase 2), and only if it's not yet present.
>
> *Why this rule exists:* On 2026-05-11 the Mini Shai-Hulud npm worm compromised `@mistralai/mistralai@2.2.2–2.2.4`. Carnie and Behemoth were on 2.2.1 (transitive via `@mariozechner/pi-ai`). Had this cron's old auto-update phase run on Sun 2026-05-17 with `npm install -g openclaw@latest`, it would have silently re-resolved the transitive tree and pulled the compromised range. The OSV `database_specific.versions` cross-check would catch it during Phase 3, but only if Phase 3 actually stops and waits instead of proceeding. This rule makes "stop and wait" non-negotiable.
>
> *How to comply:* Phase 2 (security sweep) and Phase 3 (proposal) run autonomously. Phase 4 (apply) **must not run** until Minh replies `approve <surface>` or `approve all` (or taps the Slack button) in the proposal thread. If no reply arrives, leave everything as-is and re-propose next Claudesday. Do not infer permission from earlier approvals, similar approvals, related approvals, urgency, or quiet hours.
>
> ---
>
> Full weekly maintenance cycle: cleanup first, then security sweep, then update *proposal* (not apply), then verification.
> Ordered least-to-most disruptive so safe ops always complete even if updates are skipped.
>
> **Schedule:** `0 10 * * 0` (Sunday 10:00 AM) — Asia/Singapore
> **Delivery:** #automations (C0ACD2BU01X)
>
> **Design rationale (2026-05-13):** Replaced auto-update with propose-and-approve after the Mini Shai-Hulud npm supply chain attack. OpenClaw bundles ~58 transitive npm deps that update opaquely with each `openclaw@latest` install. Two close calls in May 2026: (1) `@mistralai/mistralai@2.2.2–2.2.4` compromised May 11 — we were on 2.2.1, one patch version below; auto-update on Sun May 17 would have pulled the compromised range; (2) sharp pruned from Carnie's node_modules killed image attachment processing. Manual approval via Slack message is the lowest-friction human-in-the-loop — gates only the install step while everything else (enumeration, OSV scan, changelog) stays automated. See `architecture/openclaw/shared-infra.md` § Supply Chain Security.

## Machines

- **Carnie Mac Mini** (local) — primary
- **Peter Mac Mini** — `ssh peter-mac` (or `ssh peterbot@100.108.83.55`)
- **MacBook Behemoth** — `ssh minh@100.87.135.53` (skip if unreachable / lid closed)

---

## Phase 1: Maintenance (non-disruptive)

Run on both Carnie and Peter unless noted.

### 1a) Kill Respawned Unnecessary Daemons

These daemons should be disabled via launchctl, but may respawn after macOS updates. Kill them if running:

```bash
for proc in mediaanalysisd photoanalysisd photolibraryd knowledgeconstructiond siriinferenced siriknowledged suggestd assistantd Safari nbagent avatarsd askpermissiond appstoreagent betaenrollmentagent SafariBookmarksSyncAgent SafariNotificationAgent "Safari.History" "Safari.PasswordBreachAgent" appplaceholdersyncd CloudPhotosConfiguration "GameController.gamecontrolleragentd" promotedcontentd amsengagementd amsondevicestoraged businessservicesd heard AccessibilityVisualsAgent "MobileAccessoryUpdater.fudHelperAgent" StocksWidget NewsToday2 WeatherWidget WorldClockWidget CalendarWidgetExtension SiriSuggestionsBookkeepingService "Safari.SafeBrowsing.Service"; do killall "$proc" 2>/dev/null; done
```

### 1b) Clear Caches

Delete if they exist (safe, auto-rebuild):
- `~/Library/Caches/Google`
- `~/Library/Caches/SiriTTS`
- `~/Library/Caches/pip`
- `~/Library/Caches/node-gyp`
- `~/Library/Caches/GeoServices`
- `~/Library/Caches/com.apple.python`
- `~/Library/Caches/com.apple.helpd`

Run `brew cleanup --prune=0` and `pnpm store prune` on both.

### 1c) Verify Chrome Extensions Blocked

`defaults read com.google.Chrome ExtensionInstallBlocklist` should show `("*")`. Re-apply if missing:
```bash
defaults write com.google.Chrome ExtensionInstallBlocklist -array "*"
```

### 1d) RAM + Disk Baseline

Report current RAM (`ps aux` total RSS) and disk usage (`df -h /`) for both machines. This is the pre-update baseline.

### 1e) macOS Software Update Check (read-only)

Check for pending macOS / Safari / Rapid Security Response updates on each reachable machine:

```bash
softwareupdate --list 2>&1 | grep -E "^\*|Action:" | head -20
```

**This is a *check only* — never run `softwareupdate -i` or `softwareupdate --install` autonomously.** macOS updates require Minh's password and usually a reboot (which would kill the gateway / sever the SSH session on remote hosts). Surface what's pending in the Phase 6 report so Minh can apply at a convenient time, ideally on a physical visit to the Mac mini (Carnie) since restart-with-no-screen recovery depends on auto-login (FileVault off + `autoLoginUser=minh`) staying intact.

Flag in the digest:
- `Action: restart` → needs full reboot (point releases, major versions)
- No `Action:` → typically Safari / Command Line Tools, no reboot
- Anything labeled "Rapid Security Response" → mention as P1, applies without reboot in seconds via `softwareupdate -i --include-config-data <label>` (Minh's call to trigger)

---

## Phase 2: Supply Chain Security Sweep (non-disruptive)

**Goal:** Detect compromised packages already installed *before* any update happens. Runs every Sunday regardless of whether updates are pending. Findings here are P0 — surface immediately, do not roll into the digest.

### 2a) OSV scan installed packages on each reachable machine

For each of (Carnie, Peter Mac, Behemoth — skip unreachable), run the openclaw bundled-dep scan via OSV's batch API. Lockfile-based scanning (`osv-scanner scan source -L <lockfile>`) won't catch openclaw's `node_modules/.package-lock.json` (npm-internal format), so we use `npm ls --all --json` piped through the helper script.

Check `osv-scanner` is installed first; install via `brew install osv-scanner` (macOS) or fetch the Go binary (Linux). Carnie additionally scans `ehoy/requirements.txt` directly:
```bash
osv-scanner scan source -L /Users/minh/local/ehoy/requirements.txt
```

For each host, dump installed openclaw deps + batch-query OSV. Reference: the Mini Shai-Hulud false-positive on 2026-05-13 where `@mistralai/mistralai@2.2.1` flagged via MAL-2026-3432 (blanket SEMVER range) but was actually 1 patch version below the real compromise (2.2.2–2.2.4). The `versions` field of the OSV record narrows the actual hits — *don't trust the SEMVER range alone, always cross-check `database_specific.versions` or the `versions` field per affected package*.

**If any direct Shai-Hulud IOC packages match (`@opensearch-project/opensearch`, `@squawk/*`, `@tallyui/connector-*`, `@tanstack/*`) OR any OSV finding with severity MAL-* matches a version inside the affected `versions` list:** treat as P0. Post to #automations with the package, version, host, and the OSV.dev URL. Do NOT proceed to Phase 3. Page Minh for key-rotation triage.

### 2b) IOC file sweep (each host)

Quick filesystem check for known malicious filenames + recent egress to known C2:
```bash
find ~ /opt/homebrew/lib/node_modules -name "router_init.js" 2>/dev/null
find ~ /opt/homebrew/lib/node_modules \( -name "setup.mjs" -path "*/preinstall*" \) 2>/dev/null
# Egress check (best-effort — only catches stuff still in /tmp logs)
grep -rE "filev2\.getsession\.org|api\.masscan\.cloud|seed1\.getsession\.org|83\.142\.209\.194|git-tanstack\.com" /tmp 2>/dev/null | head
```
Also grep recent git history in ehoy + any other working repos for commits authored by `claude@users.noreply.github.com` — the Mini Shai-Hulud attacker spoofs that exact email (our legitimate Claude co-author commits use `noreply@anthropic.com`, not `users.noreply.github.com`).

### 2c) Baseline IOC list

The canonical, always-current list lives in OSV (`api.osv.dev`). Don't maintain a local copy — the batch query in 2a is the source of truth. Static known names to cross-grep (only as cheap pre-filter before the full OSV query):
- npm: `@tanstack/*`, `@opensearch-project/opensearch`, `@squawk/{mcp,weather,flightplan}`, `@tallyui/connector-{medusa,vendure}`, `@mistralai/mistralai@2.2.2–2.2.4`
- pypi: `guardrails-ai@0.10.1`, `mistralai@2.4.6`
- C2 domains: `filev2.getsession.org`, `api.masscan.cloud`, `seed1.getsession.org`, `git-tanstack.com`
- C2 IP: `83.142.209.194`
- Attacker email: `claude@users.noreply.github.com`

---

## Phase 3: Update Proposal Digest (no install action)

> 🛑 **PHASE 3 IS READ-ONLY.** No installs, no `brew upgrade`, no `npm update`, no `openclaw plugins install`, no `uv pip install`. If you find yourself about to run a mutation command in this phase, you have misunderstood the cron — re-read the top-of-file rule.

**Goal:** Enumerate what *could* be updated across surfaces, fetch enough context (current → target, changelog, IOC scan of the target version) for a single Slack message, **tag <@U08HLS86GJK>, then stop and wait for explicit approval**. Install nothing in this phase.

### 3a) Gather candidates per surface

For each surface, record current installed version and latest available, on each reachable machine:

| Surface | Current detection | Latest detection |
|---------|-------------------|------------------|
| Homebrew | `brew outdated --json=v2` | (same — output includes `current_version` + `installed_versions`) |
| OpenClaw global | `openclaw --version` | `npm view openclaw version` |
| npm globals (claude-code, mcporter, codex) | `npm ls -g --depth=0 --json` | `npm view <pkg> version` |
| ClawHub skills | `cat ~/.openclaw/workspace/skills/<skill>/.clawhub/manifest.json` (installed version) | `openclaw skills info <skill>` (latest) |
| Honcho plugin | `cat ~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/package.json` | `npm view @honcho-ai/openclaw-honcho version` |
| Python (Carnie) | `uv pip list --outdated --format=json` | (same) |

### 3b) For each pending openclaw / npm global / honcho update: fetch transitive dep diff

```bash
npm view openclaw@latest dependencies --json > /tmp/openclaw-latest-deps.json
# Compare against currently-installed direct deps
python3 -c "import json; cur=json.load(open('/opt/homebrew/lib/node_modules/openclaw/package.json'))['dependencies']; new=json.load(open('/tmp/openclaw-latest-deps.json')); added={k:v for k,v in new.items() if k not in cur}; bumped={k:(cur[k],v) for k,v in new.items() if k in cur and cur[k]!=v}; removed={k:v for k,v in cur.items() if k not in new}; print(json.dumps({'added':added,'bumped':bumped,'removed':removed},indent=2))"
```

Run OSV batch query against the *target* version's full transitive tree (best-effort — pulls the package's published lockfile if available, else queries OSV per-direct-dep). If any finding lands in the proposed update, mark it `⚠️ IOC` in the digest line.

### 3c) Post the digest to #automations, tag Minh, and stop

The digest message **must explicitly tag** Minh (`<@U08HLS86GJK>`) so the proposal generates a notification. Do not skip the tag because "he'll see it in the channel anyway" — the explicit ping is the contract.

Format (Slack mrkdwn, one message, with action buttons):

```
📦 *Weekly Update Proposal — <DATE>*

<@U08HLS86GJK> — Phase 4 will NOT run without your reply. Please approve or skip per surface.

Security sweep: <CLEAN ✅ / N findings ⚠️>

*Pending updates (none of these have been applied):*
• `openclaw`: 2026.5.7 → 2026.5.X (Carnie + Behemoth) — 58 bundled deps: +X added, ~Y bumped — OSV: clean ✅ / N flagged ⚠️
• `brew`: N outdated (tailscale, gh, ripgrep, ...)
• `@anthropic-ai/claude-code`: A.B.C → A.B.D (Carnie)
• `mcporter`: ...
• `ClawHub skills`: N skills outdated (skill-creator, peekaboo, ...)
• `honcho plugin`: ...
• `python/uv (Carnie)`: oura-ring P.Q → P.R

Reply `approve all`, `approve <surface>` (one or many), or `skip` to dismiss. Or react ✅ for full approval / ❌ to skip everything. *No reply = no install.*
```

Also surface via `[[slack_buttons: Approve all:approve_all, Approve openclaw:approve_openclaw, Approve brew:approve_brew, Skip all:skip_all]]` for fast-tap approval on common cases.

🛑 **Stop here.** Do not proceed to Phase 4 in this cron run under any circumstance. The approval reply arrives as a new event later; Phase 4 runs as a follow-up cron triggered by the approval, OR is picked up by the next scheduled Claudesday if approval lapsed. *If 7 days pass without approval, re-propose. Do not assume silence implies approval. Do not apply a subset "just to make progress". Do not retry without re-proposing.*

---

## Phase 4: Apply Approved Updates (triggered by approval reply)

> 🛑 **PRE-FLIGHT CHECK — answer YES to all before running any install:**
> 1. Is there a Phase 3 proposal message from this Claudesday run in #automations? *(no? → stop, re-propose)*
> 2. Has Minh (<@U08HLS86GJK>) replied to that message with `approve <surface>`, `approve all`, ✅, or tapped a Slack approval button? *(no? → stop, wait)*
> 3. Is the surface you are about to install explicitly listed in the approval? *(no? → stop, only do what was approved)*
> 4. Did the approval arrive within the last 7 days? *(no? → stop, re-propose)*
>
> If any answer is no, do not run any install command. Post a clarifying message in #automations and wait.
>
> Approval from a *previous* Claudesday does not authorize a *new* Claudesday's installs. Approvals do not cascade across runs.

Only run when a human has explicitly approved specific surfaces this run. Each approved surface:

1. *Record rollback handle before installing.* For npm: `npm view <pkg>@<current> version` saved. For brew: `brew list --versions <pkg>` saved. For ClawHub: previous version from `.clawhub/manifest.json`.
2. Apply the install. Don't batch unrelated approvals into one install command — install per-surface so a failure in one doesn't block others.
3. Verify post-install: re-run version check, restart any services that touched it (`openclaw gateway restart` if openclaw or honcho updated).
4. *Re-run OSV scan against the post-install state* — confirm the target is clean. If OSV finds something on the just-installed version (very rare race condition), immediately roll back via the recorded handle and alert.

### Surface-specific apply commands

```bash
# Homebrew
brew update && brew upgrade && brew cleanup --prune=0

# OpenClaw (Carnie + Peter — run sequentially, verify each before next)
npm install -g openclaw@<approved-version>
openclaw --version  # confirm
openclaw gateway restart

# npm globals (per-package, only if approved)
npm update -g @anthropic-ai/claude-code
npm update -g mcporter
npm update -g @anthropic-ai/codex

# ClawHub skills (sequential with 5s sleep, 45s cooldown on 429 — same as before)
failed_skills=()
for skill in $(ls -d ~/.openclaw/workspace/skills/*/.clawhub 2>/dev/null | sed 's|/.clawhub||' | xargs -I{} basename {}); do
  result=$(openclaw skills update "$skill" 2>&1)
  echo "$result"
  if echo "$result" | grep -q "429"; then failed_skills+=("$skill"); fi
  sleep 5
done
if [ ${#failed_skills[@]} -gt 0 ]; then
  sleep 45
  for skill in "${failed_skills[@]}"; do openclaw skills update "$skill"; sleep 5; done
fi

# Honcho plugin (post-install: re-check the reasoning-level patch — see custom-scripts-and-crons.md)
openclaw plugins install @honcho-ai/openclaw-honcho

# Python (Carnie only)
uv pip install --upgrade oura-ring
```

Run the ClawHub block on each machine sequentially (finish Carnie before Peter) to avoid cross-machine 429 cascades against ClawHub.

---

## Phase 5: Verification (post-apply)

### 5a) Verify Key Services (Carnie only)

- OpenClaw: `openclaw status`
- Home Assistant: `curl -s http://localhost:8123/api/` → should return "API running"
- Tailscale: `tailscale status`

### 5b) Final RAM + Disk Report

Report RAM and disk for both machines. Compare against Phase 1 baseline if notable change.

---

## Phase 6: Post Results to #automations (C0ACD2BU01X)

Summary format:
- Daemons killed (count per machine)
- Caches cleared (size)
- Chrome extensions: blocked ✅/re-applied ⚠️
- **macOS updates pending**: per machine, list (or "none ✅"); flag any RSR as P1
- **Security sweep**: clean ✅ / N findings ⚠️ (with package + advisory if any)
- **Update proposal**: posted ⏳ / approved + applied ✅ / skipped
- OpenClaw version on each machine (match check, if applied)
- Homebrew packages upgraded (count + notable, if applied)
- npm globals updated (versions, if applied)
- ClawHub skills updated / any errors (if applied)
- Honcho plugin version + patch status (if applied)
- Services: OpenClaw/HA/Tailscale status
- RAM: Carnie X GB / Peter X GB (delta from baseline if notable)
- Disk: Carnie X free / Peter X free
- Issues: (any)
