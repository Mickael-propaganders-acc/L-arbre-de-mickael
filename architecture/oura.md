# Oura

*Last verified: 2026-05-23*

Oura is the wearable + cloud platform powering most of Minh's biometric stack — sleep, readiness, HRV, activity, body temperature, blood oxygen (currently disabled for battery). This doc covers the **physical ring + app-side device state**. For the **API and analytics**, see the `oura-analytics` skill at `~/.openclaw/workspace/skills/oura-analytics/SKILL.md`. For the **real-time sensor bridge** into Home Assistant (18 scalar gauges), see `architecture/home-assistant.md`.

**Vendor:** ouraring.com · cloud.ouraring.com · `support@ouraring.com`
**App:** "Oura" (iOS / Android)
**Account:** tied to purchase email (subscription, historical data, API token bind to account, not device).
**API token (1Password):** see `oura-analytics` skill for current vault path.
**Raw daily archive:** `~/local/ehoy-data/raw/oura/daily/YYYY-MM-DD/` (7 JSON files/day, ~97 KB/day, auto-archived since 2026-04-04).
**Cloud retention:** indefinite while account is active.

> **Key mental model:** The ring is a sensor + Bluetooth sync device. All score computation, history, and processed metrics live in Oura cloud; the API and Home Assistant pull derived data from there, not the ring directly. Ring swaps preserve all history because it's account-scoped.

---

## Active Ring

| Field | Value |
|-------|-------|
| **Name** | Vilya |
| **Model** | Oura Ring 4 |
| **Generation** | 4 |
| **Color / size** | Silver, 7 |
| **Firmware** | 2.10.4 *(as of 2026-04-30)* |
| **Bootloader** | 1.0.1 |
| **Serial number** | 4016072531050753 |
| **MAC address** | a0:38:f8:6b:92:9f |

> Source of record: Oura app → Settings → Ring details. Re-check after firmware updates.

---

## Battery & Power

- **Charge ritual:** ring sits on its USB-C puck; charging LED on app side. Full charge in ~20–80 min depending on starting level.
- **Blood oxygen sensing:** **disabled** as a battery optimisation. SpO₂ is the most expensive sensor on the ring; turning it off ~doubles real-world life on Gen 4.
- **Historical battery curves:** the Oura app exposes a per-charge battery history but no aggregate "average days per charge" stat. To compute an average, archive daily snapshots of battery % from the device-detail screen or pull via API and diff over charge cycles.

### Airplane mode
"Ring airplane mode" toggle (in Ring details) cuts BLE between ring and app. Ring keeps recording locally and uploads on next pair. Useful for travel / privacy / battery preservation when phone is far away.

### Soft reset / factory reset / remove ring
All exposed in the Ring details screen:
- **Soft reset** — power-cycles ring firmware. First step for connection / sync issues.
- **Factory reset** — wipes ring-side state. Cloud history is unaffected (account-scoped).
- **Remove ring** — unbinds this ring from the app/account. Use before swapping to a new ring or selling.

---

## State Layering

| Layer | Holds |
|-------|-------|
| **Device (ring)** | Firmware, sensor buffer (pre-sync), Bluetooth bond token, battery % |
| **App (phone)** | Account login, pairing record, sync queue |
| **Cloud** | All recordings, all derived scores, settings, ring registry, API tokens |

Account-scoped things (subscription, historical scores, API token, voice/profile data) survive ring swaps automatically. A new ring just registers under the same account.

---

## Integration Points

- **`oura-analytics` skill** — Python wrappers around the v2 API. Pulls daily sleep / readiness / activity / HRV / temperature deviations.
- **Home Assistant** — 18 real-time scalar gauges (heart rate, HRV, body temp, activity score components, etc.) configured as REST sensors polling the Oura v2 API. As of 2026-05-18 all 17 numeric sensors have `state_class` set (`measurement` or `total_increasing`) → hourly long-term statistics are captured indefinitely, surviving recorder purges. The 18th sensor (`oura_stress_summary`) is categorical text and intentionally has no `state_class`. See `architecture/home-assistant.md` for the full sensor list, entity IDs, and the `availability:` template pattern used to handle empty-API-response cases without triggering numeric ValueError crashes.
- **Daily review cron** — Oura JSON dumped to `ehoy-data/raw/oura/daily/`; consumed by daily-review and finance-oura crons.
- **Honcho** — readiness / sleep deltas occasionally surface in user context as biometric anchors for energy-tier scheduling.

---

## Known Gotchas

### App "average battery life" is not exposed (2026-04-30)

**Status:** active
**Symptom:** No surface in app or cloud showing average days-per-charge across charge cycles.
**Affects:** Oura app (all platforms) and the v2 cloud API.

**Mechanism:** Oura tracks current battery % and per-charge logs but does not aggregate. Probably to avoid noisy "your battery is degrading" prompts.

**Workaround:** Snapshot battery % daily (HA has `sensor.oura_*_battery` if exposed; otherwise screenshot weekly) and diff across charge events. Pull recent battery history via the cloud endpoint when reasoning about degradation.

**Obsolescence signal:** Oura adds a battery-history view in app or exposes battery cycles in API. Re-check on major app updates.

### SpO₂ massively shortens battery life (2026-04-30)

**Status:** active (managed by user-disabled sensor)
**Symptom:** With SpO₂ enabled, battery drains noticeably faster — frequently 1.5–2 days/charge instead of 4–5.
**Affects:** Oura Ring 4 (and prior generations).

**Mechanism:** Pulse oximetry on a wearable is power-expensive (red + IR LEDs sampled across multiple sleep windows).

**Workaround:** Keep SpO₂ disabled unless investigating a specific sleep-disordered-breathing question. Re-enable for a defined evaluation window, then disable again.

**Obsolescence signal:** Oura ships a more efficient SpO₂ pipeline (already incrementally improving generation-over-generation).

### API `end_date` is inconsistently inclusive vs exclusive across endpoints (2026-05-23)

**Status:** active
**Symptom:** `daily_activity.json` and `sleep.json` archive files repeatedly land as 29-byte empty `{"data":[],"next_token":null}` while sibling files for the same day (`daily_sleep.json`, `daily_readiness.json`, etc.) have real data. Root cause of all the empty-day gaps in the 2026-05-23 audit.
**Affects:** Any caller using `?start_date=X&end_date=X` against `daily_activity` and `sleep` endpoints. The other five daily endpoints (daily_sleep, daily_readiness, daily_spo2, daily_stress) return data correctly with the same query.

**Mechanism:** Oura's REST API treats `end_date` *inclusively* for daily_sleep, daily_readiness, daily_spo2, daily_stress, but *exclusively* for daily_activity and sleep. A `?start_date=X&end_date=X` query — the obvious "one specific day" pattern — silently returns 0 items for those two endpoints while returning 1 item for the other five. The old daily-review skill used same-date queries uniformly, so 2 of 7 endpoints were systematically empty every run.

**Workaround:** Query a 2-day window `?start_date=X&end_date=X+1` and filter responses by the response's `day` field (or `bedtime_start` for the `sleep` endpoint, which carries multiple sessions). This works uniformly for all endpoints and survives any future Oura tweak in either direction. Heartrate uses ISO8601 `start_datetime`/`end_datetime` instead and is unaffected.

**Obsolescence signal:** Oura standardises end_date behaviour across endpoints. Check by running the test in `/tmp/oura_endspans.py` (or recreate: query each endpoint with start==end and confirm all return >0 items). If they all do, the workaround is no longer load-bearing; you can simplify back to single-day queries.

---

## Ring History / Swaps

*(Populate as swaps happen — model, dates, reason for swap, serial.)*

| Period | Ring | Notes |
|--------|------|-------|
| Active (current) | Vilya — Oura Ring 4, Silver size 7 | See ring details above. |

