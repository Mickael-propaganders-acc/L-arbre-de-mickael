# Home Assistant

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
| **Internal URL** | `http://192.168.1.171:8123` (Mac Mini LAN IP) |
| **External URL** | `http://100.67.86.52:8123` (Tailscale — requires Tailscale app on iPhone) |
| **Local URL** | `http://localhost:8123` (for agents on the Mac Mini) |
| **API Token** | Stored at `~/.config/home-assistant/config.json` |
| **Config dir** | `~/.homeassistant/` |
| **Virtualenv** | `~/homeassistant/` |
| **Process** | `hass` (managed by launchd: `org.homeassistant.core`) |
| **Owner account** | `menhguin` (is_owner) |

## Zones

| Zone | Coordinates | Radius | Notes |
|------|-------------|--------|-------|
| Home (default) | 37.7831, -122.4067 | 100m | Pickwick Hotel (temp SF home). Inherits from `homeassistant.latitude/longitude`. |
| HUD Office | 37.7854, -122.4067 | 150m | 800 Market St, SF. ~260m north of home. |
| Singapore Home | 1.3387, 103.8509 | 100m | Gem Residences, 1 Lorong 5 Toa Payoh, 319458 |
| Pickwick Hotel | 37.7831, -122.4067 | 250m | Passive zone (won't override home state). Marker only. |

**Zone update needed May 2026:** When Minh relocates to Singapore, move `homeassistant.latitude/longitude` to Singapore Home coords.

## Sensors

### Phone (HA Companion App)
- `device_tracker.minhs_iphone_17_pro_max` — GPS location, zone state
- `sensor.minhs_iphone_17_pro_max_battery_level` — battery %
- `sensor.minhs_iphone_17_pro_max_battery_state` — charging state
- `sensor.minhs_iphone_17_pro_max_geocoded_location` — reverse-geocoded address
- `sensor.minhs_iphone_17_pro_max_connection_type` — WiFi/cellular
- `sensor.minhs_iphone_17_pro_max_ssid` — connected WiFi name
- `sensor.minhs_iphone_17_pro_max_location_permission` — should be "Authorized Always"
- `person.menhguin` — derived from device_tracker, shows zone name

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

### Location Change Logging

**[CUSTOM]** Custom HA automation that logs all zone transitions to JSONL files via a local webhook receiver. Not a default HA feature — our own location audit trail piped to ehoy-data.

- Trigger: `person.menhguin` state changes (zone transitions)
- Action: POST to webhook receiver → `ehoy-data/raw/home-assistant/location-logs/YYYY-MM-DD.jsonl`
- Format: `{"person": "menhguin", "from": "zone", "to": "zone", "timestamp": "ISO", "latitude": "...", "longitude": "..."}`

## Boot Chain

1. **hass** — launchd (`org.homeassistant.core`) starts native HA process on boot
2. **Webhook receiver** — **[CUSTOM]** launchd (`com.carnie.ha-location-webhook`) runs `~/homeassistant/location-webhook.py` on port 18080. Custom Python script + LaunchAgent that receives HA automation POSTs and writes location logs to ehoy-data.

### Restart Commands
```bash
# Restart HA
launchctl kickstart -k gui/$(id -u)/org.homeassistant.core

# Check if running
pgrep -fl hass
launchctl list | grep homeassistant
```

## Known Issues

### DNS Race on Cold Boot (2026-04-03)

**Status:** stale (may be resolved by Docker→native migration on 2026-04-04)
**Symptom:** Oura REST sensors show 0/unavailable for ~1 minute after restart
**Mechanism:** Originally caused by Colima's DNS taking seconds to stabilize after boot. Now running native, DNS goes through macOS resolver directly.
**Workaround:** Sensors self-heal on the next poll cycle (30-sec retry). No action needed.
**Obsolescence signal:** If `launchctl kickstart -k gui/$(id -u)/org.homeassistant.core` produces Oura sensor data within 10 seconds after restart, remove this entry.

### Location Tracking Requires Tailscale External URL (2026-04-05)

**Status:** active (resolved — documenting for reference)
**Symptom:** HA showed "home" all day even when Minh was at the office. Device tracker had 29h-stale GPS data.
**Mechanism:** HA Companion App on iPhone had no External URL configured. When the phone left home WiFi, it lost connection to HA and stopped pushing location updates. The last-known position was cached and never refreshed.
**Fix:** (1) Installed Tailscale on iPhone, joining it to the tailnet. (2) Set HA Companion External URL to `http://100.67.86.52:8123`. Now the app reaches HA via Tailscale when away from home WiFi.
**Also fixed:** Home zone was initially set to 800 Market St coordinates (the HUD office) instead of the Pickwick Hotel. Corrected to `37.7831, -122.4067` (Pickwick). Home and office are ~260m apart and now properly distinguished.
**Lesson:** When debugging stale HA location data, check External URL *first*. A "fresh" timestamp with unchanged coordinates may mean the app reconnected but served its GPS cache, not a new fix.

## Data Flow Summary

| Source | Archive (ehoy-data) | Real-time (HA) | Daily Review |
|--------|---------------------|----------------|--------------|
| Oura | `raw/oura/historical/` (one-time backfill) | REST sensors (18 sensors, 15-60 min poll) | `oura-analytics` skill (daily cron) |
| Location | `raw/home-assistant/location-logs/` (ongoing) | `device_tracker` + `person` entity | — |
| Phone | — | Companion app sensors | — |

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
