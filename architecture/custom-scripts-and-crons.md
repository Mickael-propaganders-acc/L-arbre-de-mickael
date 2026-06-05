# Custom Scripts, Crons & Non-Default Configurations

*Last verified: 2026-05-17*

Central registry of everything custom in the ehoy ecosystem. When creating a new custom script, cron, LaunchAgent, or non-default configuration: document it here with name, location, purpose, dependencies, and risk notes.

**Why this exists:** An agent with zero context should be able to read this one file and know every non-default script, service, config, and cron we maintain. Cross-referenced from other architecture docs via `[CUSTOM]` tags.

---

## Operating principle: sanity-check before and after touching a script

When you create, modify, or move any script or cron listed here, run a brief sanity check before declaring done. Three steps:

1. **Look at the intended / stated function of the script.** What is it actually supposed to do? Read the entry in this file and the script's own header comment. Don't trust the filename alone; some scripts evolved beyond their original purpose.

2. **If making changes, look at the previous data formats / filepaths.** What did the script *previously* output? Same columns, same filepath, same row counts, same cadence? Surface differences explicitly. Schema changes are fine when intentional and documented; silent schema drift is the failure mode we keep getting bitten by (knowledgeC schema change 2026-05-23, Oura end_date inclusive-vs-exclusive bug, HA recorder 10-day default).

3. **See if the script still works AND makes sense given our data philosophy.** Run it. Inspect the output. Cross-check against the philosophy:
   - *Err on more vs less.* If the new version captures less data than the old, that's usually a regression even if it's "cleaner."
   - *Raw preferred over processed.* Don't filter at collection time things that could be filtered at query time.
   - *Comprehensive over targeted.* A script that captures the full export, even noisy bits, beats one that pre-trims to "what we think we'll need."
   - *Don't lose what can't be recreated.* knowledgeC.db is a 30-day rolling window. Oura is cloud-side and could be retired. Anything sourced from these is one-shot.

**The bar:** when you finish, the script's output should be *not net-broken* compared to what it was producing before. If the format genuinely needed to change, the *.md* entry below gets updated in the same commit so the spec doesn't drift from the implementation.

**Encourage sanity-checking + flag the gaps.** Don't aim for full automated verification — that's a maintenance surface that becomes its own problem. The point is a habit: skim the function, skim the prior output, run it once, eyeball the result. If something looks off, flag it explicitly in chat or in a task rather than passively letting it drift. Variance is fine, occasional surfacing of undeclared gaps is *valuable*.

The operating cost of this is ~2 minutes per script touched. The cost of not doing it is the silent-data-breaks-for-6-weeks failure mode that audit #694 was created to catch retroactively.

---

## Table of Contents

1. [Active Scripts](#active-scripts)
2. [LaunchAgents & Services](#launchagents--services)
3. [Cron Prompts (OpenClaw)](#cron-prompts-openclaw)
4. [OS-Level Configurations](#os-level-configurations)
5. [GitHub Auth Stack](#github-auth-stack)
6. [1Password Integration](#1password-integration)
7. [Honcho Plugin & Patches](#honcho-plugin--patches)
8. [Bin Utilities](#bin-utilities)
9. [Archived](#archived)

---

## Active Scripts

All scripts live in `ehoy/scripts/`. Dependencies noted per-script.

### `daily-usage-export.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/daily-usage-export.sh` |
| **Purpose** | Exports yesterday's app usage (knowledgeC.db) + Chrome browsing history to `ehoy-data/raw/` |
| **Data sources** | knowledgeC.db `/app/usage` (app focus timeline), `/display/isBacklit` (screen on/off), Chrome History SQLite |
| **Output** | `~/local/ehoy-data/raw/{app-usage,screen-state,google-chrome}/daily/` |
| **Schedule** | Midnight daily via launchd (`com.ehoy.daily-usage-export`) |
| **Dependencies** | `knowledgec-export` Swift binary (Full Disk Access required), Chrome installed |
| **Risk** | If macOS upgrades knowledgeC.db schema, the Swift binary may break. Chrome DB lock contention if Chrome is writing. |
| **Created** | 2026-03-14 (task #403) |
| **Last verified** | 2026-05-23 |
| **Schema** | `app-usage/daily/*.csv` columns: `focus_start, focus_end, duration_seconds, app_bundle_id, event_type`. `screen-state/daily/*.csv` columns: `start_time, end_time, duration_seconds, stream, value`. Pre-2026-04-22 files use the legacy 3-column schema (`focus_start, app_bundle_id, event_type`) — knowledgeC.db only retains ~30 days so older days could not be reprocessed. See `knowledgec-export.swift` notes for the schema-change rationale. |
| **launchd PATH** | 2026-05-23: added `EnvironmentVariables.PATH=/opt/homebrew/bin:/usr/local/bin:/usr/bin:/bin:/usr/sbin:/sbin` to `com.ehoy.daily-usage-export.plist`, `com.ehoy.hourly-usage-export.plist`, and `com.ehoy.knowledgeC-monthly-archive.plist`. Without this, `git lfs` (and other Homebrew tools) silently fail under launchd's default minimal PATH — the `git lfs filter-process` step gets `command not found` and any LFS-tracked push errors. Confirm with `/usr/libexec/PlistBuddy -c "Print :EnvironmentVariables" ~/Library/LaunchAgents/<label>.plist`. If you add any new ehoy launchd job that touches git-LFS, Homebrew CLIs, or `xz`/`tar`, copy this PATH stanza. |

### `hourly-usage-export.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/hourly-usage-export.sh` |
| **Purpose** | Incremental export of today's Chrome history + app usage (overwrites daily file with current-day data so far) |
| **Output** | `~/local/ehoy-data/raw/{google-chrome,app-usage,screen-state}/daily/` |
| **Schedule** | Every hour at :55 via launchd (`com.ehoy.hourly-usage-export`) |
| **Dependencies** | Same as daily-usage-export.sh |
| **Risk** | Same as daily-usage-export.sh. Overwrites daily file — no append-only guarantees. |
| **Created** | 2026-03-31 (ehoy-autonomy-and-understanding) |
| **Last verified** | 2026-04-03 |

### `knowledgec-export` / `knowledgec-export.swift`

| Field | Value |
|-------|-------|
| **Location** | `scripts/knowledgec-export` (compiled binary), `scripts/knowledgec-export.swift` (source) |
| **Purpose** | Swift binary with two modes: (1) `knowledgec-export <date> <app-dir> <screen-dir>` extracts day-bounded CSVs from `knowledgeC.db`; (2) `knowledgec-export --snapshot <out-path>` does an online sqlite backup of the full DB (used by daily-usage-export for durable retention beyond Apple's ~30 day rolling window). |
| **Dependencies** | **Full Disk Access** granted to the compiled binary in System Settings → Privacy → Full Disk Access |
| **Risk** | If Node.js is upgraded via Homebrew, new binary path may need re-granting FDA. macOS version upgrades may change knowledgeC.db schema. |
| **Created** | 2026-03-29 (replaced raw sqlite3 approach which couldn't access knowledgeC.db without FDA) |
| **Last verified** | 2026-05-23 |
| **Schema change 2026-05-23** | Switched output from `ZCREATIONDATE` (single-timestamp event log) to `ZSTARTDATE`/`ZENDDATE` (session windows). Added `focus_end` and `duration_seconds` columns to `app-usage` CSVs, and `start_time`/`end_time`/`duration_seconds` columns to `screen-state` CSVs. Previously consumers had to infer durations from gaps between consecutive `focus_start` events, which silently miscounted whenever the screen went off or app stayed focused past the next event. Reproducing the symptom: parse a pre-2026-04-22 app-usage CSV and try to compute Slack-as-%-of-screen-time — answers swing depending on whether you treat the final session of the day as 0s, 60s, or until midnight. Backfilled all Apr 22 → May 23 files; older files retain the legacy 3-column schema (knowledgeC.db only retains ~30 days). Binary path unchanged so FDA grant carried over; `knowledgec-export.bak` kept alongside the rebuilt binary as a one-version rollback. |

#### Gotchas for analysing `app-usage/daily/*.csv`

*Read this before computing anything from these files.* These are the failure modes that have already been hit at least once; future you / future agent should not repeat them.

1. **Always filter `event_type='focus'`.** The CSVs contain both `/app/usage` rows (real focus sessions, `event_type=focus`, non-zero `duration_seconds`) and `/app/intents` rows (point events like "Messages received an iMessage", `event_type=intent`, `duration_seconds=0` in the new schema). If you `GROUP BY app_bundle_id` without filtering, **Messages dominates the row count** even on days where you never opened Messages.app, because every inbound iMessage logs an intent. This is the bug that produced an impossible "Messages = top app" answer on 2026-04-03 and again 2026-05-23. Filter, every time.
2. **Legacy 3-column schema (pre-2026-04-22) has no `duration_seconds`.** The columns are `focus_start, app_bundle_id, event_type` only. To recover durations you must gap-infer (subtract consecutive `focus_start` timestamps). This silently over-attributes time to whatever app was foregrounded when the screen went off / you walked away — *and the magnitude of the error depends entirely on how idle the day was*. **Don't trust legacy percentages without a screen-state cross-check.** Forensics on two days that exist in both schemas:
   - *Apr 22 (active day, few idle periods):* gap inference put Slack at 21.5% vs true 23.7% — only **2pp drift**. Total focus inflated ~22%, Chrome ~27%.
   - *May 22 (heavy idle / sleep periods):* gap inference put Slack at **38.6% vs true 60.0%** — a **21pp drift**. Finder showed up as the day's apparent top app (35,233s phantom focus) because it happened to be foregrounded when the screen went off multiple times. Slack itself was inflated +43%, Chrome +15%.
   - *Why the spread:* gap inference attributes the whole "between events" interval to the last-focused app. Active days have small gaps (real session boundaries). Idle/sleep-heavy days have huge gaps (you walked away with Finder/Slack/Chrome foregrounded). Error scales with idle time, not linearly with day length — a single 4-hour AFK session can dominate a day's totals.
   - *Honest guidance for legacy data:*
     - **Ordinal rankings are usually safe** ("top 5 apps") — surviving even on idle days, modulo Finder/lock-screen artifacts showing up as phantom top apps.
     - **Absolute durations are not safe** — inflation 10-50% depending on idle behavior; can't tell which without cross-checking.
     - **Percentages are not safe either** unless you've verified the day was active. The May 22 case shows you can be off by 20pp without warning.
     - **Row counts (`COUNT(*) WHERE event_type='focus'`) are surprisingly robust** as a duration-free fallback — each focus event ≈ one cmd-tab/launch, so more events generally means more real time. Not perfectly proportional to duration but resistant to the idle-padding bug.
     - **The rescue method:** cross-reference `screen-state/daily/*-screen.csv` (which is in every file, both schemas). Use `/display/isBacklit value=1` intervals as the screen-on mask, then clamp each inferred focus duration to fall within screen-on time only. This recovers most of the accuracy by killing the walked-away-with-X-focused padding.
3. **Sessions that cross midnight bill to their start day.** The Swift binary filters by `date(ZSTARTDATE)`, not `date(ZCREATIONDATE)`. So a focus session that starts at 23:58 and ends at 00:15 appears entirely in the start day's CSV, not split. Don't double-count by also reading the next day's file and summing.
4. **"Focus time" is not "screen-on time".** They diverge whenever the screen is on but no app has keyboard focus (Finder desktop, login window, full-screen video apps that suppress focus events). Use `screen-state/daily/*-screen.csv` filtered to `stream='/display/isBacklit', value='1'` for the actual screen-on denominator if you care about that.
5. **This Mac only.** `knowledgeC.db` is per-device. iPhone Slack usage is NOT in here. If you want phone time, that's a separate Screen Time API problem.

##### Worked example: why the naive query lies

This is what tripped Carnie twice. Apr 21 legacy CSV (`raw/app-usage/daily/2026-04-21-apps.csv`) — first 9 rows:

```csv
focus_start,app_bundle_id,event_type
"2026-04-21 00:01:58","com.tinyspeck.slackmacgap","focus"
"2026-04-21 00:03:44","com.google.Chrome","focus"
"2026-04-21 00:05:28","Messages","intent"
"2026-04-21 00:07:35","com.tinyspeck.slackmacgap","focus"
"2026-04-21 00:08:06","com.google.Chrome","focus"
"2026-04-21 00:08:46","Messages","intent"
"2026-04-21 00:09:06","com.tinyspeck.slackmacgap","focus"
"2026-04-21 00:09:09","Messages","intent"
"2026-04-21 00:09:36","com.google.Chrome","focus"
```

Notice: `Messages` rows are all `intent` type. They fire whenever an iMessage is sent/received — you never actually opened Messages.app. Bundle ID is even logged as the bare string `"Messages"` instead of a real bundle id, which is your cue.

*Naive query* (`GROUP BY app, no filter`) on the full day:

| app | count |
|---|---|
| Messages | 225 |
| com.google.Chrome | 193 |
| com.tinyspeck.slackmacgap | 169 |
| com.todesktop.230313mzl4w4u92 | 13 |

→ conclusion: "Messages is the top app." Wrong. You never opened it.

*Correct query* (`WHERE event_type='focus'`):

| app | count |
|---|---|
| com.google.Chrome | 193 |
| com.tinyspeck.slackmacgap | 169 |
| com.todesktop.230313mzl4w4u92 | 13 |
| com.apple.finder | 12 |

→ conclusion: "Chrome and Slack dominate, in that order." Correct.

*Smell test for any future agent:* if `Messages`, `Mail`, `Calendar`, or any name that looks like a bare app name (not a reverse-DNS `com.foo.bar` bundle id) is in your top results — you forgot the filter. Real focus rows always have a proper bundle id; the intent stream uses display names.

##### Worked example: gap inference on legacy schema

Using the same 9 rows above (legacy, no `duration_seconds` column). To get durations, subtract consecutive `focus_start` timestamps:

| app | duration inferred |
|---|---|
| Slack | 00:03:44 − 00:01:58 = 106s |
| Chrome | 00:05:28 − 00:03:44 = 104s |
| Messages (intent) | 00:07:35 − 00:05:28 = 127s ← **bogus** |
| Slack | 00:08:06 − 00:07:35 = 31s |
| ... | |

The "127s on Messages" line is the classic failure: intents are point-in-time, so the gap belongs to *whatever app was actually focused during those 127 seconds* (probably still Slack or Chrome) — you just can't tell from this CSV alone. So even before worrying about screen-off padding, you must drop intent rows entirely before gap-inferring. Easier rule: filter intents out *first*, then gap-infer between only the focus rows.

Apr 22 (new schema) for comparison — first 3 focus rows of the same kind of busy minute:

```csv
focus_start,focus_end,duration_seconds,app_bundle_id,event_type
"2026-04-22 00:59:36","2026-04-22 01:00:36","60","com.google.Chrome","focus"
"2026-04-22 01:00:36","2026-04-22 01:00:37","1","com.1password.1password","focus"
"2026-04-22 01:00:42","2026-04-22 01:16:36","954","com.google.Chrome","focus"
```

Note the 5-second gap between `01:00:37` and `01:00:42` — in the new schema this is *legitimately untracked* (probably a transient app like a Spotlight popover that knowledgeC didn't log). In the legacy schema, gap inference would attribute those 5s to 1Password. Small but illustrative of the pad-the-last-app failure mode.

*If you find yourself writing the same parsing/filtering logic for the Nth time*, promote it to `ehoy/scripts/analyze-app-usage.py` (or similar) so the gotchas live in code, not just docs.

### `knowledgeC-monthly-archive.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/knowledgeC-monthly-archive.sh` |
| **Purpose** | Bundles the previous month's daily knowledgeC snapshots into one `.tar.xz` under `ehoy-data/raw/knowledgeC-snapshots/monthly/` (LFS-tracked), commits + pushes, then prunes local dailies older than 60 days. |
| **Why monthly + LFS** | Daily snapshots are ~3-4 MB each compressed (~100 MB/month). Committing them daily would mean ~30 LFS objects/month per device and a noisy `git log raw/knowledgeC-snapshots/`. Monthly bundling collapses that into one LFS object per month while keeping a rolling 60-day local window for fast grep/forensics. |
| **Data flow** | (1) `daily-usage-export.sh` writes `daily/$DATE.db.xz` (gitignored, local-only). (2) On the 1st of each month at 03:00 this script tars + pushes `monthly/knowledgeC-$YYYY-MM.tar.xz`. (3) Prunes daily files >60 days old. |
| **Schedule** | 03:00 on the 1st of every month via launchd (`com.ehoy.knowledgeC-monthly-archive`). `launchd` catches up missed runs on next wake — sleep is fine, off-for-the-whole-month is the only failure mode. |
| **Dependencies** | `daily-usage-export.sh` writing snapshots, `tar`, `xz`, git-LFS, `OP_SERVICE_ACCOUNT_TOKEN` already in environment for the auto-push. |
| **Risk** | If LFS quota is hit, push fails and the archive sits in the local repo until quota resets — no data loss, but pruning continues so the local 60d window could lose months that never made it to remote. Mitigation: check `git lfs ls-files` quota usage monthly. |
| **Created** | 2026-05-23 |
| **Last verified** | 2026-05-23 |

### `luma/scrape-guests.sh` + `luma/lookup-event.sh`

Canonical docs: [`architecture/luma.md`](luma.md). Registry row below.

| Field | Value |
|-------|-------|
| **Location** | `scripts/luma/` (`scrape-guests.sh`, `lookup-event.sh`, `_cdp-fetch.js`, `README.md`) |
| **Purpose** | Pull Luma event guest lists via the **undocumented** `api.luma.com/event/get-guest-list` endpoint, using a logged-in browser session over CDP. Raw output → `ehoy-data/raw/luma/<event-slug>/`. |
| **Gotcha** | `api.lu.ma/event/get-guest-list` returns **401 even when logged in** — wrong cookie domain. Must use `api.luma.com`. The per-guest `?pk=g-...` invite token in confirmation emails does NOT unlock the API; you need a real session. Only profiled guests are returned (matches the on-page "X Going" popup). |
| **Auth** | Re-uses the openclaw browser profile's persistent cookies (`~/.openclaw/browser/openclaw/user-data`). Log into Luma once in that profile → API works forever until cookie expires. |
| **Usage** | `scrape-guests.sh [--node NODE] [--out DIR] <evt-id> [evt-id ...]`. Resolve a slug to evt-id with `lookup-event.sh <slug>` (unauthenticated). |
| **Dependencies** | `node` + `ws` (lazy-installed into `~/.openclaw/cache/luma-scrape/node_modules/`); a running openclaw browser on the chosen node. |
| **Risk** | Low — read-only. Could break if Luma renames the endpoint (stable since at least 2024). 401 = session expired; re-sign-in. |
| **Created** | 2026-05-22 (task: pull attendees for Build or Die / Kill your SaaS / Future Internet Demos) |
| **Last verified** | 2026-05-22 — 366 / 415 / 118 guests pulled across 3 events, no rate limit. |

### `bird` safe wrapper (`/opt/homebrew/bin/bird`)

| Field | Value |
|-------|-------|
| **Location** | `/opt/homebrew/bin/bird` (custom 27-line bash wrapper) calling `/opt/homebrew/lib/node_modules/@steipete/bird/dist/cli.js` |
| **Purpose** | Hard-block `bird tweet` / `bird reply` for agents. Permits all read commands. Created 2026-04-04 after an agent accidentally tweeted from Minh's account twice. |
| **Mechanism** | Bash case statement intercepts argv[1]; on `tweet`/`reply` prints a SOUL.md-aligned refusal and exits 1. Everything else passes through to the real binary via package path (survives npm updates without renames). |
| **Source archive** | `~/local/ehoy-data/backups/bird/` (local-only, gitignored). Includes the wrapper, the unpacked npm package, the registry tarball, and a README with restore instructions. Added 2026-05-22 because the upstream `github.com/steipete/bird` repo went private. See `ehoy-data/backups/bird/README.md`. |
| **API-v2 successor** | As of 2026-05-22 `MEMORY.md` defaults Twitter/X work to the X API v2 OAuth flow (`op://Personal - Safe/X Developer API Key`); bird is now fallback-only for the cases the API doesn't cover or for ad-hoc manual reads. |
| **Risk** | If `npm install -g @steipete/bird` is ever rerun, the wrapper at `/opt/homebrew/bin/bird` gets overwritten. Restore from `ehoy-data/backups/bird/bird-safe-wrapper.sh`. **Do not** work around the block — draft and present instead. |
| **Created** | 2026-04-04; archived to ehoy-data 2026-05-22 |
| **Last verified** | 2026-05-22 |

### `skill-audit.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/skill-audit.sh` |
| **Purpose** | Post-install security audit for OpenClaw skills. Scans for prompt injection, data exfiltration, hardcoded secrets, obfuscated payloads, hidden files/hooks, network listeners, and filesystem abuse. |
| **Usage** | `skill-audit.sh <dir>` (single skill), `skill-audit.sh --all` (all non-bundled), `--verbose` for matched lines |
| **Exit codes** | 0 = clean, 1 = warnings (likely benign), 2 = critical (review before using) |
| **Dependencies** | `grep`, `find` (standard Unix) |
| **Risk** | Read-only — no writes, no network calls. False positive rate tuned against our 35-skill corpus. |
| **Created** | 2026-04-10 (post ClawHub malicious skills PSA) |
| **Last verified** | 2026-04-10 |

**Recommended usage:** Run after `openclaw skills install <slug>` or `clawhub install <slug>`. Shell alias:
```bash
alias skill-install='f() { openclaw skills install "$1" && ~/ehoy/scripts/skill-audit.sh ~/.openclaw/workspace/skills/"$1"; }; f'
```

### `ha-daily-backup.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/carnie/ha-daily-backup.sh` *(migrated into ehoy repo 2026-06-01; plist updated to `~/local/ehoy/scripts/carnie/ha-daily-backup.sh`)* |
| **Purpose** | Daily snapshot of Home Assistant config + state DB to ehoy-data archive |
| **Data sources** | `/Users/minh/.homeassistant/` (config, `.storage/`, `home-assistant_v2.db`) |
| **Output** | `~/local/ehoy-data/raw/home-assistant/YYYY-MM-DD_HH.MM.SS±ZZZZ.config-snapshot.tar.gz` |
| **Schedule** | Daily 04:00 SGT via `com.carnie.ha-daily-backup` LaunchAgent |
| **Retention** | 90 days local (auto-prune via `find -mtime +90 -delete`); indefinite in ehoy-data git/LFS once pushed |
| **Dependencies** | `tar` (system), write access to ehoy-data raw dir |
| **Risk** | If HA process is mid-write to the SQLite DB during backup, tarball may capture inconsistent state. Acceptable since durable HA backups are the snapshot itself + the `.storage/` JSON (which is what restore actually uses). 04:00 SGT is chosen as low-activity window. |
| **Created** | 2026-05-17 (paired with `recorder.purge_keep_days: 36500` — backup compensates for `auto_purge: false` by snapshotting before any future schema corruption can compound) |

### `carnie-hourly-data-sync.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/carnie/carnie-hourly-data-sync.sh` *(migrated into ehoy repo 2026-06-01; plist updated to `~/local/ehoy/scripts/carnie/carnie-hourly-data-sync.sh`)* |
| **Purpose** | Hourly commit + push of Carnie-side data (HA archives, Oura dailies) to ehoy-data. Counterpart to Behemoth's `hourly-usage-export.sh` (which handles Chrome/app-usage/screen-state on the MBP — each machine pushes what it owns). |
| **Data sources** | `raw/home-assistant/` (location-daily JSONL + config snapshots) and `raw/oura/daily/` (Oura skill writes here on daily review) |
| **Output** | Commits to `ehoy-data` `main` branch with message `carnie-hourly-sync: YYYY-MM-DD HH:MM (N files: ...)` |
| **Schedule** | Every hour at :15 via `com.carnie.hourly-data-sync` LaunchAgent (40 min after Behemoth's :55 push, so origin/main has already settled when we pull) |
| **Retention** | N/A (state held in git) |
| **Dependencies** | git, ehoy-data clone at `~/local/ehoy-data` with valid push credentials (uses default GitHub token from gh CLI or stored creds) |
| **Fail-isolation** | Each source path is added in its own subshell with `set -e` so a broken `git add` for source N does not block sources N+1..M. Errors logged as `WARN add failed for: <path>` and the script continues. |
| **Risk** | Pulls origin/main before push to avoid conflict with Behemoth's :55 cron. If pull fails both via `--rebase` and `--no-rebase`, skips run entirely and retries next hour (no destructive recovery). |
| **Created** | 2026-05-19 — closed a silent gap where the HA daily archive and daily backup were *writing* to ehoy-data correctly but never *committing + pushing* (uncovered when Carnie staged `2026-05-18.jsonl` in `/tmp/` during a rebase cleanup and lost it to a Mac auto-reboot at 22:16 SGT 2026-05-19 — file was on disk, just not yet in git). |

### `ha-location-archive.sh`

| Field | Value |
|-------|-------|
| **Location** | `scripts/carnie/ha-location-archive.sh` *(migrated into ehoy repo 2026-06-01; plist updated to `~/local/ehoy/scripts/carnie/ha-location-archive.sh`)* |
| **Purpose** | Daily redundant capture of GPS + zone-transition history independent of HA recorder |
| **Data sources** | HA REST `/api/history/period/` for `device_tracker.minhs_iphone_17_pro_max`, `person.menhguin`, `sensor.minhs_iphone_17_pro_max_geocoded_location` (yesterday SGT-day window) |
| **Output** | `~/local/ehoy-data/raw/home-assistant/location-daily/YYYY-MM-DD.jsonl` (one event per line: `{ts, entity, state, lat, lon, gps_accuracy, source, geocoded}`) |
| **Schedule** | Daily 02:00 SGT via `com.carnie.ha-location-archive` LaunchAgent (2h before the config-snapshot cron so its output is included) |
| **Retention** | Indefinite (jsonl files are tiny; ehoy-data git/LFS handles long-term storage) |
| **Dependencies** | `jq`, `python3` (for URL-encoding the `+08:00` offset — raw `+` decodes as space and HA rejects), HA REST token from `~/.config/home-assistant/config.json` |
| **Risk** | Empty file when HA was down or phone wasn't pushing — intentionally left in place as a useful negative signal. If `~/.config/home-assistant/config.json` token rotates without updating, script silently fails (`curl` returns 401, jq writes empty file). |
| **Created** | 2026-05-18 in response to the May 12–17 silent-iPhone-Companion outage — the HA recorder lost ~31 days of data to `purge_keep_days: 10` default and had no independent backup. This script + the daily snapshot cron form the redundant-capture layer. |

### `portfolio_snapshot.py`

| Field | Value |
|-------|-------|
| **Location** | `scripts/portfolio_snapshot.py` |
| **Purpose** | Fetches IBKR portfolio positions and generates a markdown report |
| **Output** | `ehoy-data/raw/ibkr/snapshots/portfolio-YYYY-MM-DD-HHMM.md` (and `.json` with `--json`). Override via `EHOY_DATA_DIR` env var. *Output path fixed 2026-05-11 — pre-fix runs landed in `ehoy/scripts/snapshots/`.* |

### `ibkr-flexquery-full-history-export.py`

| Field | Value |
|-------|-------|
| **Location** | `skills/ibkr/scripts/ibkr-flexquery-full-history-export.py` *(in skills repo, on Behemoth only — needs `op` CLI signed into personal 1Password)* |
| **Purpose** | Pull full IBKR account history (trades, cashflows, daily NAV, FX, dividends) via Flex Web Service — the historical complement to `portfolio_snapshot.py` (which only sees current state). |
| **Output** | `ehoy-data/raw/ibkr/ibkr-flexquery-full-history/ibkr-flexquery-full-history_<YYYYMMDD-HHMMSS>.xml` (~10 MB/pull) plus `_latest.xml` symlink. |
| **Schedule** | Manual / ad-hoc (no cron yet). IBKR refreshes Activity Flex once daily at US close-of-business so a daily :30 ET cron would be the natural cadence if/when we add one. |
| **Credentials** | 1Password "IBKR Flex Query" in `Personal - Safe` (token + Query ID 1520095). Token expires 2027-05-25 (1y). |
| **Dependencies** | Python 3, `op` CLI on Behemoth, network access to `ndcdyn.interactivebrokers.com` |
| **Risk** | None on the IBKR side (read-only API). Token compromise = read-only access to all account history; rotate via Client Portal. |
| **Created** | 2026-05-25 — unlocked entry-cohort returns, sector attribution, deposit XIRR, dividend reconciliation. See [hive/finance/pipelines/ibkr-flex-pipeline.md](../hive/finance/pipelines/ibkr-flex-pipeline.md) for the data dictionary + parsing gotchas. |
| **Dependencies** | TWS or IB Gateway running with API enabled, `ib_insync` Python package |
| **Risk** | Requires active TWS/Gateway connection. TWS ports: paper 7497 / live 7496. IB Gateway ports: paper 4002 / live 4001 (pass via `--port`). |
| **Created** | 2026-01-20 |
| **Last verified** | 2026-05-11 (output path fixed) |

### `scripts/internal/twitter/oauth-bootstrap.ts`

| Field | Value |
|-------|-------|
| **Location** | `scripts/internal/twitter/oauth-bootstrap.ts` |
| **Purpose** | One-time OAuth 2.0 PKCE bootstrap for X API v2. Pops browser → captures callback on `localhost:8080` → exchanges code for tokens → writes `refresh_token` back to 1Password (`Personal - Safe / X Developer API Key`). |
| **Dependencies** | `op` CLI (interactive, biometric-unlocked), `npx tsx`, env vars `X_CLIENT_ID` + `X_CLIENT_SECRET` (resolved via `op run`). Must run on a machine with a GUI browser (Behemoth, not Carnie mini). |
| **Risk** | Tokens have `dm.read` scope. If the refresh token leaks, anyone can read DMs until revoked from `developer.x.com`. Stored CONCEALED in 1Password. |
| **Created** | 2026-05-11 |
| **Last verified** | 2026-05-11 (scaffolded; first run TBD) |

### `scripts/internal/twitter/dm-export.ts`

| Field | Value |
|-------|-------|
| **Location** | `scripts/internal/twitter/dm-export.ts` |
| **Purpose** | Headless DM export via X API v2. Uses `refresh_token` (from 1P) to mint fresh `access_token`, paginates `GET /2/dm_conversations/with/:id/dm_events`, writes JSON to `ehoy-data/raw/x/dms-<id>-<date>.json`. Handles rate limits + refresh token rotation. |
| **Dependencies** | `op` CLI, `npx tsx`, env vars `X_CLIENT_ID` + `X_CLIENT_SECRET` + `X_REFRESH_TOKEN`. `oauth-bootstrap.ts` must have run successfully first. |
| **Risk** | Per-call costs on X API Pay Per Use tier (added 2026-05). For ad-hoc exports negligible. If wired into a monthly cron, monitor billing dashboard. |
| **Created** | 2026-05-11 |
| **Last verified** | 2026-05-11 (scaffolded; first run TBD) |

### `scripts/honcho-ingest-v3.py`

| Field | Value |
|-------|-------|
| **Location** | `scripts/honcho-ingest-v3.py` |
| **Purpose** | Full re-ingest of OpenClaw session JSONLs into Honcho with canonical peer attribution (`minh` / `agent-carnie` instead of raw Slack IDs). Used to backfill the ~late-March → May-19 2026 ingestion gap. Cleans content + extracts senders verbatim per the live `@honcho-ai/openclaw-honcho` plugin (`dist/helpers.js`). Classifies sessions as `cron` / `subagent` / `thread` / `slack-topic` / `slack-cron` / `chat` / `openclaw-session` via canonical `sessionKey` from sibling `.trajectory.jsonl` files, with content fallback when no trajectory exists. |
| **Dependencies** | `op run --env-file=$HOME/.openclaw/.env.op` (for `HONCHO_API_KEY`), Python venv at `ehoy/.venv-honcho/`, `honcho-ai` SDK pinned >= 3.0. JSONLs at `~/.openclaw/agents/main/sessions/` + `~/.openclaw/agents-archive/vps-pre-migration/sessions/`. |
| **Risk** | Destructive when paired with the workspace-delete step. Cost: ~$0.10–$0.50 per full run for the Deriver work (Deriver runs per message; ~24k messages typical). Reversible: re-running is idempotent (Honcho dedupes by session ID + message content). |
| **Flags** | `--dry-run` / `--file <path>` / `--dir <path>` / `--full` / `--skip-classes <list>` (default `cron`; `none` keeps all). |
| **Created** | 2026-05-20 |
| **Last verified** | 2026-05-20 (validated against natural-plugin output of test thread 9fed809b; 0 plugin msgs missing, 2 v3-only msgs that plugin dropped on `agent_end` errors) |
| **See also** | `architecture/honcho.md` → Full Re-Ingest section; `tasks/task-files/00000681-honcho-nuke-and-restart.md` |

---

## LaunchAgents & Services

### Carnie Mac Mini (`minhs-mac-mini`)

| Plist | Label | Purpose | KeepAlive | RunAtLoad | Notes |
|-------|-------|---------|-----------|-----------|-------|
| `ai.openclaw.gateway.plist` | `ai.openclaw.gateway` | OpenClaw gateway (Carnie) | ✅ | ✅ | Primary agent. Restart: `openclaw gateway restart` or `launchctl kickstart -k gui/501/ai.openclaw.gateway` |
| `org.homeassistant.core.plist` | `org.homeassistant.core` | Home Assistant native Core | ✅ | ✅ | Runs `~/homeassistant/bin/hass -c ~/.homeassistant`. Migrated from Docker/Colima 2026-04-04. Logs: `~/.homeassistant/hass-{stdout,stderr}.log` |
| `com.carnie.ha-location-webhook.plist` | `com.carnie.ha-location-webhook` | HA location webhook receiver | ✅ | ✅ | Runs `~/local/ehoy/scripts/carnie/ha-location-webhook.py` on port 18080. Receives HA automation POSTs, writes to `ehoy-data/raw/home-assistant/location-logs/`. |
| `com.carnie.ha-daily-backup.plist` | `com.carnie.ha-daily-backup` | Daily HA config + state snapshot | ❌ | ❌ | Runs `~/local/ehoy/scripts/carnie/ha-daily-backup.sh` at 04:00 SGT daily. Tars `~/.homeassistant/` (minus logs/cache/deps) to `~/local/ehoy-data/raw/home-assistant/YYYY-MM-DD_HH.MM.SS±ZZZZ.config-snapshot.tar.gz`. 90-day local retention; ehoy-data archives indefinitely. Created 2026-05-17 alongside `recorder.purge_keep_days: 36500` change — backup is the durability layer for the now-effectively-infinite recorder DB. |
| `com.carnie.ha-location-archive.plist` | `com.carnie.ha-location-archive` | Daily GPS history archive | ❌ | ❌ | Runs `~/local/ehoy/scripts/carnie/ha-location-archive.sh` at 02:00 SGT daily. Pulls yesterday's SGT-day history for `device_tracker.minhs_iphone_17_pro_max`, `person.menhguin`, and the geocoded sensor via HA's `/api/history/period` endpoint and writes one JSON object per line to `~/local/ehoy-data/raw/home-assistant/location-daily/YYYY-MM-DD.jsonl`. Append-only, human-readable, survives recorder corruption/purges — the redundant location capture that the May 12-17 outage exposed as missing. Created 2026-05-18. |
| `com.carnie.hourly-data-sync.plist` | `com.carnie.hourly-data-sync` | Hourly commit + push of Carnie-side data to ehoy-data | ❌ | ❌ | Runs `~/local/ehoy/scripts/carnie/carnie-hourly-data-sync.sh` at :15 every hour. Commits + pushes `raw/home-assistant/` + `raw/oura/daily/` with **per-source fail-isolation** (each `git add` in its own subshell). Closes the gap between the daily archive crons (which write to disk) and ehoy-data origin (which previously only got pushed when something else triggered a commit). Counterpart to Behemoth's `com.ehoy.hourly-usage-export` (:55) which handles Chrome/app-usage/screen-state on the MBP. Created 2026-05-19. |
| `com.ehoy.daily-usage-export` *(planned)* | `com.ehoy.daily-usage-export` | Daily usage data export | — | — | Referenced in `daily-usage-export.sh` header but plist not yet installed on Mac Mini. Originally created for MacBook. |
| `com.ehoy.hourly-usage-export` *(planned)* | `com.ehoy.hourly-usage-export` | Hourly incremental usage export | — | — | Referenced in `hourly-usage-export.sh` header but plist not yet installed on Mac Mini. |
| `com.carnie.colima.plist` | `com.carnie.colima` | **STALE** — Colima VM starter | — | ✅ | Orphaned plist from pre-native HA migration. Colima fully deleted. Safe to remove. Currently status `-1` (not running). |

### Peter Mac Mini (`peters-mac-mini`)

| Plist | Label | Purpose | KeepAlive | RunAtLoad | Notes |
|-------|-------|---------|-----------|-----------|-------|
| `ai.openclaw.gateway.plist` | `ai.openclaw.gateway` | OpenClaw gateway (Peter) | ✅ | ✅ | Independent standalone gateway since 2026-03-23. |
| `ai.openclaw.node.plist.disabled` | — | **DISABLED** — old node plist | — | — | Pre-gateway migration artifact. Renamed to `.disabled`. |

### MacBook Pro (`minh-macbook-pro-behemoth`)

| Plist | Label | Purpose | KeepAlive | RunAtLoad | Notes |
|-------|-------|---------|-----------|-----------|-------|
| `ai.openclaw.node.plist` | `ai.openclaw.node` | OpenClaw node connecting to Carnie gateway | — | ✅ | `node run --host minhs-mac-mini.tailcc8211.ts.net --port 443 --tls` (Tailscale Serve since 2026-04-14) |
| `com.ehoy.daily-usage-export` *(expected)* | `com.ehoy.daily-usage-export` | Daily usage export (primary host for usage tracking) | — | — | MacBook is the primary target for usage export scripts — has Chrome + knowledgeC data |
| `com.ehoy.hourly-usage-export` *(expected)* | `com.ehoy.hourly-usage-export` | Hourly usage export | — | — | Same as above |

---

## Cron Prompts (OpenClaw)

All cron prompt files live in `ehoy/crons/`. The OpenClaw cron entry is a short message like `Read the cron prompt at ehoy/crons/<file>.md and execute it.` — actual logic is in the `.md` file.

**Naming convention:** Prefix cron files with their cadence — `daily-`, `weekly-`, `monthly-`. This prevents orphans and makes it obvious when scanning `crons/` what runs when. One-off reminders use `openclaw cron add` directly without a prompt file.

**To change what a cron does:** edit the `.md` file, commit, push. Next run picks up changes.
**To change when a cron fires:** `openclaw cron edit <id> --schedule "..."`.

### Active Crons

| File | Schedule | Delivery | Description |
|------|----------|----------|-------------|
| `daily-review.md` | `0 0 * * *` (midnight daily) | `#automations` (C0ACD2BU01X) | **Nightly daily review.** Discovers all Slack channels, collects threads via sub-agents, cross-references git/tasks/calendar/Oura/HA location, writes daily note to `log/daily/YYYY-MM-DD.md`, archives completed tasks, runs dependency sweep, posts summary. The most complex cron — ~600 lines of prompt with 10 phases. |
| `weekly-claudesday.md` | `0 10 * * 0` (Sun 10:00 AM) | `#automations` (C0ACD2BU01X) | **Claudesday update + maintenance.** Phase 1: Maintenance (kill daemons, clear caches, verify Chrome blocklist, RAM/disk baseline). Phase 2: Updates (Homebrew, OpenClaw, npm globals, ClawHub skills, Honcho plugin, Python). Phase 3: Verify services + final report. Runs on both Carnie and Peter. Merged from `weekly-update.md` + `weekly-mac-mini-maintenance.md` (2026-04-08). |
| `monthly-finance.md` | `0 15 24 * *` (24th of month, 3 PM) | `#automations` (C0ACD2BU01X) | **Monthly finance + health + crypto review (#341, #649, #658).** Reminds Minh to: log into Chase, export DBS transactions, scan subscriptions, check IBKR balance, review investment plan, check reimbursements; walk the supplements audit checklist (pillbox refill, Tier B trial check-ins, dose/source confirmations, genomics integration if available, BOTEC refresh); and runs an autonomous crypto buy session via the `crypto-com-app` skill. Finance + health sections are reminder-only; crypto section is semi-autonomous. Renamed from `monthly-finance-oura.md` 2026-05-05 (Oura PAT migration); moved 1st→24th + added health section 2026-05-11 to align with Minh's 21-day pillbox refill cadence. Added autonomous **X bookmarks + folders export** section 2026-05-11 (≈$1-2/month at $0.001/bookmark Owned Read pricing, also probes whether legacy 800-bookmark cap is still enforced). |

### Experimental / Disabled Crons

| File | Schedule | Status | Description |
|------|----------|--------|-------------|
| `daily-autonomy-trial.md` | `0 12 * * *` (noon daily) | **DISABLED** | Autonomous task-finding experiment. Reads goals, daily reviews, todo.csv, uses Honcho for context, picks 2-3 non-pressing tasks to work on. Posts reasoning to `#automations`. Does NOT execute — only picks and reports. |
| `monthly-clawhub-browse.md` | `0 18 1 * *` (1st of month, 6 PM) | **DISABLED** (2026-04-08) | Monthly ClawHub skill discovery. Browses ClawHub for new/updated skills. Disabled — re-enable when needed. |

### Adding a New Cron

1. Create `crons/your-cron.md` with the full prompt
2. Run: `openclaw cron add --name "your-cron" --schedule "cron 0 9 * * 1" --message "Read the cron prompt at ehoy/crons/your-cron.md and execute it."`
3. Add to the Active Crons table above
4. Commit and push

---

## Git Repo Conventions

### Rebase strategy on data repos (2026-05-25)

**`ehoy-data` receives automated hourly push traffic from two machines:**
- *Behemoth* :55 every hour (`com.ehoy.hourly-usage-export`) — Chrome/app-usage/screen-state
- *Carnie* :15 every hour (`com.carnie.hourly-data-sync`) — HA archives + Oura dailies

Without rebasing, the two streams' commits collide on push and you get "Merge branch 'main'" noise commits between unrelated `hourly-sync` lines.

**Convention: scripts rebase explicitly, humans and agents do whatever they want.**

- *Auto-sync scripts* (`hourly-usage-export.sh`, `carnie-hourly-data-sync.sh`) already call `git pull --rebase` inline. The behavior is encoded *in code*, not as a config side-effect. Visible at the callsite; portable across clones; no surprise behavior if the scripts ever move.
- *Humans* and *agents* call plain `git pull` and get git's default (merge). Manual `git pull --rebase` available when desired (the friction this used to cause on humans is documented — if you hit it, just rebase).
- *Repo-scoped `pull.rebase=true` was briefly tried 2026-05-25 then reverted* because it would silently change behavior for any agent running `git pull` against ehoy-data, contrary to the principle of "agent commands should get git's default unless they ask otherwise." The benefit (saving humans one `--rebase` flag) wasn't worth the agent-confusion cost.

**Not applied to:** `ehoy`, `carnie-the-carnifex`, or other human-driven repos. Those have low push contention and rarely need rebase at all.

---

## OS-Level Configurations

### Mac Minis (Headless Servers) — Both Carnie & Peter

These configurations apply to both Mac Minis unless otherwise noted.

#### OpenClaw Group/Channel Reply Visibility

`~/.openclaw/openclaw.json` on both Carnie (`minh`) and Peter (`peterbot`) sets:

```json
"messages": { "groupChat": { "visibleReplies": "automatic" } }
```

**Why:** OpenClaw release [#73046](https://github.com/openclaw/openclaw/issues/73046) flipped `messages.groupChat.visibleReplies` to default `"message_tool"` — normal final replies in group/channel sessions render only in the agent's own session UI, requiring explicit `message(action=send)` for visible Slack output. Caused agents to appear silent after running tools. `"automatic"` restores legacy auto-posting.
**Applied:** 2026-05-10. Per-machine details and obsolescence signal in `openclaw/{carnie,peter}/mac-mini.md` § Gateway Management.
**To undo:** Delete the key and `openclaw gateway restart`.

#### Power Management (`pmset`)

```bash
sleep 0          # Never sleep
disksleep 0      # Disk stays awake
displaysleep 0   # Display stays on
autorestart 1    # Auto-restart after power failure
standby 0        # No deep standby
```
**Why:** Always-on headless servers. Must survive power outages without human intervention.

#### Disabled macOS Daemons (29 services)

Via `sudo launchctl disable gui/$(id -u)/com.apple.<service>`. Persists across reboots.

Disabled: mediaanalysisd, photoanalysisd, photolibraryd, knowledgeconstructiond (Apple Intelligence), siriinferenced, siriknowledged, suggestd, assistantd, assistant_cdmd, Siri.agent, nbagent, avatarsd, askpermissiond, appstoreagent, betaenrollmentagent, SafariBookmarksSyncAgent, Safari.PasswordBreachAgent, SafariNotificationAgent, Safari.History, appplaceholdersyncd, GameController.gamecontrolleragentd, CloudPhotosConfiguration, ap.promotedcontentd, amsengagementd, amsondevicestoraged, businessservicesd, accessibility.heard, accessibility.AccessibilityVisualsAgent, MobileAccessoryUpdater.fudHelperAgent.

**Kept running:** Screen Time (iCloud sync), Maps syncd (favourites sync), Apple Music agents, Call History sync.
**Savings:** ~1.6-2 GB RAM.
**Risk:** Must re-enable if desktop use is ever needed on these machines. Weekly maintenance cron kills respawned processes.

#### Chrome Extensions Blocked

```bash
defaults write com.google.Chrome ExtensionInstallBlocklist -array "*"
```
Device-local managed preference. Prevents all Chrome extension installs. Chrome stays running only for `bird` CLI cookie access (Carnie) and as default browser.
**To undo:** `defaults delete com.google.Chrome ExtensionInstallBlocklist`

#### Spotlight Disabled

```bash
sudo mdutil -a -i off
```
Headless servers use `grep`/`find`. Saves ~600 MB RAM + CPU.

#### Finder Quit Enabled

```bash
defaults write com.apple.finder QuitMenuItem -bool true
```
CLI-only file access on headless servers. Saves ~70 MB.

#### Auto Software Updates Disabled

```bash
sudo softwareupdate --schedule off
```
Prevents surprise reboots. Critical for remote/headless operation during travel.

#### Auto-login Enabled

Both machines have auto-login for their respective users (`minh` on Carnie, `peterbot` on Peter). FileVault OFF. Required for unattended boot chain.

### MacBook Pro (Workstation) — `minh-macbook-pro-behemoth`

Full details in `architecture/macbook-pro-behemoth/mods.md`. Summary of custom configurations:

#### Tiling Window Manager Stack

- **yabai** — BSP tiling, 8px gaps. Config: `~/.config/yabai/yabairc`
- **skhd** — Vim-style hotkeys (alt+hjkl focus, shift+alt swap, ctrl+alt resize). Config: `~/.skhdrc`
- **JankyBorders** — Catppuccin Mocha lavender active window border. Config: `~/.config/borders/bordersrc`
- **SketchyBar** — Custom top bar with spaces, app icons, clock. Config: `~/.config/sketchybar/`

All Homebrew-managed services. From Zac hack session 2026-02-20.

#### SIP Partially Disabled

```bash
csrutil enable --without fs --without debug --without nvram
sudo nvram boot-args=-arm64e_preview_abi
```
Required for yabai scripting addition (space management, cross-display window moves). **Significant security tradeoff.** Passwordless sudo for yabai SA load via hash-pinned sudoers entry at `/private/etc/sudoers.d/yabai` — **hash breaks on yabai updates**.

#### `defaults write` Overrides (~15 settings)

- **Input:** Tap-to-click, three-finger drag, turbo key repeat (2/15), faster trackpad (2.5x)
- **UI Speed:** Kill window animations, no launch bounce, instant resize, instant Mission Control, reduce transparency, reduce motion, fast spring loading
- **Dock:** Autohide, instant reveal, no space rearrangement, no reopen-on-restart
- **Finder:** Path bar, status bar, POSIX title bar paths, show all extensions

All transfer via Migration Assistant. Reversible by `defaults delete`.

#### Terminal Setup

- Font: Hack Nerd Font Mono 11pt
- Oh My Posh: `lambdageneration` theme
- Blinking cursor enabled
- Night Shift: Custom 10 PM – 8 AM
- "More Space" display resolution

---

## GitHub Auth Stack

Full details in `architecture/github.md`. Summary of custom components:

### GitHub App: `hud-ai-agents` (App ID: 2811860)

Custom GitHub App for bot identity and scoped repo access with 1-hour expiring tokens.

**Installations:**
- `menhguin` (personal): Installation ID `108494799`
- `hud-evals` (org): Installation ID `121051907`

### Scripts at `~/.config/github-app/`

| Script | Purpose | Machines |
|--------|---------|----------|
| `get-token.sh` | Generates installation access tokens (JWT → GitHub API). Accepts optional installation ID for multi-org. | Carnie, Peter |
| `ghbot` | `gh` CLI wrapper — auto-detects org from `git remote`, picks correct installation, refreshes expired tokens | Carnie, Peter |
| `git-as-bot` | `git` wrapper — sets bot identity env vars for commits | Carnie, Peter |
| `hud-ai-agents.pem` | GitHub App private key (also in 1Password: Work vault) | Carnie, Peter |
| `.token-cache` | Auto-generated cached token (1-hour TTL) | Carnie, Peter |

### `git-credential-ghapp` (Peter only)

Custom credential helper on Peter that auto-detects org from repo URL and generates the correct installation token. Required for multi-org push (menhguin + hud-evals).

**Dependency:** `credential.useHttpPath = true` in global git config.

### Co-authored-by Hook (global)

```
~/.config/git/hooks/prepare-commit-msg
```
Auto-appends `Co-authored-by: Minh Nguyen <menhguin@users.noreply.github.com>` to all commits. Set via `git config --global core.hooksPath ~/.config/git/hooks`. Ensures Minh's GitHub contribution graph stays green from bot commits.

---

## 1Password Integration

Full details in `architecture/1password.md`. Summary of custom patterns:

### `.env.op` Injection Pattern

**The core custom pattern:** `op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart` resolves `op://` references via service account and injects as env vars at gateway boot. Not a 1Password default — our custom zero-manual-intervention cold-start pattern.

| Machine | `.env.op` location | Secret refs | SA Name |
|---------|--------------------|-------------|---------|
| Carnie Mac Mini | `/Users/minh/.openclaw/.env.op` | 18 secret refs + 1 static | `carnie-agent` |
| Peter Mac Mini | `/Users/peterbot/.openclaw/.env.op` | 9 secret refs | `peter-agent` |

### SA Token Bootstrap

The service account token is the **single on-disk secret** per machine. Stored in the launchd plist as `OP_SERVICE_ACCOUNT_TOKEN`. Everything else is resolved from 1Password at startup.

**Boot chain:** Power on → auto-login → launchd reads plist → `OP_SERVICE_ACCOUNT_TOKEN` set → `op run` resolves all `op://` refs → gateway starts with full env.

### Service Account Vault Access

Both SAs are **READ-ONLY**. Cannot create, edit, or delete items.

- `carnie-agent`: Global, Work - Safe, Personal - Safe, Carnie
- `peter-agent`: Global, Work - Safe, Peter

Neither can access: Work - Sensitive, Personal - Sensitive.

---

## Honcho Plugin & Patches

Full details in `architecture/honcho.md` and `architecture/openclaw/plugins.md`.

### Plugin

- **Package:** `@honcho-ai/openclaw-honcho` v1.4.1
- **Location:** `~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/` (moved 2026-05-10 from `~/.openclaw/extensions/openclaw-honcho/` after plugin manager refactor)
- **What it does:** Cross-session memory via dual-peer architecture (owner + agent). Deriver extracts facts, Dialectic answers queries, Dreamer consolidates.
- **Auto-injected:** User Memory Context block (~2000 tokens) added to every agent turn.

### Reasoning Level Patch (2026-04-01)

**Location:** `~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/dist/tools/ask.js` (post-2026-05-10) — formerly `~/.openclaw/extensions/openclaw-honcho/dist/tools/ask.js`
**What:** Maps `quick` → Honcho `medium` reasoning and `thorough` → `max`. As of v1.4.1 upstream defaults are `low`/`high` (was `minimal`/`minimal` in 1.2.1) — patch still desirable to push toward `max` for thorough synthesis.
**Risk:** Overwritten on plugin update. Must re-apply after `openclaw plugins install @honcho-ai/openclaw-honcho`. The exact line to patch:
```js
const reasoningLevel = depth === "thorough" ? "max" : "medium";
```
(Default upstream is `"high" : "low"`.)

### Multi-Peer Limitation

Only 2 peers per session (owner + agent). Multi-peer support needs upstream PR (#560). Currently functional — limitation only matters if a third peer were needed per session.

### Bulk Upload Scripts (one-time, now archived)

Initial data ingestion scripts at `scripts/archived/honcho-bulk-upload.*`. Used to seed Honcho with ehoy repo content, chat logs, and workspace files. ~2.9M tokens uploaded. No automated recurring sync exists yet.

---

## Bin Utilities

### `bin/peekaboo-gui`

| Field | Value |
|-------|-------|
| **Location** | `ehoy/bin/peekaboo-gui` |
| **Purpose** | Wrapper to run Peekaboo in GUI context via temporary LaunchAgent (needed for Screen Recording permission on macOS Sequoia) |
| **Mechanism** | Creates a temporary `com.peekaboo.gui` plist, loads it, runs command, captures output, unloads |
| **Dependencies** | Peekaboo installed (`/opt/homebrew/bin/peekaboo`), Screen Recording + Accessibility permissions granted |
| **Risk** | Leaves temporary plist at `~/Library/LaunchAgents/com.peekaboo.gui.plist` (cleaned up on each run) |

---

## Archived

### Honcho Bulk Upload Scripts (archived 2026-04-05)

| Script | Location | Purpose | Archive reason |
|--------|----------|---------|----------------|
| `honcho-bulk-upload.py` | `scripts/archived/` | Python bulk upload to Honcho (initial seeding) | One-time operation complete |
| `honcho-bulk-upload.mjs` | `scripts/archived/` | Node.js bulk upload (alternative implementation) | One-time operation complete |
| `honcho-upload-batch.cjs` | `scripts/archived/` | Batch upload helper for chat sessions | One-time operation complete |
| `honcho-upload-resume.cjs` | `scripts/archived/` | Resume script for interrupted uploads | One-time operation complete |

### Twitter DM Processing Scripts (archived 2026-04-05)

| Script | Location | Purpose | Archive reason |
|--------|----------|---------|----------------|
| `twitter_analyze_dms.py` | `scripts/archived/twitter/` | List all DM contacts with stats from Twitter export | Twitter export processing complete; data in ehoy-data |
| `twitter_search_dms.py` | `scripts/archived/twitter/` | Search DMs for keywords | Same |
| `twitter_resolve_handles.py` | `scripts/archived/twitter/` | Map handles/names → User IDs (TODO, incomplete) | Same |

### Colima LaunchAgent (stale, safe to remove)

- **Plist:** `com.carnie.colima.plist` on Carnie Mac Mini
- **Status:** Orphaned. Colima fully deleted during HA native migration (2026-04-04).
- **Action:** Safe to `rm ~/Library/LaunchAgents/com.carnie.colima.plist`.

### `daily-usage-export.sh.bak`

- **Location:** `scripts/daily-usage-export.sh.bak`
- **Purpose:** Previous version of daily-usage-export before knowledgeC Swift binary fix (2026-03-29)
- **Status:** Superseded by current `daily-usage-export.sh`

---

## Home Assistant Custom Integrations

Detailed in `architecture/home-assistant.md`. Summary of custom components:

### Oura REST Sensors (18 sensors)

Custom REST sensor configuration in `~/.homeassistant/configuration.yaml` polling Oura Cloud API via PAT. Not a standard HA add-on.

**Risk:** PAT hardcoded in 7 places in the config file. Oura announced PAT deprecation (originally end-2025, still working as of April 2026). OAuth migration may be needed.

### Location Change Automation

Custom HA automation → webhook receiver (`location-webhook.py` on port 18080) → JSONL location logs at `ehoy-data/raw/home-assistant/location-logs/YYYY-MM-DD.jsonl`.

### Pocket AI Webhook Receiver (2026-04-12)

**[CUSTOM]** Dedicated webhook server for Pocket AI (heypocketai.com) meeting recording device.

| Component | Details |
|-----------|--------|
| Server | `~/.openclaw/services/pocket-webhook/server.js` (Node.js, port 3100) |
| LaunchAgent | `ai.openclaw.pocket-webhook` (`~/Library/LaunchAgents/ai.openclaw.pocket-webhook.plist`) |
| Funnel | Tailscale Funnel → `https://minhs-mac-mini.tailcc8211.ts.net/pocket/webhook` |
| Event storage | `~/.openclaw/pocket-webhooks/received/` → `processed/` |
| Cron | `pocket-webhook-processor` (every 2 min, isolated Sonnet session) |
| Logs | `~/.openclaw/services/pocket-webhook/stdout.log` / `stderr.log` |
| API key | `op://Personal - Safe/ajcq4p4f5737otw2d46uagvrue/credential` |
| Skill | `ehoy/.claude/skills/pocket-ai/` |

**Dependencies:** Node.js, Tailscale Funnel, 1Password SA (carnie-agent for API key).
**Risk:** Tailscale Funnel exposes a public HTTPS endpoint. No HMAC verification configured yet — relies on URL obscurity. Add `POCKET_WEBHOOK_SECRET` env var to enable signature validation when Pocket supports configuring a secret.

---

## Quick Audit Checklist

When reviewing the health of custom infrastructure:

- [ ] All LaunchAgents running? `launchctl list | grep -E "openclaw|homeassistant|carnie|ehoy"`
- [ ] Stale plists? (colima, disabled node)
- [ ] Chrome extensions still blocked? `defaults read com.google.Chrome ExtensionInstallBlocklist`
- [ ] GitHub App token refreshing? `~/.config/github-app/ghbot status`
- [ ] Honcho reasoning patch intact? Check `ask.js` for mapping
- [ ] Usage export scripts running? Check `~/local/ehoy-data/raw/app-usage/daily/` for recent dates
- [ ] HA webhook receiver alive? `curl -s http://localhost:18080/health` or `pgrep -fl location-webhook`
- [ ] Pocket webhook receiver alive? `curl -s http://127.0.0.1:3100/health`
- [ ] Tailscale Funnel active? `tailscale serve status`
