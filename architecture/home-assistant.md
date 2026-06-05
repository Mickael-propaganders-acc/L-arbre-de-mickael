# Home Assistant

*Last verified: 2026-05-22*

Real-time data bus for physical-world sensors (phone location, Oura ring health data, network presence) running as native Python HA Core on Carnie Mac Mini.

> **[CUSTOM]** This file documents custom HA setup (native Core, Oura REST sensors, location webhook automation). See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

## Overview

**[CUSTOM]** Home Assistant runs as native Python Core (`hass`) via virtualenv — not a standard HA install method (most users run HAOS or Container). Migrated from Docker/Colima on 2026-04-04 to eliminate VM overhead (saved 3.7 GB).

Home Assistant (HA) runs as native Python Core (`hass`) on the Mac Mini via a virtualenv at `~/homeassistant/`. Migrated from Docker/Colima on 2026-04-04 (saved 3.7 GB). It serves as a real-time data bus for physical-world sensors: phone location, Oura ring health data, network presence, and (eventually) smart home devices in Singapore.

**Role in the stack:** Real-time dashboard, automation triggers, and unified API for physical-world data. NOT the canonical data archive — ehoy-data is the source of truth for historical data.

## Architecture

```
iPhone (HA Companion App)
    ↓ location, battery, sensors
    ↓ Local WiFi (at home) OR Tailscale (away)
Mac Mini (native hass process, port 8123)
    └── ~/homeassistant/bin/hass -c ~/.homeassistant
            ↓ REST API
OpenClaw (Carnie) ← queries via HA skill + curl
            ↓
ehoy-data/raw/home-assistant/ (location logs, snapshots)
```

## Access

| What | Value |
|------|-------|
| **Internal URL** | `http://192.168.0.47:8123` (Mac Mini LAN IP, configured in `homeassistant.internal_url`) |
| **External URL** | `http://100.67.86.52:8123` (Tailscale tailnet IP, configured in `homeassistant.external_url`) |
| **Local URL** | `http://localhost:8123` (for agents on the Mac Mini) |
| **API Token** | Stored at `~/.config/home-assistant/config.json` |
| **Config dir** | `~/.homeassistant/` |
| **Virtualenv** | `~/homeassistant/` (Python 3.14 — some integrations require manual `pip install`; see Known Issues) |
| **Process** | `hass` (managed by launchd: `org.homeassistant.core`) |
| **Owner account** | `menhguin` (is_owner) |

Both URLs were set explicitly in `configuration.yaml` on 2026-05-17. Without them, HA falls back to autodiscovery via SSDP, which fails on macOS and leaves the Companion app unable to negotiate URL preferences.

## Zones

| Zone | Coordinates | Radius | Notes |
|------|-------------|--------|-------|
| Home (default) | 1.3387, 103.8509 | implicit | **Gem Residences, 1 Lorong 5 Toa Payoh, Singapore 319456.** Inherits from `homeassistant.latitude/longitude`. Moved from SF/Pickwick to SG on 2026-05-05 after relocation. |
| HUD Office | 37.7854, -122.4067 | 100m | 800 Market St, SF. Passive zone. Kept for return-trip context. |
| Pickwick Hotel | 37.7831, -122.4067 | 100m | Old SF home. Passive zone, marker only for travel logs. |

## Sensors

### Phone (HA Companion App)
- `device_tracker.minhs_iphone_17_pro_max` — GPS location, zone state
- `sensor.minhs_iphone_17_pro_max_battery_level` — battery %
- `sensor.minhs_iphone_17_pro_max_battery_state` — charging state
- `sensor.minhs_iphone_17_pro_max_geocoded_location` — reverse-geocoded address
- `sensor.minhs_iphone_17_pro_max_connection_type` — WiFi/cellular
- `sensor.minhs_iphone_17_pro_max_ssid` — connected WiFi name
- `sensor.minhs_iphone_17_pro_max_location_permission` — should be "Authorized Always"
- `sensor.minhs_iphone_17_pro_max_steps` — cumulative daily steps
- `sensor.minhs_iphone_17_pro_max_distance` — cumulative daily distance (m)
- `sensor.minhs_iphone_17_pro_max_floors_ascended` / `_descended`
- `sensor.minhs_iphone_17_pro_max_average_active_pace`
- `person.menhguin` — derived from device_tracker, shows zone name

**[CUSTOM]** mobile_app integration doesn't expose `state_class` on these sensors by default, which means they get *no* long-term statistics. Worked around with a `homeassistant.customize:` block in `configuration.yaml` (added 2026-05-18) that sets `state_class: measurement` on battery/storage/pace and `state_class: total_increasing` on steps/distance/floors. Verified working in HA 2026.5.1 — if a future HA release ignores `customize:` for state_class, switch to template-sensor wrappers.

### Oura Ring (REST sensors polling Oura API via PAT)

**[CUSTOM]** 18 REST sensors polling Oura Cloud API via PAT, configured directly in `configuration.yaml`. Custom integration — not a standard HA add-on. PAT is hardcoded in 7 places in the config file.

**Auth:** Personal Access Token (PAT) stored in 1Password (`Personal - Safe / Oura PAT`). Hardcoded in `~/.homeassistant/configuration.yaml` (7 instances). Also in `.env.op` as `OURA_API_TOKEN` for the daily review cron.

⚠️ **PAT deprecation:** Oura announced PATs would be deprecated by end of 2025. As of April 2026, PATs still work. If deprecated, migrate to OAuth2 (OAuth app credentials retained in `Personal - Safe / Oura OAuth Application`). Previous OAuth flow had a self-destruct bug where the refresh script killed the gateway — see `scripts/archived/oura_refresh_token.sh.bak` for context.
- `sensor.oura_readiness_score` — daily readiness (0-100)
- `sensor.oura_sleep_score` — daily sleep score (0-100)
- `sensor.oura_activity_score` — daily activity score (0-100)
- `sensor.oura_heart_rate` — latest HR (bpm)
- `sensor.oura_steps` — daily steps
- `sensor.oura_temperature_deviation` — body temp deviation (°C)
- `sensor.oura_temperature_trend` — temp trend deviation (°C)
- `sensor.oura_total_sleep` — total sleep (hours)
- `sensor.oura_spo2_average` — blood oxygen %
- `sensor.oura_breathing_disturbance` — breathing disturbance index
- `sensor.oura_stress_summary` — stress level (stressful/normal/restored)
- `sensor.oura_recovery_time` — recovery time (hours)
- `sensor.oura_stress_time` — stress time (hours)
- `sensor.oura_hrv_balance` — HRV balance score
- `sensor.oura_sleep_balance` — sleep balance score
- `sensor.oura_resting_hr_score` — resting HR score
- `sensor.oura_recovery_index` — recovery index score
- `sensor.oura_body_temperature_score` — body temp score

**Note:** Oura sensors also pulled by `oura-analytics` skill in the daily-review cron. Both now use the same PAT (from 1Password). HA sensors are for real-time; daily-review is the canonical daily data pipeline. Consolidation scheduled for May 8, 2026 (cron: `resolve-oura-data-duplication`).

## Automations

### Location Change Logging (webhook-based)

**[CUSTOM]** Custom HA automation that logs all zone transitions to a local webhook receiver. Not a default HA feature.

- Trigger: `person.menhguin` state changes (zone transitions)
- Action: POST to `http://localhost:18080/webhook/location-change` → receiver writes to `~/homeassistant/location-events.jsonl`
- Status as of 2026-05-18: automation registered but **rarely fires in production** (the receiver log has 2 test events from 2026-04-06 and nothing since). Zone transitions in real life don't trip the trigger condition reliably — likely because the `person` entity goes `not_home` → `not_home` between different non-home positions, never producing a state change. **Use `ha-location-archive.sh` (next section) as the primary location archive**; this webhook flow is legacy.

### Daily Location Archive (history-based)

**[CUSTOM]** Added 2026-05-18 in response to the ~May 8–17 silent-Companion outage. Pulls the full *history* of `device_tracker.minhs_iphone_17_pro_max`, `person.menhguin`, and the geocoded location sensor for the prior SGT day from HA's REST API and writes one JSONL event per state change to `ehoy-data/raw/home-assistant/location-daily/YYYY-MM-DD.jsonl`. Independent of recorder retention.

See [`custom-scripts-and-crons.md`](custom-scripts-and-crons.md#ha-location-archivesh) for full script details. Schedule: 02:00 SGT daily via `com.carnie.ha-location-archive`.

### Hourly Push to ehoy-data

**[CUSTOM]** Added 2026-05-19 — the location-daily JSONL files and config snapshots were being *written* to disk correctly but never *committed + pushed* to ehoy-data. The Behemoth hourly-sync cron (`com.ehoy.hourly-usage-export` at :55) only handles Chrome/app-usage/screen-state on the MBP — it can't see Carnie's HA files. So Carnie needs its own parallel sync.

New cron `com.carnie.hourly-data-sync` runs `/Users/minh/local/bin/carnie-hourly-data-sync.sh` at :15 every hour. Pulls origin/main first (to absorb Behemoth's :55 push), stages `raw/home-assistant/` and `raw/oura/daily/` with **per-source fail-isolation** (a failure in one source path does *not* block the others — each `git add` is in its own subshell with `set -e`), commits with a descriptive message, pushes.

Fail-isolation matters because: prior incidents had Oura folder permission glitches block the entire archive flow. Now if Oura breaks, HA archives still get committed and vice versa.

See [`custom-scripts-and-crons.md`](custom-scripts-and-crons.md#carnie-hourly-data-syncsh) for the full script + schedule details.

## Boot Chain

1. **hass** — launchd (`org.homeassistant.core`) starts native HA process on boot
2. **Webhook receiver** — **[CUSTOM]** launchd (`com.carnie.ha-location-webhook`) runs `~/homeassistant/location-webhook.py` on port 18080. Listens for the HA zone-change automation; currently mostly silent (see Automations note).
3. **Daily location archive** — **[CUSTOM]** launchd (`com.carnie.ha-location-archive`) at 02:00 SGT daily. Snapshots GPS history to `ehoy-data/raw/home-assistant/location-daily/`. Added 2026-05-18.
4. **Daily config snapshot** — **[CUSTOM]** launchd (`com.carnie.ha-daily-backup`) at 04:00 SGT daily. Tars `~/.homeassistant/` (minus logs) to `ehoy-data/raw/home-assistant/YYYY-MM-DD_HH.MM.SS±ZZZZ.config-snapshot.tar.gz`. Added 2026-05-17.
5. **Hourly ehoy-data sync** — **[CUSTOM]** launchd (`com.carnie.hourly-data-sync`) at :15 every hour. Pulls origin/main, stages `raw/home-assistant/` + `raw/oura/daily/` with per-source fail-isolation, commits + pushes. Added 2026-05-19 after discovering the HA archives were being written but never pushed (uncovered when Carnie staged `2026-05-18.jsonl` in `/tmp/` during a rebase cleanup and lost it to a Mac reboot at 22:16 SGT 2026-05-19 — the file was on disk, just not yet committed).

### Restart Commands
```bash
# Preferred: graceful restart via API (reloads config without losing state)
curl -X POST -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/services/homeassistant/restart"

# Hard restart via launchd (only if API is unresponsive)
launchctl kickstart -k gui/$(id -u)/org.homeassistant.core

# Check if running
pgrep -fl hass
launchctl list | grep homeassistant
```

### Config Check (always run before restart after edits)
```bash
curl -s -X POST -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/config/core/check_config" | jq
# Expect: { "result": "valid", "errors": null, "warnings": null }
```

## Recorder & Retention

**[CUSTOM]** As of 2026-05-17, the recorder is configured for *effectively-infinite* retention with explicit hardening against the failure modes that caused the ~May 8–17 silent-data-loss incident. (Earlier drafts of this doc anchored the outage at "May 12" — that was the IAH-airport-WiFi-thrash event that *terminated* the last successful Companion push, not the start of the silence. Mode A's broken-URL condition had existed for weeks prior; May 12 is just when the cached route finally died. The data-retention issue is independent: under the old `purge_keep_days: 10`, anything older than ~10 days was being deleted daily regardless of the Companion outage.)

```yaml
recorder:
  purge_keep_days: 36500   # 100 years. HA schema rejects 0; this is the practical "never".
  commit_interval: 5       # 5s vs default 1s — 5x less SSD write amplification.
  auto_purge: false        # Disable the daily purge job entirely.
```

**Why this is non-default:** HA's `purge_keep_days: 10` default is calibrated for the median deployment (Raspberry Pi + microSD card, where 10-year retention would write-amplify the flash to failure within ~18 months). On a Mac Mini SSD with explicit data-hoarding intent, the default was silently destroying historical data on a rolling 10-day window for the entire pre-May-17 lifetime of this install. Setting `purge_keep_days: 36500` + `auto_purge: false` retains everything indefinitely; the daily snapshot cron (`com.carnie.ha-daily-backup`) provides catastrophic-loss insurance against schema corruption.

**Current DB floor (as of 2026-05-19):** oldest surviving state is `2026-05-06 20:21 UTC`. The May 17 fix caught data going back ~11 days; anything before that was already lost to the rolling purge. Verify with: `sqlite3 ~/.homeassistant/home-assistant_v2.db "SELECT datetime(MIN(last_updated_ts), 'unixepoch') FROM states;"`

**Growth math:** ~0.16 MB/day at idle; ~5–15 MB/day with active phone + Oura. At 10 MB/day × 100 years = ~350 GB. Mac mini SSD has 460 GB. If the DB ever crosses ~5–10 GB, runtime queries will slow noticeably — lever to pull at that point is either (a) `recorder.purge` service with a hand-picked `keep_days`, (b) per-entity `exclude:` for high-churn entities (`last_update_trigger`, `audio_output`, etc.), or (c) migration to Postgres via `db_url:`.

## Long-Term Statistics (LTS)

**[CUSTOM]** Hourly aggregations (min/mean/max + optional sum) of numeric sensors, persisted in the `statistics` + `statistics_meta` tables. **Completely independent of recorder retention** — LTS survives `recorder.purge`, schema rebuilds, and `auto_purge: true`. Default-on in HA, but only for sensors with `state_class` set.

**Enablement 2026-05-18:** Added `state_class` to all 17 numeric Oura REST sensors and (via `homeassistant.customize:` override) to 7 iPhone mobile_app sensors. Result: **24 sensors total** now have indefinite hourly history.

State class taxonomy used:
- `measurement` — instantaneous gauge values (scores, percentages, temperatures, heart rate)
- `total_increasing` — cumulative counters that reset to zero (steps, distance, floors)
- (None) — categorical text values (e.g. `stress_summary`: stressful/normal/restored)

Why this matters operationally: even if a recorder purge is reintroduced or the DB is rebuilt from a backup, LTS gives you per-sensor hourly history forever — enough to reconstruct activity patterns, sleep trends, and battery health for any historical period. The ~May 8–17 Companion outage lost ~9 days of location pushes; the rolling `purge_keep_days: 10` default lost months of pre-May-6 recorder data on top of that. Under LTS, equivalent future loss would still retain hourly aggregates for all 24 sensors.

## Known Footguns (operational)

### Don't stage files in `/tmp/` for "restore later" (2026-05-19)

**Symptom:** A file Carnie wrote on disk earlier in a session is gone after Mac reboot.
**Mechanism:** macOS wipes `/tmp/` on every reboot. If Carnie moves untracked files there as a staging area during a rebase/merge cleanup with the intent to restore them after the merge completes, *any* reboot in between (auto-update, manual restart, kernel panic) deletes them silently.
**Workaround:** Use `/var/tmp/` (survives reboots) or `~/.local-trash/` (in the user's home, fully persistent) as the staging area instead. Or commit untracked files to a `wip/` branch before reorganizing.
**Specific incident:** Carnie staged `raw/home-assistant/location-daily/2026-05-18.jsonl` + the May-19 config snapshot + 7 Oura folders to `/tmp/ehoy-data-preserved/` at ~20:00 SGT. Mac auto-rebooted at 22:16. Restored from HA recorder (re-running the archive scripts) by 22:50. Lossy for the May-19 04:00 SGT config snapshot specifically (replaced with a 22:47 one — same config tree, different timestamp); zero loss for the JSONL.

## Known Issues

### "Unsupported installation method" warning (2026-05-22)

**Status:** active — expected, accepted, not fixing.
**Symptom:** HA Repairs surfaces a `Warning · Reported by Home Assistant Core Integration` titled "Unsupported installation method." Body: *"This system is using the Core installation type, which has been unsupported since Home Assistant 2025.12. To continue receiving updates and support, migrate to a supported installation method."*
**Affects:** Any native-venv (`hass` from pip) HA install on/after 2025.12. All four supported types (HAOS, Supervised, Container, Core) — only the first three remain officially supported; Core was dropped in 2025.12.

**Mechanism:** HA project deprecated the bare-Python install path in 2025.12. They still ship the `homeassistant` PyPI package (so `pip install --upgrade homeassistant` keeps working and integrations keep loading), but no longer accept bug reports tied to Core installs and reserve the right to drop a hard dependency that's painful to satisfy outside their managed envs (specific Python version, system lib, add-on-only integration).

**Why we're on Core anyway:** Deliberately migrated *to* native Core on 2026-04-04 from Docker/Colima. The whole point was killing VM overhead — saved 3.7 GB RAM/disk by not running Colima + a Linux VM + Docker just to host one Python process. Our use case (real-time sensor bus: 18 Oura REST sensors, iPhone Companion, no Zigbee/Z-Wave hardware, no add-on store usage) doesn't need anything Supervisor-only. Container would be the lightest "supported" option but reintroduces the exact VM overhead we removed.

**Workaround:** Ignore the Repairs entry. Keep pinning `homeassistant` upgrades in the venv and watching release notes for Core-incompatible changes (e.g. a Python version bump we can't satisfy on macOS, or a new mandatory dep that's container-only).

**Migration trigger (when to revisit):** Switch to **Container** (Docker via Colima or Docker Desktop) if any of:
- A release ships a hard dependency that won't install cleanly in the venv on macOS
- We add Zigbee/Z-Wave/Matter hardware that needs the add-on store or Supervisor
- An integration we actually want becomes add-on-only

HAOS-in-a-VM is not the move — heaviest footprint and we don't need the full appliance experience.

**Obsolescence signal:** This entry is stale if (a) HA reverses the Core deprecation, or (b) we migrate to Container/HAOS — in either case the Repairs warning disappears on next HA restart.

### Silent iPhone Companion Outage (2026-05-12 — 2026-05-17)

**Status:** resolved 2026-05-17 23:27 SGT, hardened against recurrence 2026-05-18.
**Symptom:** HA dashboard showed `person.menhguin` stuck at Houston coords (lat 29.99, lon -95.34) for 5 days while Minh was actually in Singapore. iPhone Companion app appeared open and "working" but pushed zero data. Daily reviews started flagging Houston as stale on May 7; full silence May 13–17.
**Error (iOS Console.app):** `Push registration failed: NSURLErrorDomain Code=-1001 "The request timed out" ("outOfTime")`. 431 failed background webhook POSTs over 5 days.
**Affects:** HA Companion 2026.4.0 on iOS 18.x, all iPhone-sourced entities (`device_tracker`, all sensors prefixed `sensor.minhs_iphone_17_pro_max_*`, `person.menhguin`, `notify.minhs_iphone_17_pro_max`).

**Mechanism (revised 2026-05-18 after May 18 recurrence forced a re-diagnosis):** Two *independent* failure modes were conflated in the initial postmortem. They have different triggers, different fixes, and only one of them was actually fixed by the May 17 work.

*Mode A — broken/stale Companion route (root cause of the May 12–17 silence, fixed May 17):*
The iOS Companion app caches its server URL locally and only refreshes it from HA's API config endpoint on handshake. HA's `configuration.yaml` had *no* `internal_url` and *no* `external_url` set, so HA advertised nothing — the Companion was running indefinitely off whatever URL was cached at initial app setup (almost certainly the LAN IP `192.168.1.171` from before the home router's DHCP pool shuffled the Mac mini to `192.168.0.47`). With one hardcoded stale URL and no advertised fallback, the moment the phone left a working route (May 12 IAH airport WiFi thrash + low battery aborted the last successful push), the Companion had nothing to retry against. iOS classified subsequent attempts as `outOfTime`/`-1001` and killed each background task. Carnie's contemporaneous early-May VPS-fallback incident briefly took the Mac mini off-tailnet too, but that was incidental compounding — the route would still have been broken once Carnie returned to tailnet, because the Companion had no idea the *correct* URL existed.

*Mode B — iOS background-task starvation (not actually fixed; recurred May 18):*
Independent of any URL config, iOS will kill the Companion's background sensor-enumeration loop when the phone hits the stress combo {low battery (≤35%) + Not Charging + long idle}. The app process can still handshake; it just stops collecting/pushing. From HA's side this looks identical to mode A (sensors silent, no pushes), but the phone *isn't trying to push anywhere* — URL config doesn't matter. This is the entire mechanism of the May 18 ~16h silence (00:12 SGT → 16:00 SGT): tailnet ping from Mac mini to iPhone returned 44ms via direct LAN, the route was demonstrably alive, but the Companion was simply asleep. Foreground app-open kicked it within seconds and battery jumped 35% → 80% (the battery sensor had also been silent through ~9h of overnight charging).

**Workaround at runtime (both modes):** Open the HA Companion app to foreground for 5–10s. For mode A this lets the Companion refresh its cached URLs from HA's now-advertised config; for mode B this resets iOS's background-task budget. The recovery looks identical from outside.

**Hardening (applied 2026-05-17/18):**
- *Mode A fix (May 17 23:30 SGT):* Added explicit `internal_url: "http://192.168.0.47:8123"` and `external_url: "http://100.67.86.52:8123"` to `configuration.yaml`. HA now advertises both URLs in API responses; the Companion picks them up on next handshake and has two fallback routes (LAN + tailnet). Won't recur unless both routes break simultaneously.
- *Mode B detection (May 18):* Added an iPhone-staleness check to the daily-review cron (Phase 3 step 9 in `crons/daily-review.md`). If `device_tracker.minhs_iphone_17_pro_max.last_updated` OR `sensor.minhs_iphone_17_pro_max_battery_level.last_updated` is > 12h old at review time, the freshness flag fires inside 🚩 Flags. Mode B can't be fixed from HA's end (it's iOS-internal background-task policy), so detection within ~8h is the realistic ceiling. Minh explicitly preferred inline-in-daily-review over a separate cron alert.
- *Data persistence (May 17/18, orthogonal to either mode):* `recorder.purge_keep_days: 36500` + `auto_purge: false` so future silent windows don't lose data forever; `com.carnie.ha-location-archive` daily JSONL snapshot of GPS history independent of recorder; `com.carnie.ha-daily-backup` full config + DB snapshot to ehoy-data; `state_class` enabled on 24 numeric sensors → LTS captures hourly history even through future outages.

**Obsolescence signal:**
- *Mode A* can be downgraded to stale if a future audit confirms the Companion app has both URLs cached and the YAML config still has them defined — i.e. the fix is durable. Already confirmed working: May 17 23:30 fix → May 18 00:12 first healthy push.
- *Mode B* can be downgraded if a future iOS Companion version handles background-task starvation gracefully (e.g. queues failed POSTs locally and retries on foreground regardless of gap length, or uses BackgroundTasks framework with reasonable budget). Test: kill the app, drop battery to <30% Not Charging, leave idle for 4h — if entities update within 60s of next foreground launch *and* battery sensor age tracks real time during the idle window, the underlying bug is fixed.

### Python 3.14 Missing `aioesphomeapi` (2026-04-04 — 2026-05-17)

**Status:** resolved 2026-05-17 via `pip install aioesphomeapi` in the HA venv.
**Symptom:** HA logs show `ModuleNotFoundError: No module named 'aioesphomeapi'` on every restart. Cascade-fails the setup of `usb`, `bluetooth`, and `default_config` integrations.
**Affects:** HA core ~2026.4.x — ~2026.5.1 on the Python 3.14 venv at `~/homeassistant/`.
**Mechanism:** Python 3.14 is newer than HA's `requirements_all.txt` was tested against. The `usb` integration imports `serialx.platforms.serial_esphome`, which imports `aioesphomeapi`. The latter wasn't pinned as a transitive dep so it never got pulled during the initial install. `usb` failing then cascades to `bluetooth` (which depends on `usb`) and `default_config` (which depends on both).
**Workaround:** `/Users/minh/homeassistant/bin/pip install aioesphomeapi`, then restart HA. Pulled `aioesphomeapi==45.0.3`, `noiseprotocol==0.3.1`, `tzlocal==5.3.1` transitively.
**Obsolescence signal:** If a future HA release pins `aioesphomeapi` in its requirements or removes the implicit dependency from `usb/serial_proxy_stub.py`, this entry stops applying. Test: blow away the venv and reinstall HA; if usb/bluetooth start cleanly without the pip install, remove this.

### Oura Numeric Sensor `ValueError: 'unavailable'` Crash (~2026-05-17 09:28 SGT)

**Status:** resolved 2026-05-17 via `availability:` template + return-`none`-on-empty pattern.
**Symptom:** HA crashed at 09:28 SGT on 2026-05-17 with `ValueError: Sensor sensor.oura_total_sleep has device class 'None', state class 'None' unit 'hours' and suggested precision 'None' thus indicating it has a numeric value; however, it has the non-numeric value: 'unavailable' (<class 'str'>)`. HA stayed down ~14h until the next manual restart.
**Affects:** HA REST sensors with a numeric `unit_of_measurement` whose `value_template` falls back to the literal string `'unavailable'` when the upstream API returns empty data. Originally hit `oura_total_sleep`; `oura_temperature_deviation` was structurally identical and would have hit it next.
**Mechanism:** HA validates that any sensor with a numeric unit must return a number or `None`. The Oura template originally returned the *string* `'unavailable'` (lowercase, looks fine in text rendering but is not a sentinel HA understands). On the morning of 2026-05-17 the Oura API returned empty `data` for `daily_sleep` and the string fallback fired, throwing the ValueError mid-update and bringing down the entire entity registry update cycle.
**Workaround:** Restructured all Oura sensors with numeric units to use the proper HA pattern:
```yaml
value_template: "{{ value_json.data[0].some_field if value_json.data else none }}"
availability: "{{ value_json.data is defined and value_json.data | length > 0 }}"
```
Returning `none` (Jinja literal, becomes Python `None`) is the canonical "no value" signal; the `availability:` template marks the sensor as `unavailable` cleanly without breaking the numeric contract.
**Obsolescence signal:** N/A — this was a config bug, not an HA bug. The fix is structural and won't regress unless someone hand-edits a template to return a string fallback again.

### Recorder Dirty-Shutdown Signature (ongoing background noise)

**Status:** monitor.
**Symptom:** On every restart, HA logs `WARNING (Recorder) [homeassistant.components.recorder.util] The system could not validate that the sqlite3 database at ... was shutdown cleanly` followed by `Ended unfinished session (id=N from <prior start timestamp>)`.
**Mechanism:** macOS launchd's default termination signal (`SIGTERM`) gives processes 5s before `SIGKILL`. Recorder's clean-shutdown routine (flush WAL, commit, close DB) takes longer than 5s when the DB is mid-statistics-cycle, so the WAL is left dirty. HA self-recovers on the next start (replays the WAL) but the warning is logged each time.
**Workaround:** None needed. The DB is consistent after WAL replay; the warning is noise.
**Obsolescence signal:** If launchd is upgraded to give the process a longer grace period (or the HA plist is changed to add `ExitTimeOut: 30`), the warning should disappear. Worth doing for cleanliness if it's ever bundled with other plist changes.

### DNS Race on Cold Boot (2026-04-03)

**Status:** stale (resolved by Docker→native migration on 2026-04-04).
**Symptom:** Oura REST sensors show 0/unavailable for ~1 minute after restart.
**Mechanism:** Originally caused by Colima's DNS taking seconds to stabilize after boot. Now running native, DNS goes through macOS resolver directly.
**Obsolescence signal:** If `launchctl kickstart -k gui/$(id -u)/org.homeassistant.core` produces Oura sensor data within 10 seconds after restart, remove this entry. As of 2026-05-18 testing, sensors populate within 5s of restart — entry confirmed obsolete and can be deleted on next pass.

### Location Tracking Requires Tailscale External URL (2026-04-05)

**Status:** resolved — documenting for reference.
**Symptom:** HA showed "home" all day even when Minh was at the office. Device tracker had 29h-stale GPS data.
**Mechanism:** HA Companion App on iPhone had no External URL configured. When the phone left home WiFi, it lost connection to HA and stopped pushing location updates. The last-known position was cached and never refreshed.
**Fix:** (1) Installed Tailscale on iPhone, joining it to the tailnet. (2) Set HA Companion External URL to `http://100.67.86.52:8123`. (3) On 2026-05-17 also added explicit `external_url` and `internal_url` to `configuration.yaml` so the URLs are also discoverable via SSDP and the API config endpoint, not only as a per-device app setting.
**Lesson:** When debugging stale HA location data, check External URL *first*. A "fresh" timestamp with unchanged coordinates may mean the app reconnected but served its GPS cache, not a new fix.

## Data Flow Summary

| Source | Archive (ehoy-data) | Real-time (HA) | Daily Review |
|--------|---------------------|----------------|--------------|
| Oura | `raw/oura/historical/` (one-time backfill) + `raw/oura/daily/` (rolling) | REST sensors (17 numeric + 1 categorical, 15–60 min poll, LTS-enabled) | `oura-analytics` skill (daily cron) |
| GPS / zones | `raw/home-assistant/location-daily/YYYY-MM-DD.jsonl` (daily 02:00 SGT, ongoing since 2026-05-18) | `device_tracker` + `person` + geocoded sensor | Inferred via triangulation when HA is silent |
| Zone transition events (legacy) | `~/homeassistant/location-events.jsonl` (rarely fires, kept for compat) | webhook automation | — |
| Phone | included in location-daily archive | Companion app sensors (`battery_level`, `steps`, `distance`, `floors_*`, `pace`, etc. — all LTS-enabled via customize: override) | — |
| Full HA state | `raw/home-assistant/YYYY-MM-DD_HH.MM.SS±ZZZZ.config-snapshot.tar.gz` (daily 04:00 SGT, 90-day local, indefinite in ehoy-data) | `~/.homeassistant/` (config + DB + storage) | — |

## Querying from OpenClaw

```bash
# Get current location
curl -s -H "Authorization: Bearer $HA_TOKEN" "http://localhost:8123/api/states/person.menhguin"

# Get Oura readiness
curl -s -H "Authorization: Bearer $HA_TOKEN" "http://localhost:8123/api/states/sensor.oura_readiness_score"

# List all entities
curl -s -H "Authorization: Bearer $HA_TOKEN" "http://localhost:8123/api/states" | jq '.[].entity_id'
```

The `home-assistant` skill (`ha.sh`) wraps these calls. See skill SKILL.md for full reference.
