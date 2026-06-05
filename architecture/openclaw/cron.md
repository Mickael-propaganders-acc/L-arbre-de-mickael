# OpenClaw Cron Best Practices

## Delivery Format

```json
"delivery": { "mode": "announce", "channel": "slack", "to": "C0ACD2BU01X" }
```

- `channel` = channel **TYPE** (`"slack"`, `"telegram"`) — NOT a channel ID
- `to` = target channel/user ID
- **Wrong:** `"channel": "C0ACD2BU01X"` ← puts ID where type goes → "delivery target is missing"

## Self-Delivery (since 2026-02-27)

Cron results are self-delivering. Do NOT manually relay cron results — creates duplicates.

## Recurring Crons: Avoid `announce` Delivery

Use `delivery.mode: "none"` + have the agent post to Slack itself. Never use `"announce"` for recurring crons — the announce queue has no retry limit or backoff. If delivery fails (e.g., wrong channel ID case), it retries every ~10s forever until gateway restart.

## Context Overflow Prevention

Raw Slack JSON from `message read` is ~80% redundant metadata (blocks, bot_profile, icons). Fetching 3-4 threads into one context blows the 200K token limit. Fix: spawn sub-agents per thread — never fetch raw thread content into the orchestrator's context.

## Troubleshooting

### Announce Queue Infinite Retry

**Symptom:** Same message delivered to Slack 25+ times. Gateway degraded.

**Root cause:** Announce delivery failed (e.g., lowercase channel ID `c0acd2bu01x` instead of `C0ACD2BU01X`). No retry limit — retries every ~10s forever.

**Immediate fix:**
```bash
# Edit ~/.openclaw/cron/jobs.json to remove the offending entry
openclaw gateway restart  # Clears in-memory queue
```

**Prevention:**
- Never use `delivery.mode: "announce"` for recurring crons
- Always use UPPERCASE Slack channel IDs
- Use `delivery.mode: "none"` + have the agent post to Slack directly
