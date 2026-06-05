# Weekly Claudesday — Update & Maintenance

> Full weekly maintenance cycle: cleanup first, then environment updates, then verification.
> Ordered least-to-most disruptive so safe ops always complete even if updates fail.
>
> **Schedule:** `0 10 * * 0` (Sunday 10:00 AM) — America/Los_Angeles
> **Delivery:** #automations (C0ACD2BU01X)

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

---

## Phase 2: Environment Updates (potentially disruptive)

Run on all reachable machines. If any step fails, continue to the next — don't abort the whole phase.

### 2a) Homebrew

```bash
brew update && brew upgrade
brew cleanup --prune=0
```
Report: packages upgraded, any failures.

### 2b) OpenClaw

```bash
npm install -g openclaw@latest
openclaw --version
openclaw gateway restart
```
Verify all machines end up on the same version.

### 2c) npm Globals

Update these global packages if installed:
```bash
npm update -g @anthropic-ai/claude-code 2>/dev/null
npm update -g mcporter 2>/dev/null
npm update -g @anthropic-ai/codex 2>/dev/null
```
Skip any that aren't installed on a given machine. Report versions.

### 2d) ClawHub Skills

**Do NOT use `openclaw skills update --all`** — it fires all downloads concurrently and hits ClawHub's rate limit (429) on anything past ~12 skills.

Instead, update skills sequentially with a 5s sleep between each. Retry any 429 failures after a 45s cooldown:
```bash
failed_skills=()
for skill in $(ls -d ~/.openclaw/workspace/skills/*/.clawhub 2>/dev/null | sed 's|/.clawhub||' | xargs -I{} basename {}); do
  echo "Updating $skill..."
  result=$(openclaw skills update "$skill" 2>&1)
  echo "$result"
  if echo "$result" | grep -q "429"; then
    failed_skills+=("$skill")
  fi
  sleep 5
done

# Retry 429 failures after cooldown
if [ ${#failed_skills[@]} -gt 0 ]; then
  echo "Retrying ${#failed_skills[@]} skills after 45s cooldown..."
  sleep 45
  for skill in "${failed_skills[@]}"; do
    echo "Retry: $skill"
    openclaw skills update "$skill" 2>&1
    sleep 5
  done
fi
```

Run on each machine *sequentially* (finish Carnie before starting Peter) to avoid cross-machine 429 cascades.

### 2e) Honcho Plugin

```bash
openclaw plugins install @honcho-ai/openclaw-honcho
```

**⚠️ Post-install:** Check if the reasoning level patch is still intact. See `architecture/custom-scripts-and-crons.md` § Honcho Plugin & Patches. Re-apply if overwritten.

### 2f) Python Packages (Carnie only)

```bash
uv pip install --upgrade oura-ring 2>/dev/null
```

---

## Phase 3: Verification (post-update)

### 3a) Verify Key Services (Carnie only)

- OpenClaw: `openclaw status`
- Home Assistant: `curl -s http://localhost:8123/api/` → should return "API running"
- Tailscale: `tailscale status`

### 3b) Final RAM + Disk Report

Report RAM and disk for both machines. Compare against Phase 1 baseline if notable change.

---

## Phase 4: Post Results to #automations (C0ACD2BU01X)

Summary format:
- Daemons killed (count per machine)
- Caches cleared (size)
- Chrome extensions: blocked ✅/re-applied ⚠️
- OpenClaw version on each machine (match check)
- Homebrew packages upgraded (count + notable)
- npm globals updated (versions)
- ClawHub skills updated / any errors
- Honcho plugin version + patch status
- Services: OpenClaw/HA/Tailscale status
- RAM: Carnie X GB / Peter X GB (delta from baseline if notable)
- Disk: Carnie X free / Peter X free
- Issues: (any)
