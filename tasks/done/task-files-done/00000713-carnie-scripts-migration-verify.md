# Task #00000713: Verify Carnie script migration to ehoy repo

*Created:* 2026-06-01  
*Assigned-to:* carnie  
*Status:* done
*Done:* 2026-06-01

## Context

On 2026-06-01, 4 scripts were migrated out of `~/local/bin/` and `~/homeassistant/` into the ehoy repo at `~/local/ehoy/scripts/carnie/`. The LaunchAgent plists were updated and reloaded via SCP + PlistBuddy from Behemoth (not via git pull, since keychain auth isn't available over SSH). The scripts were SCP'd directly so plists point to the right place, but the ehoy repo on Carnie is behind — it needs a pull to be canonical.

**What moved:**

| Old path | New path |
|---|---|
| `~/local/bin/carnie-hourly-data-sync.sh` | `~/local/ehoy/scripts/carnie/carnie-hourly-data-sync.sh` |
| `~/local/bin/ha-daily-backup.sh` | `~/local/ehoy/scripts/carnie/ha-daily-backup.sh` |
| `~/local/bin/ha-location-archive.sh` | `~/local/ehoy/scripts/carnie/ha-location-archive.sh` |
| `~/homeassistant/location-webhook.py` | `~/local/ehoy/scripts/carnie/ha-location-webhook.py` |

Also: `~/local/bin/1p-scope-probe.py` was archived to `ehoy-data/raw/misc/` — nothing to verify there, just noting it.

## Prompt

**Read `.claude/CLAUDE.md` first.**

You are verifying that the script migration landed correctly and all 4 crons are functional. Work through phases in order.

---

### Phase 1: Git pull

```bash
cd ~/local/ehoy && git pull
```

Expected: fast-forward to at least commit `c7674fa` (CLAUDE.md scripts/ note). If it errors on credentials, see note at bottom.

**Do not proceed to Phase 2 until `git log --oneline -3` shows the migration commits.**

---

### Phase 2: Verify scripts exist and are executable

```bash
ls -la ~/local/ehoy/scripts/carnie/
```

Expected: 4 files present and executable (`-rwx------` or similar):
- `carnie-hourly-data-sync.sh`
- `ha-daily-backup.sh`
- `ha-location-archive.sh`
- `ha-location-webhook.py`

If any are not executable: `chmod +x ~/local/ehoy/scripts/carnie/*.sh`

---

### Phase 3: Verify LaunchAgent plists point to new paths

```bash
for label in ha-daily-backup ha-location-archive hourly-data-sync ha-location-webhook; do
  path=$(/usr/libexec/PlistBuddy -c "Print :ProgramArguments:1" ~/Library/LaunchAgents/com.carnie.${label}.plist)
  echo "$label → $path"
done
```

Expected output:
```
ha-daily-backup → /Users/minh/local/ehoy/scripts/carnie/ha-daily-backup.sh
ha-location-archive → /Users/minh/local/ehoy/scripts/carnie/ha-location-archive.sh
hourly-data-sync → /Users/minh/local/ehoy/scripts/carnie/carnie-hourly-data-sync.sh
ha-location-webhook → /Users/minh/local/ehoy/scripts/carnie/ha-location-webhook.py
```

If any still point to `~/local/bin/` or `~/homeassistant/`: update with PlistBuddy, unload + reload the plist.

---

### Phase 4: Verify LaunchAgents are loaded

```bash
launchctl list | grep com.carnie
```

Expected: all 4 present. `ha-location-webhook` should have a live PID (it's KeepAlive). The 3 scheduled ones will show `-` PID between runs — that's fine.

---

### Phase 5: Smoke test the webhook

```bash
curl -s http://localhost:18080/health
```

Expected: `{"status":"healthy","port":18080}`

If not running, reload: `launchctl unload ~/Library/LaunchAgents/com.carnie.ha-location-webhook.plist && launchctl load ~/Library/LaunchAgents/com.carnie.ha-location-webhook.plist`

---

### Phase 6: Wait for and verify the next hourly-data-sync run

The cron fires at :15 every hour. Either wait for the next :15, or trigger manually:

```bash
/bin/bash ~/local/ehoy/scripts/carnie/carnie-hourly-data-sync.sh
```

Check the log:

```bash
tail -20 ~/local/log/carnie-hourly-data-sync.log
```

Expected: ends with either `ok: committed + pushed (N files)` or `no changes` — either is fine. A `WARN pull failed` or `ERR` line is not fine.

---

### Phase 7: Clean up dead copies

Once all phases above pass, delete the old files that are no longer used:

```bash
rm ~/local/bin/carnie-hourly-data-sync.sh \
   ~/local/bin/ha-daily-backup.sh \
   ~/local/bin/ha-location-archive.sh \
   ~/homeassistant/location-webhook.py
```

Confirm `~/local/bin/` now only contains: `1p-scope-probe.py` (already archived but original may still be there — fine to leave or delete), `slack/` (keep), `bird` is in `~/bin/` not here.

---

### Phase 8: Also — OpenClaw gateway is down

`launchctl list | grep ai.openclaw.gateway` shows `- 1` (exited with error, not running). This is a separate issue but noticed during the migration work. Check the gateway log and restart if possible.

---

## Verification

- [ ] `git log --oneline ~/local/ehoy | head -5` includes commit `c7674fa` or later
- [ ] `ls ~/local/ehoy/scripts/carnie/` shows all 4 files
- [ ] All 4 plist paths verified pointing to `~/local/ehoy/scripts/carnie/`
- [ ] `curl -s http://localhost:18080/health` returns `{"status":"healthy"...}`
- [ ] `tail ~/local/log/carnie-hourly-data-sync.log` shows a clean run (no ERR)
- [ ] Dead copies in `~/local/bin/` and `~/homeassistant/location-webhook.py` deleted

## Completion

When all verification checks pass: **auto-mark this task done** — update status to `done` in `tasks/todo.csv`, move to `tasks/done/todo-done.csv` with `done-session: 2026-06-01` and a brief `done-notes`.

## Note on git pull credentials

If `git pull` in `~/local/ehoy` fails (keychain not available), the scripts are already SCP'd and working — the plists are already correct. The pull is mainly to make the repo state canonical. Try:
- `gh auth status` — if token is valid, pull should work
- If `gh` token is expired: `gh auth login` to re-authenticate
- The scripts themselves are already in place regardless

## Progress

**2026-06-01 07:45 SGT — verified, all phases green.**

- Phase 1 (git pull): had to clean up first — Behemoth's SCP had dropped untracked copies of all 4 scripts into `scripts/carnie/` matching the incoming commit exactly (sha256-verified), plus a stash conflict on `tasks/todo.csv` from a parallel SkillOpt #713 entry. Removed the untracked dupes, stashed local edits, pulled to `5705ba8`, popped stash, resolved todo.csv conflict by renumbering the SkillOpt task #713 → **#716** so the carnie-migration #713 stays canonical. `chmod +x` re-applied (pull writes 0600).
- Phase 2: all 4 files present + executable.
- Phase 3: all 4 plists already point to `~/local/ehoy/scripts/carnie/` (Behemoth's PlistBuddy update landed cleanly).
- Phase 4: all 4 LaunchAgents loaded; `com.carnie.ha-location-webhook` PID 59671 live.
- Phase 5: `curl localhost:18080/health` → `{"status":"healthy","port":18080}`.
- Phase 6: manual `/bin/bash scripts/carnie/carnie-hourly-data-sync.sh` → `no changes` (clean). Recent log shows earlier `WARN pull failed (rebase conflict?)` recoveries on 17/18/19:15 SGT — caused by exactly the same kind of unstaged-edits state I just cleaned up; the script's `--no-rebase merge` fallback caught them. 21:15 onwards back to clean `no changes`.
- Phase 7: `~/local/bin/{carnie-hourly-data-sync,ha-daily-backup,ha-location-archive}.sh` and `~/homeassistant/location-webhook.py` all sha256-verified identical to ehoy copies, then `trash`ed (recoverable). `1p-scope-probe.py` left in `~/local/bin/` (already archived to ehoy-data).
- Phase 8: gateway is actually fine — `launchctl print` shows `state = running`, PID 62246, `last exit code = (never exited)`. The `- 1` in `launchctl list` Minh saw must have been a transient or a different snapshot. Not down.

Todo.csv #716 also folded into the existing Jun 13 reminder cron `b6e49fce` per its own notes — no separate scheduling needed.
