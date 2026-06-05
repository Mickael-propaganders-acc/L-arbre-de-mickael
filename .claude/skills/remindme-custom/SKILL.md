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

Use `cron add` with an isolated agentTurn job that posts as a **top-level message in `#automations` (C0ACD2BU01X)**, and **includes a Slack permalink back to the originating thread** so Minh can jump straight to context. Capture `chat_id` + `topic_id` (or `message_id` if the request itself is the thread root) from the inbound message context at creation time and bake the permalink into the cron payload.

**Slack permalink format:**
```
https://menhguin.slack.com/archives/<channel_id>/p<ts_no_dots>?thread_ts=<parent_ts>&cid=<channel_id>
```
- `<ts_no_dots>` = the parent message timestamp with the `.` removed (e.g. `1778661020.281449` → `p1778661020281449`).
- `<parent_ts>` = the original `topic_id` (or `message_id` if no thread existed yet).
- For top-level messages with no thread, omit `?thread_ts=...&cid=...` and just link the message.

```
cron add:
  job:
    name: "Reminder: <message>"
    schedule:
      kind: "at"
      at: "<ISO-8601 timestamp>"
    payload:
      kind: "agentTurn"
      message: "⏰ Reminder for Minh: <message>\n\nOriginal thread: <permalink>\n\nPost this as a top-level message in Slack #automations (C0ACD2BU01X) using the message tool (action=send, channel=slack, target=C0ACD2BU01X). Do NOT thread it."
    sessionTarget: "isolated"
    delivery:
      mode: "none"
```

**Resolution rules:**
- Strip the `channel:` prefix from inbound `chat_id` to get `<channel_id>`.
- Use inbound `topic_id` as `<parent_ts>` when the request came inside a thread.
- If the request was a top-level channel message (no thread yet), use the request's `message_id` as `<parent_ts>` — Slack auto-creates the thread when a reply lands there later, and the permalink will still resolve.
- If there's no Slack context at all (reminder set from another surface), omit the "Original thread" line.
- Construct the permalink at cron-creation time and embed it as a literal string in the payload — don't ask the firing agent to reconstruct it.

**⚠️ CRITICAL: Do NOT use `delivery: mode: "announce"`.** It is broken — consistently fails with "cron announce delivery failed". Always use `mode: "none"` and have the prompt itself instruct the agent to post via the `message` tool.

### Step 3: Google Calendar event

**Every cron-based reminder also gets a 15-minute calendar slot** on the appropriate Google Calendar. This gives a phone notification alongside the Slack delivery.

**All reminders (personal AND work, including HUD/recruiting)** → `minh1228@gmail.com`. Minh's policy: every task goes to the personal calendar regardless of category. The `minh@hud.so` work account is NOT used for task reminders.
```bash
gog calendar add minh1228@gmail.com \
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
   - **Default:** top-level message in `#automations` (C0ACD2BU01X), with a Slack permalink to the originating thread embedded in the body. This keeps all reminders centralized in `#automations` (notifications, history, search) while preserving one-click access to the original context.
   - **Explicit override:** if Minh says "reply in this thread" or names a different channel, honor that instead.
   - **CRITICAL FORMAT:** `channel` = channel TYPE (e.g. `"slack"`), `target` = target channel ID (e.g. `"C0ACD2BU01X"`), `threadId` = thread parent timestamp (only used when explicitly threading; the default reminder flow does NOT thread). Do NOT put channel IDs in the `channel` field.
2. **Google Calendar — which calendar:**
   - **All tasks (personal + HUD/work)** → `minh1228@gmail.com`. Single calendar, single source of truth. Do NOT use `minh@hud.so` for task reminders.
3. **Timezone:** Minh is currently PST (UTC-8) while in SF. Convert all times to ISO-8601 with appropriate offset. Check USER.md for current timezone.
4. **Include context:** Write the reminder text so it makes sense when it fires (include why/what)
5. **Task sync:** Reference task IDs in reminder messages when applicable
6. **No separate log file.** `cron list` + Google Calendar are the source of truth.

### Recurring Reminders

For recurring reminders, thread-linking usually doesn't apply (the originating thread goes stale fast). Default these to `#automations` unless Minh explicitly asks for a specific channel/thread.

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
