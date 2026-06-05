# Google Chrome on Behemoth

*Last verified: 2026-05-30*

Chrome-specific config + observed behavior on Minh's MacBook Pro 14" M5 (24 GB RAM, macOS 26 Tahoe).

Companion to `setup.md` (general MBP setup) and `mods.md` (system-wide tweaks). See `../custom-scripts-and-crons.md` for any Chrome-side automation.

## Version

Chrome 148.0.7778.179 (stable channel, auto-updates via menu when launched).

Google Updater LaunchAgents *can* be removed without breaking Chrome — Chrome updates itself when it's running. Currently kept (low-risk cruft):

- `~/Library/LaunchAgents/com.google.GoogleUpdater.wake.plist`
- `~/Library/LaunchAgents/com.google.keystone.agent.plist`
- `~/Library/LaunchAgents/com.google.keystone.xpcservice.plist`
- `/Library/LaunchAgents/com.google.keystone.agent.plist` (system-wide)
- `/Library/LaunchAgents/com.google.keystone.xpcservice.plist` (system-wide)
- `/Library/LaunchDaemons/com.google.GoogleUpdater.wake.system.plist` (system-wide)
- `/Library/LaunchDaemons/com.google.keystone.daemon.plist` (system-wide)

## Memory & Battery Settings (applied 2026-05-30)

Both live at `chrome://settings/performance`.

### Memory Saver: ON, mode = Balanced

Sleeps inactive tabs, releasing their renderer process RAM back to the OS. Wake-up cost is one page reload when you click back (form state + scroll position preserved). Pinned tabs and tabs with active media, recent input, or unsaved form data are auto-protected.

| Mode | When tabs sleep | Suits |
|------|-----------------|-------|
| Moderate | Only under explicit memory pressure | Light tab users (<10 tabs) |
| **Balanced** *(picked, also Chrome default)* | After hours of inactivity, adaptive on memory use | Tab visitors who don't flip between tabs often — "visit then forget" pattern |
| Maximum | After tens of minutes of inactivity, regardless of pressure | Tight tab rotators with very fast hardware |

Rationale for Balanced on this machine: Minh's pattern is "open tabs, don't switch back often." Maximum's tens-of-minutes timer would cause repeated reloads on tabs revisited a couple hours later, which feels disruptive. Balanced still drops the long tail to ~0 MB after hours — it just doesn't churn the recently-visited set.

Override per-tab: right-click tab → "Keep tab active" to pin against sleeping.

### Energy Saver: ON, "when unplugged"

Throttles background JS timers, animations, and video frame rates when running on battery. On wall power, full performance returns. Other option ("only at 20% battery") was rejected — by 20% the budget is already burned.

### Manual eviction / inspection

`chrome://discards` — shows live vs. discarded tabs, lets you manually evict.

## Extensions

15 installed (down from 20 during 2026-05-30 cleanup — ones replaced by ehoy tooling were removed).

Extensions matter for RAM because **each non-trivial extension spawns its own renderer + service worker process(es)** independently of tabs. The pre-cleanup 20-extension count alone contributed an estimated 1–1.5 GB of background process RAM. Re-audit periodically; budget ~50–150 MB per extension when deciding whether to keep one.

To audit: `chrome://extensions` — disable any not used in the last month before uninstalling, to confirm nothing breaks.

## Why "4 tabs" can be 4–6 GB

A note for future-Minh's sanity (and for any agent looking at a Chrome RAM scan):

Chrome is a multi-process sandboxed app, not a single tab renderer. Even 4 active tabs typically spawn ~15–25 processes:

- 1 browser/main process (~600 MB) — UI, network stack, autofill, sync, history
- 1 GPU process (~200 MB) — compositor, WebGL, GPU command buffers
- N renderer processes (one per site origin due to Site Isolation; ads/iframes spawn additional)
- ~6 utility processes (~500 MB total) — network service, audio, storage, NaCl
- 1 service worker per extension (15 here → ~1 GB background)

Plus modern web apps (Gmail, Slack-as-tab, Figma, Notion) are full SPAs with 10–50 MB of parsed JS each + their own V8 heap that doesn't release back to OS easily.

Practical floor: empty Chrome with extensions ≈ 1 GB. "Normal" 4-tab session ≈ 2–3 GB. Tab-heavy day ≈ 5–8 GB. None of this is a leak; it's the design.

## Known Issues

- **Ghost RAM after extension removal** — when extensions are uninstalled, the existing renderer/service-worker processes don't always get reaped until Chrome is fully restarted. If RAM looks bloated after a cleanup, ⌘Q Chrome and relaunch.
- **`renderer-client-id` keeps growing across a session** — Chrome assigns monotonically increasing client IDs to renderer processes. After hours of use, IDs in the 400s+ are normal. Not a leak; just an accounting detail.

## Related

- 2026-05-30 RAM/battery cleanup pass: see `cleanup-2026-05-30.md` in this folder for the full audit + actions taken.
- For Chrome extension management as part of the ehoy migration, see (forthcoming).
