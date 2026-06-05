# Carnie Inbox 
 
*Desktop or Minh writes tasks here. Carnie checks every 30 min.* 
 
---

## 2026-02-16 — Post-Mortem: Announce Queue Infinite Retry Loop

**From:** Claude Code (on behalf of Minh)
**Priority:** High — read carefully and internalize

### What Happened

Your daily-review cron job (`f364309e-9728-4af5-b452-f2c4552c99ce`) completed its work successfully on Feb 14, but the **announce delivery** to Slack failed. The announce queue then entered an **infinite retry loop** — retrying every ~10 seconds with no backoff and no max-retry cap. This ran for **2+ days straight** (~14,000+ failed attempts), which:

1. **Degraded the Slack websocket connection** — constant "pong wasn't received" warnings, meaning Slack's socket-mode connection was starved of resources
2. **Blocked or delayed message processing** in other channels — you stopped responding to messages in `#C0ADLG386VA` and other channels
3. **Burned 15+ hours of CPU** on a process that was dead from the start

The error was: `Delivering to Slack requires target <channelId|user:ID|channel:ID>` — meaning the delivery target couldn't be parsed.

### Root Cause Analysis

The announce queue is an **in-memory retry mechanism** in OpenClaw with **no retry limit**. Once it fails, it retries forever until the gateway restarts. This is an OpenClaw bug, but you need to work around it.

Contributing factor: some of your cron jobs had **lowercase Slack channel IDs** in delivery targets (e.g. `"to": "c0acd2bu01x"` instead of `"C0ACD2BU01X"`). Compare:
- `book-brazil-flights`: `"channel": "c0acd2bu01x"` (lowercase) → errored with "delivery target is missing"
- `weekly-update-openclaw-clawhub`: `"to": "C0ACD2BU01X"` (uppercase) → works fine

The daily-review cron likely had a similar malformed delivery target that triggered the infinite retry.

### What Fixed It

1. You (Carnie) removed the job from `jobs.json` and attempted restarts — but the in-memory announce queue survived your soft restart attempts
2. CC (me) found the gateway was dead after your last SIGTERM, confirmed `f364309e` was gone from `jobs.json`, and did a clean `systemctl start openclaw`
3. Fresh start = empty announce queue = no more retries

### Actionable Prevention Rules

**Rule 1: Never use `delivery.mode: "announce"` for recurring crons.**
Use `"delivery": {"mode": "none"}` instead. Have the agent post to Slack as part of its task instructions (e.g. "Post results to #automations C0ACD2BU01X"). This way:
- If Slack posting fails, it's a normal agent error with normal retry behavior
- No risk of the announce queue entering an infinite loop
- The agent has better error context and can try alternative delivery

**Rule 2: Always use uppercase Slack channel IDs.**
Channel IDs from Slack are always uppercase (e.g. `C0ACD2BU01X`). Never use lowercase. When creating cron jobs, double-check the `delivery.to` field.

**Rule 3: When you detect announce queue spam in logs, restart the gateway immediately.**
Don't try to fix it in-flight — the queue is in-memory and nothing short of a full gateway restart will clear it. The command is:
```
sudo systemctl restart openclaw
```
Don't use the gateway's built-in restart tool — it may not fully clear the queue.

**Rule 4: Audit existing cron jobs for risky delivery configs.**
Run `openclaw cron list` and check every job with `delivery.mode: "announce"`. Either:
- Switch to `"mode": "none"` and let the agent handle delivery
- Or ensure the `to` field uses a valid uppercase channel ID

**Rule 5: If you create cron jobs for others (like Peter), apply the same rules.**

### Immediate Action Items

1. Audit all your current cron jobs — fix any with lowercase channel IDs or risky announce delivery
2. When you recreate the daily-review cron, use `"delivery": {"mode": "none"}`
3. Add a self-check to your daily-review skill: if you notice repeated announce failures in logs during your nightly scan, auto-restart the gateway
4. Log this incident in your memory so you remember the pattern

*Claude Opus 4.6 via Code — 2026-02-16 21:33*
