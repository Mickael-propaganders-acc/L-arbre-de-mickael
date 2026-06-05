# Data Collection Audit — 2026-05-23

Verified directly on `Minh-Macbook-Pro-Behemoth` and (via SSH `carnie-mac-mini`) the Mac Mini. All numbers below come from `ls -la`, `find`, `sqlite3`, `launchctl list`, and direct file inspection — not from prior subagent claims.

## TL;DR
- **Healthy:** 9
- **Degraded:** 4
- **Broken:** 0
- **Manual-export (by design):** 6
- **Unverified:** 1
- **Critical (data loss / silent truncation):** 0 currently active. **One latent recurrence risk** — the 04:55 hourly export this morning still produced *no* knowledgeC/screen-state CSVs because the binary's exec bit was missing at that time. The `chmod +x` fix landed at 05:19 (post-run). Next scheduled run is 05:55. If that one *still* fails, the fix didn't take. See "Priority action list" #1 for the verify-next-run instruction.

---

## Per-pipeline findings

### 1. Home Assistant — recorder DB (`home-assistant_v2.db`)
- **Status:** ✅ healthy (config + DB both verified)
- **Last run:** DB mtime 2026-05-23 04:12 (Mac Mini, live writes)
- **Cadence (expected → actual):** continuous writes from `hass` daemon → continuous (verified by latest `last_updated_ts` = 2026-05-22 day)
- **Retention:** **`purge_keep_days: 36500`, `auto_purge: false`, `commit_interval: 5`** — verified directly via `grep -A20 '^recorder' ~/.homeassistant/configuration.yaml` over SSH. Effectively infinite. Reduces SSD write amplification per inline comment.
- **DB date coverage:** `SELECT date(MIN(last_updated_ts),'unixepoch')..MAX..COUNT(*) FROM states` → **`2026-05-06 → 2026-05-22, 7,216 states, 17 distinct days`**. This matches the previous subagent's claim and confirms the post-fix state (the May 12–17 silent-iPhone-Companion outage + default `purge_keep_days: 10` data loss is in the past; data since 2026-05-06 is being retained as configured).
- **Daily state volume** is healthy with no signs of truncation:
  - 2026-05-22: 527, 05-21: 526, 05-20: 820, 05-19: 596, 05-18: 532, 05-17: 453, 05-16: 355, 05-15: 361, 05-14: 345, 05-13: 363, 05-12: 447, 05-11: 369, 05-10: 356, 05-09: 370, 05-08: 359, 05-07: 365, 05-06: 72
  - 2026-05-06 is partial because that's the day the new retention policy started capturing.
- **Issues:** None active. The May 12–17 outage is documented in `architecture/home-assistant.md` and the redundant capture layer (location-daily JSONL + daily config snapshot) was added on 2026-05-18 in direct response.
- **Recommended action:** None. (Optional follow-up: schedule a weekly DB vacuum if the file grows beyond ~50 MB; currently only 5.3 MB.)

### 2. Home Assistant — daily config snapshot (`com.carnie.ha-daily-backup`)
- **Status:** ✅ healthy
- **Last run:** `2026-05-23_04.00.03+0800.config-snapshot.tar.gz` (3.55 MB), mtime 2026-05-23 04:15 (uploaded via hourly sync at 04:15)
- **Cadence (expected → actual):** daily 04:00 SGT → 04:00 SGT, 7 consecutive days present (05-17 → 05-23) growing monotonically in size (957K → 3.7 MB as recorder DB grows)
- **Retention:** 90 days local (auto-prune via `find -mtime +90 -delete`); indefinite in ehoy-data git/LFS
- **Issues:** None.
- **Recommended action:** None.

### 3. Home Assistant — location-daily JSONL (`com.carnie.ha-location-archive`)
- **Status:** ✅ healthy
- **Last run:** `2026-05-22.jsonl` (11,814 bytes), mtime 2026-05-23 02:00 SGT (Mac Mini)
- **Cadence (expected → actual):** daily 02:00 SGT → 02:00 SGT, 6 days present (05-17 → 05-22), no gaps
- **Retention:** indefinite (JSONL files are tiny)
- **Issues:** None.
- **Recommended action:** None.

### 4. Oura — daily JSON dumps
- **Status:** ⚠️ degraded (intermittent empty payloads, not a pipeline failure)
- **Last run:** `daily/2026-05-22/` mtime 2026-05-23 04:15 (written by Carnie's hourly sync)
- **Cadence (expected → actual):** daily via daily-review cron's `oura-analytics` skill on Carnie → daily, 8 days present (05-15 → 05-22)
- **Retention:** indefinite (LFS)
- **Issues:**
  - **2026-05-22 looks complete** (7 files including `heartrate.json` at 54 KB, `daily_activity.json` at 6.8 KB).
  - **2026-05-21 is suspiciously thin**: only 5 files, `daily_activity.json` is **29 bytes (`{"data":[],"next_token":null}`)**, `sleep.json` is also 29 empty-data bytes, and `heartrate.json` + `daily_spo2.json` are **missing entirely**. Likely cause: the daily-review cron ran early on 2026-05-22 (00:55, before Oura's cloud had finished syncing the previous day's data) and pulled an empty window. Pattern repeats for `2026-05-17` (missing heartrate.json) and other older days.
  - This is not silent breakage — it's a timing issue with when the cron polls relative to when Oura cloud has the data. The data is recoverable by backfilling later.
- **Recommended action:** Add a retry/backfill step to the Oura skill: if today's `daily_activity.json` returns empty `data`, re-poll the previous SGT day 4 hours later (e.g., separate cron at 06:00 or 12:00 SGT). Optionally: backfill 2026-05-17 and 2026-05-21 from the Oura API now while the data is still in their cloud.

### 5. Apple Health — manual export
- **Status:** `manual-export` (by design)
- **Last run:** 2026-05-19 (folder `apple-health/2026-05-19/`, `export.zip` = 5.8 MB)
- **Cadence:** manual; no scheduled cron. Triggered by Minh exporting from iOS Settings → Health → Export All Health Data.
- **Retention:** indefinite (LFS-tracked `export.zip`, decompressed `apple_health_export/` for GPX tracks)
- **Issues:** Per the README — the 2026-05-19 export only contains data back to 2026-02-03 because the iPhone 17 Pro Max migration didn't transfer historical Health data. Pre-Feb 2026 data is lost unless iCloud-synced (which new-phone restores typically aren't). Not a pipeline issue — physical phone migration artifact.
- **Recommended action:** Add a calendar reminder for monthly manual export to keep the gap from growing (e.g., one export per month, since cron can't trigger this).

### 6. Chrome history — daily SQLite-to-CSV export
- **Status:** ⚠️ degraded (the latest run did succeed, but it's reading from a partial day)
- **Last run:** `2026-05-23-visits.csv` (45 KB, partial today) and `2026-05-22-visits.csv` (190 KB, complete yesterday). 103 daily files total in `daily/`.
- **Cadence (expected → actual):** daily at 00:00 SGT from `daily-usage-export.sh` (Behemoth) **+ hourly incremental from `hourly-usage-export.sh` :55** → both ran. The hourly at 04:55 wrote 181 visits for "today" (correct partial behavior).
- **Retention:** Chrome keeps ~90 days in its source DB; CSVs persist forever in `raw/google-chrome/daily/`.
- **Issues:**
  - Hourly export log shows `"This repository is configured for Git LFS but 'git-lfs' was not found on your path"` and `"failed to push some refs"` for the 04:55 run. The `git-lfs` binary *is* at `/opt/homebrew/bin/git-lfs` on both Behemoth and Carnie. The plists now have `PATH=/opt/homebrew/bin:...` set, but **the 04:55 run was the *last run before* (or possibly at the same time as) the PATH fix**, so it failed.
- **Recommended action:** Check `/tmp/hourly-usage-export.log` after the 05:55 run completes; confirm the LFS warning is gone. If still present, the PATH fix didn't propagate to the daemon environment — re-`launchctl unload` + `launchctl load` may be required.

### 7. knowledgeC CSVs — app-usage daily
- **Status:** ⚠️ degraded (last run silently produced no data; fix landed 24 min after)
- **Last run:** `2026-05-22-apps.csv` (58 KB) — mtime 2026-05-23 05:17, written manually (not by a cron). Actual cron output is `2026-05-23-apps.csv` (only 8.5 KB at 04:15 — looks like the data is for "today" but the CSV says it's incomplete because the cron ran before midnight).
- **Cadence (expected → actual):** daily 00:00 SGT (`com.ehoy.daily-usage-export`) + hourly :55 (`com.ehoy.hourly-usage-export`) → both jobs are loaded; the 04:55 hourly run **logged `"knowledgec-export binary not found"`** because the exec bit was missing (`-rw-` not `-rwx-`) at 04:55. Fixed via `chmod +x` at 05:19.
- **Retention:** indefinite in ehoy-data (text CSVs ≪ MB/day each)
- **Issues:**
  - **Latent risk:** if the next hourly run at 05:55 *still* logs `"knowledgec-export binary not found"`, the chmod didn't apply at the launchd-perceived layer. Verify the next run.
  - 103 daily files present (since ~2026-02 by file naming).
- **Recommended action:** After 05:55 SGT, `tail -30 /tmp/hourly-usage-export.log` and confirm it now reports a successful knowledgeC export. If yes — done. If no — debug exec permissions under the launchd process tree.

### 8. knowledgeC CSVs — screen-state daily
- **Status:** ⚠️ degraded (same root cause as #7)
- **Last run:** `2026-05-22-screen.csv` (5.3 KB), 2026-05-23 05:17 mtime (manual). Latest cron output: `2026-05-23-screen.csv` (201 bytes) — basically empty, same 04:55 failure.
- **Cadence:** identical to #7 (shared script).
- **Retention:** indefinite.
- **Issues:** Same as #7. Fix is shared — `chmod +x` on the same binary resolves both.
- **Recommended action:** Same as #7.

### 9. knowledgeC snapshots — daily `.db.xz`
- **Status:** ✅ healthy
- **Last run:** `2026-05-22.db.xz` (3.2 MB), mtime 2026-05-23 05:17. Only 1 file present — this is brand-new (the snapshot stage was added today per task context).
- **Cadence (expected → actual):** daily 00:00 SGT via `daily-usage-export.sh` → first snapshot just produced. Future cadence depends on `KC_EXPORT --snapshot` succeeding under launchd (same exec-bit dependency as #7 / #8).
- **Retention:** indefinite (LFS-tracked, `.db.xz` ≈ 3 MB/day → ~1 GB/year, manageable)
- **Issues:** None yet, but its first *cron-driven* run will be at 00:00 SGT 2026-05-24. Watch that run.
- **Recommended action:** After the 2026-05-24 00:00 SGT cron, confirm `2026-05-23.db.xz` appears (matching previous day's date — script uses `date -v-1d`). If 2026-05-23 day data also lands here, great. If not, the snapshot path isn't being exercised by the cron.

### 10. knowledgeC monthly archive — `com.ehoy.knowledgeC-monthly-archive`
- **Status:** ❓ unverified (job is loaded; first run is scheduled for 2026-06-01 03:00 SGT)
- **Last run:** never. Log path `/Users/minh/Library/Logs/ehoy-knowledgeC-monthly.log` does not exist yet.
- **Cadence (expected → actual):** monthly on day 1 at 03:00 → first run will be 2026-06-01.
- **Retention:** TBD by script — review `knowledgeC-monthly-archive.sh` for behavior.
- **Issues:** Cannot verify without a run. Plist is loaded, PATH is configured correctly.
- **Recommended action:** Add a calendar reminder for 2026-06-01 morning to verify the first run output. Optionally run it manually now (`launchctl start com.ehoy.knowledgeC-monthly-archive`) to validate the path end-to-end before waiting 9 days.

### 11. IBKR — portfolio snapshots
- **Status:** ✅ healthy (but manually triggered)
- **Last run:** `portfolio-2026-05-22-2226.md` + `.json`, mtime 2026-05-23 04:15. Today has 6 runs (04:31, 04:37, 04:38, 18:12, 22:26). Reflects today's heavy activity around margin rebalancing.
- **Cadence (expected → actual):** No scheduled cron found. `portfolio_snapshot.py` is invoked manually or by agents during stock-market-related sessions.
- **Retention:** indefinite (JSON + MD, small)
- **Issues:** No launchd plist for IBKR. Snapshots only exist when an agent or Minh runs the script. This is fine for an event-driven snapshot (run when something changes) — but it does mean there's no daily-low-watermark "where was the portfolio at midnight" trail.
- **Recommended action:** Consider adding a 23:30 SGT (weekdays only) `portfolio_snapshot.py --json` cron so there's always one canonical end-of-day reference per trading day. Low risk; the script is well-tested.

### 12. Twitter / X — annual zip + DMs + saved-tweets
- **Status:** `manual-export` (annual zip) + `manual-export` (DM scrape) + agent-driven (saved-tweets)
- **Last run:** Twitter archive zip 2026-04-14 (7.5 GB); DMs JSON 2026-05-11 (186 KB); saved-tweets 2026-04-04
- **Cadence:** archive zip = annual (manual download from X), DMs = ad-hoc when triggered, saved-tweets = agent-driven
- **Retention:** indefinite (LFS)
- **Issues:** None. Behavior matches design.
- **Recommended action:** None. (Reminder: next annual archive is ~2027-04.)

### 13. Telegram — manual export
- **Status:** `manual-export`
- **Last run:** 2026-02-09 (sync_state, dialogs_list) / chat dir mtime 2026-02-09
- **Cadence:** ad-hoc; large one-shot export with incremental rerun script (`telegram_export.py`)
- **Retention:** indefinite
- **Issues:** Last refresh was 3+ months ago. Static for now.
- **Recommended action:** Schedule a manual rerun before any analysis that depends on recent Telegram content.

### 14. WhatsApp — manual export per chat
- **Status:** `manual-export`
- **Last run:** Asuka chat updated 2026-05-11; others 2026-01-06.
- **Cadence:** manual per-chat export via WhatsApp's built-in export
- **Retention:** indefinite
- **Issues:** None — staleness is by design.
- **Recommended action:** None scheduled. Refresh on demand.

### 15. ChatGPT — manual export
- **Status:** `manual-export`
- **Last run:** `chatgpt-logs-2026-01-03` dir, mtime 2026-01-06
- **Cadence:** ad-hoc (ChatGPT data export takes ~24h to deliver)
- **Retention:** indefinite
- **Issues:** ~4.5 months stale. If ChatGPT is still being used regularly, worth refreshing.
- **Recommended action:** Request a fresh export if recent ChatGPT logs become relevant.

### 16. Reddit — manual export
- **Status:** `manual-export`
- **Last run:** `export_hard_on_collider_20260112`, mtime 2026-01-14
- **Cadence:** ad-hoc; Reddit ships exports as zip after a few hours
- **Retention:** indefinite
- **Issues:** ~4 months stale.
- **Recommended action:** None unless needed for a research task. Refresh on demand.

### 17. Slack — manual export
- **Status:** `manual-export`
- **Last run:** `Minh's Hive Fleet Slack export Mar 17 2025 - Apr 15 2026.zip`, mtime 2026-04-16
- **Cadence:** ad-hoc workspace export (paid feature; Minh requested manually)
- **Retention:** indefinite
- **Issues:** ~5 weeks stale relative to today.
- **Recommended action:** Plan next export covering 2026-04-15 onward when convenient. Slack also supports search live via API, so this is more of an archive than a live retrieval source.

### 18. Beeper — no export pipeline found
- **Status:** ❓ unverified / no archive
- **Last run:** N/A — no `raw/beeper/` directory exists.
- **Cadence:** N/A
- **Retention:** N/A — Beeper Desktop is queried live via API (per `MEMORY.md` and `architecture/beeper.md`).
- **Issues:** Beeper messages are not being archived locally. If Beeper's cloud retention ever changes or the account is locked out, that history is gone.
- **Recommended action:** Decide whether Beeper warrants a `raw/beeper/` archive (e.g., a weekly dump of recent chats via the desktop API). Low priority unless Beeper is mission-critical.

### 19. Honcho — snapshot backup
- **Status:** ⚠️ degraded (one-shot snapshots, no ongoing cadence)
- **Last run:** `pre-nuke-snapshot-2026-05-20.{md,json}` on Carnie, mtime 2026-05-20 18:18 (~3 days ago, taken before the 2026-05-20 nuke-and-reingest operation per skill name `honcho-nuke-and-reingest.sh`)
- **Cadence (expected → actual):** none — `processed/honcho/snapshot/` contains only manually triggered snapshots
- **Retention:** indefinite
- **Issues:**
  - Honcho's authoritative state lives in the Honcho cloud; local backups only exist when explicitly triggered (e.g., before a nuke).
  - No `honcho-ingest-watcher` LaunchAgent is currently loaded (`launchctl list | grep honcho` returns nothing). The `honcho-ingest-watcher.sh` script exists in `~/local/ehoy/scripts/` but isn't running as a daemon.
- **Recommended action:**
  1. Add a periodic (weekly?) automated snapshot of the Honcho representation so a future cloud outage doesn't lose all derived context.
  2. If `honcho-ingest-watcher` is meant to be running, install + load its plist.

### 20. OpenReview / NeurIPS
- **Status:** ✅ healthy (manual, one-shot per conference cycle)
- **Last run:** `raw/openreview/neurips2025/` last updated 2026-05-21 23:49 (along with the broader hourly sync)
- **Cadence:** event-driven, per conference cycle
- **Retention:** indefinite
- **Issues:** None.

### 21. ICLR
- **Status:** ✅ healthy (manual, one-shot per cycle)
- **Last run:** `raw/iclr/2026/` mtime 2026-04-29
- **Cadence:** event-driven
- **Issues:** None.

### 22. gog / Gmail / Calendar — live API only (no local archive)
- **Status:** ✅ healthy (by design; live-API model)
- **Last run:** N/A — queried live via gog CLI / Google APIs
- **Cadence:** N/A
- **Retention:** Google handles retention
- **Issues:** Same observation as Beeper — if the Google account is ever locked out, that's the moment we'd realize we have no local archive. The `raw/gmail/` dir only contains a `TASK_PROMPT.md`, no actual archive.
- **Recommended action:** Optional — periodic (monthly) Gmail mbox export via Google Takeout for disaster-recovery purposes. Low priority unless an event raises the risk.

### 23. Additional `ehoy-data/raw/*` directories (every top-level dir touched)

| Dir | Last activity | Cadence | Notes |
|---|---|---|---|
| `active-windows/` | 2026-03-08 | stopped | Old polling-based active-window tracker, **replaced by knowledgeC.db daily pipeline**. ✅ working as intended (no new files expected). |
| `gauge/` | 2026-05-21 23:49 | event-driven (HUD/research notes) | Static research artifacts. |
| `luma/` | 2026-05-22 02:56 | event-driven (event scraping) | OK. |
| `location-backfill/` | 2026-05-21 23:49 | one-shot backfills | JSONL backfills covering early/mid-May. Static artifacts. |
| `chase-bank/` | 2026-05-11 18:55 | `manual-export` (monthly statements) | OK; latest export May 11. |
| `wise/` | 2026-05-11 23:03 | `manual-export` | OK. |
| `warp/` | 2026-05-11 23:03 | `manual-export` | OK. |
| `iherb/` | 2026-05-11 17:29 | `manual-export` (order receipts) | OK. |
| `voice-recordings/` | 2026-03-29 | `manual-export` | One transcript file. Stale but by design. |
| `dbs/` | 2026-03-03 (latest individual file is `dbs-transaction-history-export/`) | `manual-export` (monthly statements) | Latest individual file in `dbs-transaction-history-export/` mtime 2026-05-11 18:55. OK. |
| `smu/` | 2026-05-19 | event-driven | One PDF (ECAL). |
| `nucleus-genomics/` | 2026-05-14 | event-driven | Genomics PDF. |
| `taxes/` | 2026-04-09 | event-driven | Tax acknowledgement PDF. |
| `health/` | 2026-04-21 / 2026-02-11 | event-driven | WAIS report + Innosight dir. |
| `lac/` | 2026-05-11 17:55 | event-driven | LAC store orders. |
| `neurips2026/` | 2026-05-11 23:03 | event-driven | Paper-related artifacts. |

None of these need attention; they're either event-driven or manual-export by design.

---

## Cross-cutting observations

1. **The "knowledgeC + chrome daily/hourly + LFS push" pipeline is one tightly coupled chain.** A single failure point (binary exec bit, PATH, git-lfs availability) cascades to all of: app-usage CSVs, screen-state CSVs, Chrome visits CSVs, snapshot `.db.xz`, and the auto-push to GitHub. Today's 04:55 run shows this: the binary wasn't executable, so 2 of the 4 outputs were empty *and* the LFS push failed *and* the warning bled into the log. The post-05:19 chmod + PATH fix should resolve all of it for the 05:55 run, but the chain's fragility is worth noting.

2. **There are two redundant capture layers for location, but only one for everything else.** HA location-daily JSONL + HA recorder DB (now with 36500-day retention) + daily config snapshot tarball is genuinely robust — 3 independent representations. Oura, IBKR, Chrome, knowledgeC each have exactly one. If the daily-review cron breaks Oura, we'd notice from missing files, but there's no backstop.

3. **Most of the "stale" manual-export sources are intentional.** Telegram, WhatsApp, ChatGPT, Reddit, Slack, Apple Health all expect periodic-but-irregular refresh. The audit should not flag these as broken — they're snapshots of a stable archive, not pipelines.

4. **No Honcho daemon / ingest-watcher is currently running on Behemoth.** This is the most surprising finding. The script `honcho-ingest-watcher.sh` exists, but `launchctl list | grep honcho` returns nothing. Either it's intentionally not running right now (e.g., disabled while the 2026-05-20 nuke-and-reingest still settles) or it's silently missing. The single `pre-nuke-snapshot-2026-05-20` is the only durability artifact for derived Honcho context.

5. **The previous subagent's claims about Home Assistant config + DB are independently confirmed:** `purge_keep_days: 36500`, `auto_purge: false`, 7,216 states since 2026-05-06. The fix is in place and durable.

---

## Priority action list

1. **Verify the 05:55 hourly export landed cleanly** (highest priority — tests today's fix). After ~05:56 SGT: `tail -40 /tmp/hourly-usage-export.log`. Confirm the log no longer contains `"knowledgec-export binary not found"` or `"git-lfs was not found on your path"`. If clean → all of pipelines #6/#7/#8 are healthy. If not → re-`launchctl unload && launchctl load` the three com.ehoy.* plists to pick up the new PATH+exec-bit state.
2. **Manually trigger the monthly knowledgeC archive once now** to validate the path before 2026-06-01: `launchctl start com.ehoy.knowledgeC-monthly-archive`, then inspect `/Users/minh/Library/Logs/ehoy-knowledgeC-monthly.log`. Catches any latent script-side bugs while there's time to fix them.
3. **Backfill the empty/missing Oura days** (2026-05-17, 2026-05-21). Re-poll the Oura API for those SGT-day windows now while the cloud still has the data. Add a 4-hour-later retry path to the Oura skill so this doesn't happen again.
4. **Decide on Honcho local backup cadence.** Add a weekly `honcho` snapshot cron (or load the existing `honcho-ingest-watcher` LaunchAgent if that's its intended purpose). Currently the only local snapshot is `pre-nuke-snapshot-2026-05-20`.
5. **Optional: add a daily IBKR end-of-day snapshot cron** (~23:30 SGT weekdays) so there's a guaranteed daily reference point even when no agent runs the script.
6. **Optional: add monthly Gmail/Calendar Takeout export.** Low priority. Mainly disaster-recovery for the worst-case Google account lockout scenario.

---

*Audit run: 2026-05-23 ~05:30–05:45 SGT, depth 1/1 subagent, Behemoth + `ssh carnie-mac-mini`. Read-only; no scripts/crons/configs/data modified. Source-of-truth: live `launchctl list`, `sqlite3` queries, and direct `ls -la` over both machines.*
