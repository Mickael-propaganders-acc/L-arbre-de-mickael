# Task #00000635: Rearrange phone screen according to usage patterns

## Slack Thread

Thread: https://menhguin.slack.com/archives/C0ABMV03NJF/p1776758122700569
Channel: C0ABMV03NJF | thread_ts: 1776758122.700569

## Context

Sparked by the Oura sleep widget / Pocket AI battery conversation (Apr 21, 2026).
Minh realized the home screen could be more usage-driven instead of
ad-hoc. (Original `current-homescreen-2026-04-21.png` snapshot was deleted
2026-04-28 — was just a visual reminder, captured layout below.)

**Current layout (as of Apr 21, 2026):**
- Top row: Weather (Rio) + Photos
- App folders: Archive / Social / Health / Utilities / Sg / Watch-TV / Games / Music & Watch
- Bottom widget: Oura activity chart
- Dock: X, Wallet, Slack, Google Keep

## Prompt

Rearrange iPhone home screen + lock screen based on actual usage patterns.

**Data sources for usage patterns:**
1. iOS Screen Time → Settings → Screen Time → See All App & Website Activity
   → "Most Used" tab. Export or screenshot top-20 apps by daily/weekly time.
2. Cross-reference with app *launch frequency* (not just time) — some quick-
   glance apps (Slack, Wallet) have low time but high launches. Screen Time
   shows "Pickups" per app.
3. Consider time-of-day patterns — morning apps vs night apps.

**Design principles:**
- Dock = highest-frequency launches (already decent: X, Wallet, Slack, Keep).
- Home screen widgets = passive glanceable data (weather, sleep, Oura).
- Top-half apps = high-frequency, one-tap access.
- Folders = lower-frequency grouped by category (current folder structure
  seems fine).
- Consider adding Apple Health sleep widget (from the conversation that
  sparked this task) on home or lock screen.
- Lock screen widgets: clock + sleep + maybe calendar/weather.

**Deliverable:** Updated home screen + lock screen layout. Optionally
document rationale in a short note in this folder if the reasoning is
non-obvious.

## Verification

- [ ] Screen Time "Most Used" top-10 apps are ≤1 tap from home screen (no
      folder-digging for daily-used apps).
- [ ] Lock screen shows sleep duration (Apple Health widget) since it was
      the immediate trigger.
- [ ] Updated screenshot saved to this folder (`homescreen-after.png`) if
      visual comparison is wanted (optional — the textual layout in
      Context section is the canonical "before").

## Progress

### 2026-04-21 01:03
**Created** from Slack thread. Current homescreen snapshot saved.

### 2026-04-28
**Snapshot deleted** as part of repo cleanup — was just a reminder, not load-bearing.
