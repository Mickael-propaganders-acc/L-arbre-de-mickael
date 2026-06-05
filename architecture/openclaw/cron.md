# OpenClaw Cron Best Practices

*Last verified: 2026-04-03*

Conventions and gotchas for the OpenClaw cron system (delivery format, retry semantics, context overflow prevention).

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

### Announce queue infinite retry (2026-02-13)

**Status:** active
**Symptom:** Same message delivered to Slack 25+ times. Gateway degraded.
**Affects:** Any recurring cron using `delivery.mode: "announce"`.

**Mechanism:** Announce delivery failed (e.g., lowercase channel ID `c0acd2bu01x` instead of `C0ACD2BU01X`). The announce queue has no retry limit or backoff — it retries every ~10s forever until gateway restart.

**Workaround (immediate):**
```bash
# Edit ~/.openclaw/cron/jobs.json to remove the offending entry
openclaw gateway restart  # Clears in-memory queue
```

**Prevention:**
- Never use `delivery.mode: "announce"` for recurring crons
- Always use UPPERCASE Slack channel IDs
- Use `delivery.mode: "none"` + have the agent post to Slack directly

**Obsolescence signal:** If OpenClaw adds a retry limit / exponential backoff to the announce queue, this entry can be removed.
