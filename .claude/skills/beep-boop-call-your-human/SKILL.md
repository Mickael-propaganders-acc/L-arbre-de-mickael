---
name: beep-boop-call-your-human
description: Notify your human across platforms/devices. Use when blocked and need async attention, task is done and needs confirmation, handing off to another agent, or any async human contact. Central hub for all agent→human notification flows.
---

# Beep Boop Call Your Human 📢

Central notification spec. All agent→human notification references point here. One place to configure flows, sounds, and channels.

---

## When to Notify

- **Blocked:** You need input/approval to continue
- **Done:** Task complete, needs confirmation
- **Urgent update:** Something time-sensitive happened
- **Handoff:** Passing work to Minh or another agent

## When NOT to Notify

- Routine progress (just log to Slack thread)
- Things that can wait for next heartbeat/check-in

---

## Notification Channels

### 1. Slack (all agents — primary)

Post to the active task thread or relevant channel.

**CC local (Slack MCP):**
```
mcp__claude_ai_Slack__slack_send_message(channel="<channel_id>", text="[BLOCKED] #446: Need input on X", thread_ts="<thread_ts>")
```

**Carnie (OpenClaw):** Uses the `message` tool with `channel=slack`.

### 2. Local System Beep (macOS local agents only)

For immediate attention when Minh is at the machine:

```bash
# Double beep = "come look at this"
# Uses osascript beep (plays whatever the user's current system alert sound is)
osascript -e 'beep 2'
```

Use double-beep when blocked, done, or something broke.

### 3. Future Channels (not yet configured)

- **macOS notification center** — `osascript -e 'display notification "msg" with title "Agent"'`
- **iPhone push** — via OpenClaw node notifications (when node connection works)
- **Email** — via Resend skill (for non-urgent, longer-form)

---

## Notification Pattern

1. **Write the context first** — update task file / Slack thread with what you need
2. **Then notify** — beep / ping / alert
3. **Then decide** — continue unblocked parallel work, or stop if fully blocked

---

## Customization

Edit this file to change beep sounds (`/System/Library/Sounds/` has options), add channels, or set priority rules.
