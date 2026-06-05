---
name: remindme-custom
description: "Set reminders and schedule notifications. Use when: user says 'remind me to [X] [time]', 'set [N] alarms tomorrow', 'add to todo + reminder tmr', 'remake them for tmr + add new task + reminder', 'ping me about', 'don't let me forget', or any request to be notified about something at a future time. Also use when a new task has a due date and needs a cron reminder + calendar event, or when postponing a task with an existing reminder."
metadata: {"openclaw":{"emoji":"⏰"}}
---

# Remind Me

Natural language reminders that fire automatically. Uses OpenClaw cron tool directly — no shell scripts needed.

## Usage

Just ask naturally:
- "Remind me to pay for Gumroad later today"
- "Remind me to call mom tomorrow at 3pm"
- "Remind me in 2 hours to check the oven"

## How to Create Reminders

**Use the `cron` tool directly.** Do NOT use the shell scripts (legacy).

### Step 1: Create or link a task in ehoy/tasks/todo.csv

For **distinct actionable reminders** (things that are actual tasks/deliverables), ensure a corresponding task exists in `ehoy/tasks/todo.csv`:
- Check if a matching task already exists (grep by keyword)
- If not, create one with the next available ID, appropriate category, and due date matching the reminder
- Include the task ID in the cron job name/message for cross-referencing

**Skip task creation for:**
- Soft follow-ups ("remind me to resume that discussion")
- Contextual nudges ("remind me to check on X")
- Anything that's a prompt to continue existing work rather than a new deliverable

### Step 2: Create a Slack cron job

Use `cron add` with an isolated agentTurn job that delivers to `#automations`:

```
cron add:
  job:
    name: "Reminder: <message>"
    schedule:
      kind: "at"
      at: "<ISO-8601 timestamp>"
    payload:
      kind: "agentTurn"
      message: "⏰ Reminder for Minh: <message>. Send this reminder to Slack #automations (C0ACD2BU01X) using the message tool."
    sessionTarget: "isolated"
    delivery:
      mode: "none"
```

**⚠️ CRITICAL: Do NOT use `delivery: mode: "announce"`.** It is broken — consistently fails with "cron announce delivery failed". Always use `mode: "none"` and have the prompt itself instruct the agent to post via the `message` tool.

### Step 3: Google Calendar event

**Every cron-based reminder also gets a 15-minute calendar slot** on the appropriate Google Calendar. This gives a phone notification alongside the Slack delivery.

**Personal reminders** → `minh1228@gmail.com`:
```bash
gog calendar add minh1228@gmail.com \
  --summary "⏰ <message>" \
  --from "<ISO-8601 start time>" \
  --to "<ISO-8601 start + 15 min>" \
  --description "<context, task ID reference, etc.>" \
  --reminder "popup:15m" \
  --force
```

**Work reminders** (HUD, recruiting, anything `project=hud`) → `minh@hud.so`:
```bash
GOG_KEYRING_PASSWORD=test gog calendar add minh@hud.so -a minh@hud.so \
  --summary "⏰ <message>" \
  --from "<ISO-8601 start time>" \
  --to "<ISO-8601 start + 15 min>" \
  --description "<context, task ID reference, etc.>" \
  --reminder "popup:15m" \
  --force
```

- **Duration:** 15 minutes by default (just a notification slot, not a real block)
- **Reminder:** `popup:15m` (phone notification 15 min before)
- **For recurring reminders:** Use `--rrule` flag instead of creating multiple events

### Step 4 (KIV — not yet implemented): Apple Reminders

Future addition once `remindctl` is installed on MacBook:
- **Apple Reminders via `remindctl`**: For reminders that should sync to iPhone (lock screen, badges, Siri). Best for personal errands and anything you want native iOS notifications for.

### Key Rules

1. **Slack delivery — where to post:**
   - **Personal reminders** → `#automations` (C0ACD2BU01X)
   - **Work reminders** → reply in the Slack thread where the conversation happened (use `threadId`). This avoids disturbing coworkers with notifications in the main channel. If no thread context exists, use `#automations` as fallback.
   - **CRITICAL FORMAT:** `channel` = channel TYPE (e.g. `"slack"`), `to` = target channel ID (e.g. `"C0ACD2BU01X"`). Do NOT put channel IDs in the `channel` field.
2. **Google Calendar — which calendar:**
   - **Personal** → `minh1228@gmail.com`
   - **Work (HUD)** → `minh@hud.so` (auth: `-a minh@hud.so`, requires `GOG_KEYRING_PASSWORD=test`)
3. **Timezone:** Minh is currently PST (UTC-8) while in SF. Convert all times to ISO-8601 with appropriate offset. Check USER.md for current timezone.
4. **Include context:** Write the reminder text so it makes sense when it fires (include why/what)
5. **Task sync:** Reference task IDs in reminder messages when applicable
6. **No separate log file.** `cron list` + Google Calendar are the source of truth.

### Recurring Reminders

```
cron add:
  job:
    name: "Recurring: <message>"
    schedule:
      kind: "cron"
      expr: "<cron expression>"
      tz: "America/Los_Angeles"
    payload:
      kind: "agentTurn"
      message: "⏰ Recurring reminder for Minh: <message>. Send this to Slack #automations (C0ACD2BU01X) using the message tool."
    sessionTarget: "isolated"
    delivery:
      mode: "none"
```

## Time Parsing

**Relative:** "in 5 minutes", "in 2 hours", "in 3 days"
**Shortcuts:** "later today" → 17:00, "tonight" → 20:00, "tomorrow" → 09:00
**Absolute:** "tomorrow at 3pm", "next Monday at 2pm", "Feb 15 at 9am"
**Dates:** "2026-01-15 14:30"

Always convert to ISO-8601 with current timezone offset.

## Managing Reminders

```
cron list          — see all pending jobs
cron remove <id>   — cancel a reminder
```

When removing a reminder, also check if the corresponding todo.csv task should be updated (cancelled, postponed, etc.).
