# Pocket AI

*Last verified: 2026-04-21*

Pocket AI is a wearable voice recorder + transcription/summary service. This doc covers the **physical device + app-side management** (pairing, reset, power, swaps, replacement). For the **API** (search, recordings, webhooks, transcripts), see the `pocket-ai-custom` skill at `~/.openclaw/workspace/skills/pocket-ai-custom/SKILL.md`.

> **[CUSTOM]** This file documents the custom Pocket webhook processor pipeline (`~/.openclaw/pocket-webhooks/`) and Slack-summaries integration. See [custom-scripts-and-crons.md](custom-scripts-and-crons.md) for the full registry of all custom scripts and configs.

**Vendor:** heypocketai.com · docs.heypocketai.com · community.heypocketai.com · support: `hey@heypocket.com`
**App:** "Pocket AI" (iOS / Android)
**API key (1Password):** `op://Personal - Safe/ajcq4p4f5737otw2d46uagvrue/credential`
**Webhook processor path:** `~/.openclaw/pocket-webhooks/` (`received/` → `processed/`)
**Slack summaries channel:** `C0ABMV03NJF` (carnie-the-carnifex)

> **Key mental model:** The device is a dumb mic + Bluetooth uploader. Almost all state lives app-side and cloud-side. Subscription, API key, and recordings are tied to the **purchase email**, not the device — device swaps are seamless as long as you sign into the app with the same email.

---

## Hardware Controls

The Pocket has **one physical button** (the side button). Every gesture is via that one button:

| Gesture | Action |
|---------|--------|
| **Short press** (while on) | Start / stop recording (beep + LED turns amber) |
| **Press & hold 5 seconds** | Power on ↔ power off toggle |
| **Triple-click, then press & hold** | Hardware reset / factory reset (see Reset section) |

### LED reference

| LED state | Meaning |
|-----------|---------|
| 🔵 Blinking blue | Ready to pair |
| 🔵 Solid blue | Paired / idle (on, not recording) |
| 🟡 Solid amber | Recording |
| 🟢 Green / pulse | Charging |
| 🔴 Blinking red | Hardware reset in progress (triple-click entry) |
| Off (dark) | Powered off |

### Power off

Hold side button **5 seconds** → LED goes dark. Same gesture to power back on (hold 5s → blinking blue = ready).

Notes:
- When idle and paired (solid blue), device is in low-power standby — you don't *have* to power it off between uses unless you want max battery savings or privacy assurance.
- There is **no always-on wake word**. The only way to record is an explicit short press. Physical off is the definitive "not capturing" state.
- Power off before anything sensitive (private convo, bathroom, therapy, etc.) if you're worried about accidental button presses or pocket-dial-style captures (the mic in Call mode is ultra-sensitive).

---

## Pairing / Device Swap

### State layering

| Layer | Holds |
|-------|-------|
| **Device** | Firmware, ephemeral audio buffer (pre-upload), Bluetooth bond token to phone |
| **App (phone)** | Account login, pairing record, upload queue, sync state |
| **Cloud** | All recordings + transcripts + summaries, API key, webhook config, settings, voice print |

Account-scoped things (API key, Pro plan, historical recordings, webhook config) survive device swaps automatically. The spare just binds to the same account.

### Recommended swap recipe (empirically reliable, 2026-04-21)

Pairing was **inconsistent** on the first few attempts. The reliable recipe Minh found:

1. **Hardware-reset the old device** (if it still powers on): triple-click side button → LED blinks red → keep holding side button until red blinking stops → release when LED returns to breathing blue. This is the factory reset — clears the device-side Bluetooth bond.
2. **Fully exit the Pocket app** (swipe away from iOS app switcher, don't just background it).
3. **Settings → Device → Reset Device** *inside the app* when you reopen it — this clears the app-side pairing record (effectively the "unpair" button, which doesn't exist by that name in the UI).
4. **Phone Settings → Bluetooth → Forget any "Pocket" entries** at the OS level. This is explicitly recommended in Pocket's own troubleshooting docs and prevents the phone from trying to re-establish a stale bond.
5. **Power on the spare** (hold side button 5s → blinking blue = pairing mode).
6. **Open the Pocket app** — it should detect the new device. Select it, let it pair (solid blue = done).
7. **Firmware update** if prompted — spares often ship on older firmware.
8. **Test**: do a short test recording (single short press), confirm it uploads and appears via the API or in the app.

> **Why the "Reset Device" button is the unpair button:** Pocket's app doesn't expose an explicit "unpair"/"forget" control on the Device screen. Only *Reset Device* appears. This effectively clears the app-side bond and is the correct path when the old device is dead/unreachable. The official docs confirm this is the intended flow when the app is in a weird state with the paired device.

### Hardware reset procedure (summary)

Per official docs (`docs.heypocketai.com/docs/getting-started/troubleshooting`):

> Triple-click the side button (LED blinks red), immediately press and hold the side button until the red blinking stops, then release when the LED returns to breathing blue.

Use when:
- Pairing is stuck (solid blue but app doesn't advance)
- Device is in a bad state
- Prepping to unpair before a swap

### Confirming the swap worked

- Open the Pocket app → Device screen should show the new device (check firmware version — it'll differ from the old one's)
- Do a test recording (short press while device is idle / solid blue — LED should go amber + beep)
- Watch `~/.openclaw/pocket-webhooks/received/` for a new webhook JSON (the webhook fires after cloud-side processing — may take a minute or two)
- Historical recordings should be untouched (search API still returns them)

---

## Warranty & Replacement

**1-year limited warranty** from original delivery date (source: heypocket.com warranty page). Covers defects in materials/workmanship under normal use.

| Covered | Not covered |
|---------|-------------|
| Mic failure | Water damage |
| Button failure | Drops / physical abuse |
| Bluetooth chip dead | Cosmetic wear |
| Battery not charging | Out-of-warranty age |
| Firmware bricking | |

**RMA process:**
1. Email `hey@heypocket.com` with order number + purchase email + diagnostics.
2. They'll troubleshoot → issue prepaid shipping label (US/CA/UK only).
3. Repair/replace/refund at their discretion.
4. Turnaround: ~1-2 weeks typically.

**Out-of-warranty service:** They *may* offer repair/replacement for a fee — email for an estimate.

**Just buy a new one:**
- Current price: **$129** (launch special $99, regular $199)
- Supported regions: US, CA, UK, EU, AU, NZ, Sweden
- Delivery: ~3–7 business days in US
- Sign in with the same email → inherits Pro plan + API key + recordings automatically

**Spare strategy (Minh):** After destroying two devices in rapid succession (Apr 2026 — one washing-machine incident + one other), consider keeping a second spare proactively. $99–$129 is cheap insurance vs the cost of downtime (lost meeting capture). The swap itself takes under 5 minutes end-to-end.

---

## Troubleshooting Quick Reference

| Symptom | First try |
|---------|-----------|
| Can't sign in / OTP missing | Check spam; resend after 30s |
| Device won't turn on | Charge 30 min, try different cable/adapter, then hold 5s |
| Pairing stuck on solid blue (app doesn't advance) | Hardware reset (triple-click + hold) + force-close app + retry |
| Can't see Pocket in app | Toggle phone BT off/on, grant BT permission, ensure blinking blue |
| Recordings don't start on press | Check firmware update not running; restart device (5s off / 5s on) |
| Summaries not syncing | Ensure BT + Wi-Fi on, disable VPN, disable Android battery optimization for Pocket |
| Call mic too sensitive (Call mode) | Stop recording and switch back to Conversation mode after the call |

Full vendor troubleshooting: https://docs.heypocketai.com/docs/getting-started/troubleshooting

---

## Related

- **Skill:** `pocket-ai-custom` — API search, recordings, transcripts, MCP config
- **Webhook processor:** `~/.openclaw/pocket-webhooks/` — drop-in JSON → summarize → post to Slack
- **MCP server (Pocket-hosted):** `https://public.heypocketai.com/mcp` — optional alternative to direct API for Claude Desktop/Code
