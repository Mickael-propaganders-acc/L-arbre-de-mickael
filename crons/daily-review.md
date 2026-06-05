# Daily Review

> Nightly automated daily review — collect Slack threads via sub-agents, cross-reference with git/tasks, write daily note to ehoy/log/daily/, post summary to #automations. Triggered by cron at midnight local time. Execute when: cron fires daily-review, or manual trigger via 'run the daily review'. This is the source of truth for the daily review process.
>
> **Schedule:** `0 0 * * *` (midnight, daily) — Asia/Singapore
> **Delivery:** #automations (C0ACD2BU01X)

## FILE PATHS

All paths relative to workspace root (no hardcoded absolute paths — workspace may move between machines):

- **Tasks todo:** `ehoy/tasks/todo.csv`
- **Task archive:** `ehoy/tasks/done/todo-done.csv`
- **Daily notes output:** `ehoy/log/daily/YYYY-MM-DD.md`
- **External references:** `ehoy/lists/external-sources.csv`

## AGENT DISCRETION PRINCIPLE

The execution phases below are **recommendations that should be followed by default** unless the agent has a better approach for the specific day's context. If you deviate from or improve upon any step:
1. Note what you changed and why in the **Additional Notes** section of the Slack summary
2. If the deviation worked well, recommend it as a process improvement
3. This is agent-led development — the process should evolve through practice, not just top-down edits

## EDITING THIS FILE

When modifying this skill file (adding checks, fixing issues, hardening phases), **put changes inline within the relevant phase** rather than stacking new top-level sections at the beginning. The anti-pattern is accumulating "CRITICAL" / "IMPORTANT" / "NEVER FORGET" blocks at the top — this creates a preamble that grows unboundedly, competes for attention, and fragments instructions away from the phases where they actually apply. If a rule belongs to Phase 9, put it in Phase 9. If it's a general principle, add it to AGENT DISCRETION or an existing general section.

---

## EXECUTION ORDER

### Phase 0: Channel Discovery (run BEFORE everything else)

Dynamically discover ALL channels the bot can read. Do NOT use a hardcoded channel list.

1. Call the Slack API to enumerate all channels the bot is a member of:
   ```bash
   curl -sf -H "Authorization: Bearer $SLACK_BOT_TOKEN" \
     "https://slack.com/api/conversations.list?types=public_channel,private_channel&exclude_archived=true&limit=200" \
     | jq -r '.channels[] | select(.is_member == true) | "\(.id) \(.name) \(.is_shared // false) \(.is_ext_shared // false)"'
   ```
   If the response has `response_metadata.next_cursor`, paginate until all channels are retrieved.

2. Build the SCAN LIST: include every channel where `is_member=true`, EXCEPT:
   - Channels with "archived" in the name (dead channels)
   - Channels with "test" in the name (test channels)
   - The #automations channel (C0ACD2BU01X) — this is the post target, not a source of user activity
   
3. Flag Slack Connect channels (`is_shared=true` or `is_ext_shared=true`) in the scan list. These are external connections that may contain cross-org conversations. They are FIRST-CLASS data sources — do not skip them.

4. Check for DUPLICATE CHANNEL NAMES across internal and Slack Connect channels (e.g., an internal "#work-peter-bot" and a Slack Connect "#work-peter-bot" with different IDs). If found, scan BOTH but note the overlap for dedup in Phase 4.

5. Store the final scan list (channel_id, name, is_shared) for use in Phase 2.

6. Do NOT post or announce the channel list. Silent phase — just build the list and move on.

**WHY THIS EXISTS:** Prior to this phase, channel scanning was implicit and missed Slack Connect channels entirely. On Mar 28 2026, 100+ messages in #work-peter-bot (Slack Connect, C0ADLG386VA) were invisible to the daily review because only the internal channel list was used. This phase ensures every channel the bot can access is scanned, including external connections, new channels, and renamed channels — with zero manual maintenance.

---

### Phase 1: Timezone Sync (run FIRST after channel discovery)

1. Fetch Minh's Slack timezone: `curl -sf -H "Authorization: Bearer $SLACK_BOT_TOKEN" "https://slack.com/api/users.info?user=U08HLS86GJK" | jq -r '.user.tz'`
2. Compare to current OpenClaw config: read `agents.defaults.userTimezone` from config
3. If DIFFERENT: run `gateway config.patch` to update `agents.defaults.userTimezone` to the Slack value. Also update system TZ: `bash scripts/sync-timezone.sh`.
4. Store the timezone string for use in the daily review heading and daily note metadata.
5. Derive a human-readable location from the IANA timezone (e.g. America/Los_Angeles → "San Francisco area", Asia/Singapore → "Singapore", America/Sao_Paulo → "Brazil", Asia/Seoul → "Seoul"). Use best contextual guess if ambiguous.
6. Do NOT announce or post the timezone sync to Slack. Just do it silently and move on. This is because any intermediate messages will prematurely end the cron process.

### Phase 1.5: Cross-Workspace Channel Fetch (Peter's HUD Workspace)

Peter (agent) operates in the HUD Slack workspace, which Carnie cannot access directly. The primary Minh↔Peter conversation channel is `#peter-chat` (C0ADW3R47LN) in the HUD workspace.

**Method:** SSH into Peter's Mac Mini and use Peter's bot token to fetch channel history.

1. SSH to `peterbot@peters-mac-mini` and run:
   ```bash
   PETER_TOKEN=$(ssh peterbot@peters-mac-mini "python3 -c \"import json; print(json.load(open('/Users/peterbot/.openclaw/openclaw.json'))['channels']['slack']['botToken'])\"")
   ```

2. Fetch `#peter-chat` messages for the review window via SSH:
   ```bash
   ssh peterbot@peters-mac-mini "curl -sf -H 'Authorization: Bearer <PETER_BOT_TOKEN>' \
     'https://slack.com/api/conversations.history?channel=C0ADW3R47LN&oldest=<START_TS>&latest=<END_TS>&limit=200'"
   ```
   Use the same review window timestamps as Phase 2. Paginate if needed.

3. For threads with replies, fetch via:
   ```bash
   ssh peterbot@peters-mac-mini "curl -sf -H 'Authorization: Bearer <PETER_BOT_TOKEN>' \
     'https://slack.com/api/conversations.replies?channel=C0ADW3R47LN&ts=<THREAD_TS>&limit=200'"
   ```

4. Known HUD workspace users: Minh = U08KU4KTXMF, Peter = U0AEAGB58R5. Map these to their canonical names in slim format.

5. Feed the fetched messages into Phase 2's sub-agent pipeline — treat `#peter-chat` threads identically to any other channel's threads (spawn sub-agents, convert to slim format, extract quotes/decisions/reasoning).

6. Also optionally scan Peter's other HUD channels if relevant activity is detected:
   - `C08LETZ1C93` — `recruiting-admin`
   - `C0AJ1L0RWFL` — `standup-internal`
   - `C08P7EN92AD` — `sf-office`

**Graceful degradation:** If SSH to Peter's Mac Mini fails, Peter's bot token is unavailable, or the Slack API calls error out — log the failure reason and **continue the daily review without Peter's data**. This phase is additive; it must never block the rest of the pipeline.

**Note:** `#work-peter-bot` (C0ADLG386VA) in Minh's workspace is a Slack Connect channel already scanned in Phase 2 — but it mostly contains Minh→Carnie messages about Peter, not the actual Minh↔Peter conversations. Both channels should be scanned; they capture different signal.

---

### Phase 2: Data Collection [SUB-AGENTS] (CONTEXT-SAFE)

#### Timing

This cron runs at midnight (00:00) local time. You are reviewing the day that JUST ENDED — the calendar day that finished at 23:59:59 in the user's timezone. That day is "yesterday" since it's now 00:00 of the new day.

Example: If this runs at 00:00 PST on Feb 20, you review Feb 19 (00:00 PST to 23:59 PST Feb 19). Also check cross-day threads from the 48h before that might have replies within the review window.

#### Continuity Protocol

**Before collecting data**, spawn a sub-agent to read the PREVIOUS daily note (the day before the review date) from `ehoy/log/daily/`. Extract:
- The "Last covered" marker (timestamp + channel of the last message covered)
- The list of campaign permalinks already covered

Use the last covered timestamp as your START boundary instead of a hard 00:00 cutoff. This prevents gaps when sessions run late or messages spill past midnight.

**At the end of every review**, include a metadata block:
```
### Coverage
Last covered: [channel_id] [message_ts] [human-readable timestamp in user TZ]
```

**Cross-day threads:** Use a hard cutoff at the day boundary. If a thread started on a previous day and continues into the review date, note it as "continued from [date]" with a permalink to the original. Do NOT re-summarize content already covered in the previous review — only cover new replies within the review window.

#### Context Management

⚠️ RAW SLACK JSON IS HUGE. The `message read` tool returns full Slack payloads with blocks, bot_profile, icons, rich text — ~80% redundant metadata. Even with 1M context, wasting tokens on metadata is expensive and degrades retrieval quality.

RULE: **NEVER fetch raw thread content into the cron session context.** Instead:
1. Fetch ONLY top-level channel messages (to get thread_ts and reply_count)
2. For EVERY thread with replies, spawn a sub-agent with ONLY the thread_ts and channel ID
3. Sub-agents fetch thread replies via CURL (`conversations.replies`) — NOT `message read` (threadId broken for Slack). Must STRIP raw Slack JSON to SLIM FORMAT before processing:

SLIM FORMAT — extract from raw JSON, use `[ts | HH:MM TZ] Name (user_id): text`. Flag deleted users.

⚠️ TIMESTAMP CONVERSION IN SLIM FORMAT (CRITICAL):
Sub-agents MUST convert raw Unix epoch timestamps to human-readable times using shell commands. Do NOT do mental math on epoch values — Claude is unreliable at epoch arithmetic and will produce errors of 2-8 hours.

**Conversion method:** After fetching thread JSON, run a shell command to convert ALL timestamps at once:
```bash
# For each message ts, convert to user's timezone (use the IANA tz from Phase 1, e.g. $USER_TZ):
TZ="$USER_TZ" date -d @1770952275 '+%H:%M %Z'
# Or batch-convert with jq + while loop:
echo "$RAW_JSON" | jq -r '.messages[] | "\(.ts) \(.user) \(.text)"' | while IFS=' ' read -r ts user text; do
  epoch=$(echo "$ts" | cut -d. -f1)
  human=$(TZ="$USER_TZ" date -d @"$epoch" '+%Y-%m-%d %H:%M %Z')
  echo "[$ts | $human] $user: $text"
done
```

The timezone to use will be provided in the sub-agent's task instructions (from Phase 1).

Example — raw Slack JSON (DO NOT keep in context):
```json
{"user":"U08HLS86GJK","type":"message","ts":"1770952275.891369","text":"let's do this exercise","bot_profile":{"id":"...","icons":{"image_36":"...","image_48":"...","image_72":"..."}},"blocks":[{"type":"rich_text","elements":[{"type":"rich_text_section","elements":[{"type":"text","text":"let's do this exercise"}]}]}],"language":{"locale":"en"}}
```

Example — slim format (work with this):
```
[1770952275.891369 | 2026-02-13 15:31 PST] Minh (U08HLS86GJK): let's do this exercise
[1770952314.416739 | 2026-02-13 15:31 PST] Carnie (U0AAYL9L0NQ): MacBook node is disconnected again. Let me start the thread and ask Minh to reconnect:
[1770952389.560159 | 2026-02-13 15:33 PST] [DELETED] Former User (U0XXXXX): this message was deleted
```

Known users: Minh = U08HLS86GJK, Carnie = U0AAYL9L0NQ. For unknown user IDs, use the display_name or real_name from the message if available, otherwise just the ID.

Sub-agents should convert raw JSON to slim format FIRST (using shell commands for timestamp conversion), then process for quotes/decisions/reasoning. To access full message detail (reactions, attachments, etc.), sub-agents can re-read specific messages — but default to slim.

4. Sub-agents return: extracted quotes, decisions, reasoning, changes, next steps
5. You (cron agent) only work with the sub-agent summaries

This is non-negotiable. Previous runs crashed at 224K tokens by fetching threads directly.

#### Data Collection Steps

1. Determine the REVIEW DATE: yesterday's date in the user's timezone. Calculate the start and end Unix timestamps for that full day (00:00:00 to 23:59:59 in user's TZ).
2. Run the CONTINUITY PROTOCOL: spawn a sub-agent to read the previous daily note and extract the last covered marker. Use it as start boundary if available.
3. Fetch top-level Slack messages within the time window using message read for EVERY channel in the SCAN LIST (from Phase 0). ONLY top-level — do NOT fetch thread replies yourself.
4. Also check DMs (D0AB80J2KDX)
5. From top-level messages, identify every thread with reply_count > 0. Record: channel_id, thread_ts, reply_count, parent message text (just the text field).
6. CROSS-DAY THREADS: Check threads from previous 48h that might have replies within the review window.
7. For EACH thread, spawn a sub-agent via sessions_spawn. Give it:
   - Channel ID and thread_ts
   - The review date and timezone time window
   - The user's IANA timezone (from Phase 1, e.g. "America/Los_Angeles") for timestamp conversion
   - Instructions to: fetch full thread via CURL to the Slack API (NOT `message read` — broken threadId param for Slack), CONVERT all timestamps to human-readable format using `TZ=<timezone> date -d @<epoch> '+%Y-%m-%d %H:%M %Z'` shell commands (NEVER mental math), STRIP to slim format `[ts | YYYY-MM-DD HH:MM TZ] Name (user_id): text`, then: FIRST extract all Minh messages >2 sentences as verbatim quotes (preserve full text, do not paraphrase or compress). THEN extract decisions, reasoning, changes, next steps. Return a structured summary with quotes listed first.
   - ⚠️ READ-ONLY (see SUB-AGENT PROTOCOL). Any file creation happens in the main pipeline only.
   - THREAD FETCH METHOD: Use curl to call Slack conversations.replies:
     ```
     curl -sf -H "Authorization: Bearer $SLACK_BOT_TOKEN" "https://slack.com/api/conversations.replies?channel=CHANNEL_ID&ts=THREAD_TS&limit=200" | jq -r '.messages[] | "[\(.ts)] \(.user): \(.text)"'
     ```
     $SLACK_BOT_TOKEN is available as an env var (set in openclaw.json env section).
     For threads with >200 replies, paginate using the `cursor` field from the response.
     DO NOT use `message read` with threadId for Slack — it silently ignores threadId and returns channel history instead (OpenClaw bug: read->readMessages action mapping missing for Slack plugin)
   - **EXTERNAL URLS:** Extract any external URLs shared in messages (excluding Slack permalinks, GitHub commit links to ehoy/carnie-the-carnifex, and internal workspace paths). For each URL, return: the URL, a short title, the full context of why it was referenced (problem + solution + rationale — be verbose, not one-sentence), and a category (`article`, `docs`, `paper`, `tool`, `repo`, `video`, `tweet`, `reference`, etc.).
   - For threads that started before the review window: note as "continued from [date]" and only extract content within the review window
   - Known users: Minh = U08HLS86GJK, Carnie = U0AAYL9L0NQ
   - Slack workspace domain: menhguin.slack.com
   - Slack permalink format: https://menhguin.slack.com/archives/{channelId}/p{timestamp_no_dot}
8. Wait for all sub-agents to complete. Collect their summaries.

⚠️ SUB-AGENT GATE: Do NOT proceed to Phase 3 until ALL Phase 2 sub-agents have completed. Follow the gate pattern in SUB-AGENT PROTOCOL above.

⚠️ KNOWN BUG (2026-03-16): In cron isolated sessions, `sessions_yield` may terminate the session before sub-agent results return — especially on low-activity days with few sub-agents. When this happens, the yield ends the session cleanly (status "ok") but phases 3-10 never execute and no review is posted. The safe pattern is to poll `subagents list` inline with reasonable delays rather than yielding.

---

### SUB-AGENT PROTOCOL (applies to ALL phases)

All sub-agents across all phases follow these rules:

1. **Spawn via `sessions_spawn`** with `runtime: "subagent"`, `mode: "run"`.
2. **READ-ONLY:** Sub-agents must NOT write files, create documents, make git commits, or modify the repo. Their ONLY job is to run commands, read data, and return a text summary.
3. **Task description:** Include all context the sub-agent needs inline (review date, timezone, channel IDs, API tokens as env var names, known users, specific commands to run). Sub-agents have no memory of previous phases.
4. **Return format:** Sub-agents return structured text summaries. The main agent works only with these summaries — never raw API/Slack JSON.
5. **Gate pattern:** After spawning a batch of sub-agents, poll `subagents list` with reasonable delays until all complete. Do NOT use `sessions_yield` in cron sessions (see known bug above). 10-minute timeout per sub-agent — kill if stuck, wait if actively processing.
6. **Parallelism:** Sub-agents within the same phase can run in parallel when they have no dependencies on each other.

---

### Phase 3: Cross-References & Additional Data Sources [SUB-AGENTS]

**Steps 1-4** run in the main agent (no sub-agents needed):

1. Check ehoy/tasks/todo.csv for tasks created/updated/completed
2. Check ehoy/tasks/done/todo-done.csv for recently archived tasks
3. Check git log for commits by repo
4. Check structural changes (file moves/renames/creates)
4a. **Archive X/Twitter links shared during the review window.** Grep Phase 2 sub-agent results + Phase 3 step-5 calendar/notes for `https?://(x|twitter|fxtwitter)\.com/[^/]+/status/(\d+)` URLs. For each unique tweet id not already at `ehoy-data/raw/x/saved-tweets/<id>.json`:
   ```bash
   ~/local/ehoy/scripts/internal/twitter/archive-tweet.sh <tweet-url>
   ```
   *Default to single-tweet archive* (cost: ~$0.005/tweet). Only add `--with-replies` (cost: ~$0.005 per reply, viral threads can run $5+) if the day's discussion clearly hinged on the comment tree — use judgment, this is opt-in. The script is idempotent: re-archiving an existing id is a no-op, so re-running daily-review is safe. If `xurl` isn't authed locally, the script auto-SSH-fallbacks to Behemoth via Tailscale. See `architecture/x-api.md` for cost model + auth lifecycle.

**Steps 5-7** each spawn a sub-agent. They run in parallel. Follow the standard sub-agent protocol (see SUB-AGENT PROTOCOL below).

5. **Google Calendar events** — Task for sub-agent:
   ```
   Fetch calendar events for REVIEW_DATE in TIMEZONE. Run:
   gog calendar events primary --from "YYYY-MM-DDT00:00:00" --to "YYYY-MM-DDT23:59:59" --json
   Return: event title, start/end time, attendees, location, description for each event.
   ```

6. **Oura Ring biometrics** — Task for sub-agent:
   ```
   Fetch Oura health data for REVIEW_DATE and archive the raw responses.

   IMPORTANT — Oura API end_date inconsistency (verified 2026-05-23):
     - For sleep + daily_activity: end_date is EXCLUSIVE. start=X,end=X returns 0 items.
     - For daily_sleep, daily_readiness, daily_spo2, daily_stress: end_date is INCLUSIVE. start=X,end=X works.
   Across the board the safest pattern is: query a 2-day window covering REVIEW_DATE and the next day,
   then filter responses to items whose `day` field == REVIEW_DATE (or for `sleep`, whose bedtime_start
   day == REVIEW_DATE). This works uniformly for all endpoints and survives any future Oura API tweaks.
   This was the root cause of the empty `daily_activity.json` / `sleep.json` files for ~May 17-21
   discovered in the 2026-05-23 audit (`tasks/task-files/00000_data-collection-audit-2026-05-23.md`).

   STEP 1: Fetch all endpoints with REVIEW_DATE..REVIEW_DATE+1 window. Replace YYYY-MM-DD with
   REVIEW_DATE and YYYY-MM-DD_NEXT with REVIEW_DATE+1:

   for ep in sleep daily_sleep daily_readiness daily_activity daily_stress daily_spo2; do
     curl -s -H "Authorization: Bearer $OURA_API_TOKEN" \
       "https://api.ouraring.com/v2/usercollection/$ep?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD_NEXT" \
       > /tmp/oura-$ep.raw.json
   done

   Heartrate uses ISO8601 datetime params, not date:
   curl -s -H "Authorization: Bearer $OURA_API_TOKEN" \
     "https://api.ouraring.com/v2/usercollection/heartrate?start_datetime=YYYY-MM-DDT00:00:00+08:00&end_datetime=YYYY-MM-DD_NEXTT00:00:00+08:00"

   $OURA_API_TOKEN is available as an env var.

   STEP 2: Filter each endpoint to items belonging to REVIEW_DATE and archive.
   For most endpoints: keep items where `data[i].day == "REVIEW_DATE"`.
   For `sleep`: keep items where `bedtime_start` starts with "REVIEW_DATE" (catches naps + main sessions both anchored to REVIEW_DATE).
   Save the filtered JSON object `{"data": [...filtered items], "next_token": null}` to
   ~/local/ehoy-data/raw/oura/daily/YYYY-MM-DD/<endpoint>.json (create dir if needed).

   STEP 3: Sanity check before claiming success. If `daily_activity.json` or `sleep.json` end up
   empty (data:[]) but `daily_sleep` has a score for REVIEW_DATE, something's wrong — most likely
   Oura's backend hasn't aggregated yet for REVIEW_DATE. Log the anomaly and continue; a later
   backfill can recover it.

   STEP 4: Return a compact summary for the review:
   bedtime/wake time, total sleep + stages, sleep score, readiness score + key contributors,
   activity score + steps + sedentary time, stress level.
   ```

7. **Meeting recordings (scan all available sources)** — Task for sub-agent:
   ```
   Goal: surface call/meeting transcripts, summaries, action items, and
   decisions for REVIEW_DATE in TIMEZONE.

   Scan ALL available recorder sources unconditionally — do NOT treat any as
   primary/fallback. A single day can have meetings split across recorders
   (e.g. an in-person convo on Pocket + a video meeting on Read AI), so always
   query every source and merge results. Currently Minh uses:
     • Pocket AI — wearable, captures in-person + phone
     • Read AI — video meetings (Google Meet / Zoom) via Google Drive
   If new recorders (Granola, Otter, etc.) get added later, extend this list
   rather than swapping.

   STEP A — Pocket AI:
   PK=$(op read "op://Personal - Safe/ajcq4p4f5737otw2d46uagvrue/credential")

   # Pull a 2-day UTC window to catch TZ-boundary cases (recording started late
   # REVIEW_DATE local but indexed under REVIEW_DATE+1 UTC). Use REVIEW_DATE-1
   # and REVIEW_DATE+1 as the window in UTC, then filter locally.
   curl -s -H "Authorization: Bearer $PK" \
     "https://public.heypocketai.com/api/v1/public/recordings?start_date=YYYY-MM-DD&end_date=YYYY-MM-DD&limit=50"

   Filter to recordings whose start time falls inside REVIEW_DATE in TIMEZONE,
   then fetch full detail per recording:
   curl -s -H "Authorization: Bearer $PK" \
     "https://public.heypocketai.com/api/v1/public/recordings/{recording_id}"

   STEP B — Read AI (always run, regardless of Pocket result):
   gog drive search "after:YYYY-MM-DD before:YYYY-MM-DD+1" --max 20 --json
   Look for docs with meeting-like titles or "Read" in name/path. For each
   likely transcript: gog docs cat <docId>

   Merge results from all sources. Dedupe if the same meeting appears in
   multiple recorders (rare — usually one source per meeting — but possible).

   Return per recording: source (pocket|read-ai|...), title, local start time,
   duration, speaker labels, markdown summary, action items, key decisions,
   and 1-2 representative quotes.

   ⚠️ TWO CAVEATS — apply to ALL meeting recorders (Pocket, Read AI, Granola,
   and any future ones):

   1. SPEAKER ATTRIBUTION IS NOT EXACT. Diarization is heuristic — labels can
      be misassigned, merged, or split, especially when multiple people speak
      similarly, audio is noisy, or one party is on a phone. When the diary or
      narrative depends on WHO said WHAT:
        • Prefer "[per Pocket attribution] Asuka said …" over "Asuka said …"
        • When in doubt, attribute to "someone in the meeting" or describe
          content topically rather than by speaker.
        • Direct quotes are safer than attributed paraphrases.

   2. UPLOADS CAN BE DELAYED. A recording made on REVIEW_DATE may not yet be
      indexed by review time (sync lag, offline device, processing queue,
      battery dead). So "no recording for an event" does NOT mean "no meeting
      happened." This is exactly why we cross-reference multiple sources:
        • Calendar event present + no recording + Slack/messaging gap +
          location away from home/office → likely a real meeting, recording
          pending sync. Reconstruct a best-guess from calendar title,
          attendees, location, and surrounding messages.
        • "Was outside for hours, mentioned meeting someone, no messages, no
          recording yet" is a normal pattern — don't infer the meeting didn't
          happen, infer the upload is pending.
        • Mark such reconstructions explicitly: "(recording pending sync)" so
          a future run can update the narrative once the upload lands.
        • Make a best guess from the sources you DO have rather than refusing
          to reconstruct — leave room for gaps, but don't leave the day blank.

   If neither source returns anything AND no calendar/location/messaging
   signal suggests a meeting, return "No meetings or recordings for
   REVIEW_DATE" and stop.
   ```

8. **Honcho cross-session context** — Run in main agent (no sub-agent needed):
   Use Honcho tools to pull context that enriches the review. These calls are cheap (data retrieval) or moderately expensive (synthesis) — worth it for a once-daily review.

   **Medium-depth queries (data retrieval — run all of these):**
   - `honcho_context(detail='full')` — get the full user representation. Use this to ground your understanding of Minh's current priorities, patterns, and stated goals. This is the "what does Honcho know about Minh" baseline.
   - `honcho_search_conclusions(query='priorities this week')` — what has Minh been focused on recently?
   - `honcho_search_conclusions(query='decisions made recently')` — recent decisions that might explain today's activity
   - `honcho_search_messages(query='<key topic from today>', from='user', limit=5)` — for the 1-2 most significant topics of the day, search for prior context. Has he discussed this before? What did he say last time?

   Use the results to:
   - Ground the physical narrative ("Honcho says he's been focused on X — the 4-hour deep work block tracks")
   - Enrich the diary ("This is the 3rd time this week he's deprioritized admin for infra work")
   - Catch patterns the daily data alone wouldn't reveal

9. **Home Assistant location + phone data** — Task for sub-agent:
   ```
   Fetch location history and phone sensor data from Home Assistant for REVIEW_DATE.
   HA config is at ~/.config/home-assistant/config.json (contains url + token).
   
   # Load config
   HA_URL=$(python3 -c "import json; print(json.load(open('$HOME/.config/home-assistant/config.json'))['url'])")
   HA_TOKEN=$(python3 -c "import json; print(json.load(open('$HOME/.config/home-assistant/config.json'))['token'])")
   
   # Location history (zone transitions throughout the day)
   curl -s -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/history/period/YYYY-MM-DDT00:00:00?filter_entity_id=person.menhguin&minimal_response"
   
   # Device tracker (GPS coordinates history)
   curl -s -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/history/period/YYYY-MM-DDT00:00:00?filter_entity_id=device_tracker.minhs_iphone_17_pro_max"
   
   # Also check location log files for the day
   cat ~/local/ehoy-data/raw/home-assistant/location-logs/YYYY-MM-DD.jsonl 2>/dev/null
   
   Return: timestamped zone transitions (e.g. "09:15 home → HUD Office", "13:02 HUD Office → not_home (lat, lng)", "13:34 → HUD Office"), total time at each zone, and any periods where location was unknown/unavailable.

   **iPhone Companion freshness check (always run, append to return value):**
   The iOS Home Assistant Companion app silently dies in the background when iOS background-task throttles it (low battery + Not Charging is the typical trigger — see the May 12–17 and May 18 incidents documented in `architecture/home-assistant.md` § Known Issues). HA itself stays up, the dashboard looks fine, but no new pushes arrive — gap can run hours to days before noticed. Catch this every morning by querying `/api/states/` and computing age of `last_updated` for the device tracker and battery sensors:
   ```bash
   curl -s -H "Authorization: Bearer $HA_TOKEN" "$HA_URL/api/states/device_tracker.minhs_iphone_17_pro_max" \
     | python3 -c "import json,sys; from datetime import datetime,timezone; d=json.load(sys.stdin); age=(datetime.now(timezone.utc) - datetime.fromisoformat(d['last_updated'].replace('Z','+00:00'))).total_seconds()/3600; print(f'tracker age: {age:.1f}h')"
   # Same for sensor.minhs_iphone_17_pro_max_battery_level
   ```
   If EITHER age > 12h, emit a flag in the return value: `IPHONE_STALE: tracker Xh / battery Yh — Companion likely dead, ask Minh to open the HA app`. This goes into 🚩 Flags in the Slack summary so Minh sees it inline within the regular daily review (no separate cron alert — he doesn't want #automations noise).
   ```

⚠️ SUB-AGENT GATE: Wait for steps 5-9 to complete before proceeding to Phase 4. Same rules as Phase 2 gate.

### Phase 4: Categorization & Content Assembly

#### Content Principles

ehoy is an autonomous agent-first accelerator of cognition. The daily review is a FORCING FUNCTION FOR SYSTEM IMPROVEMENT, not just logging.

WHY LOGGING-ONLY (no skills/hooks for debugging):
Logging adds zero inference cost — it's format-only, applied after the fact. Skills require context switching (causes instruction conflicts). Hooks add moving parts. Simple flat logging scales with length, model capability, and complexity. Bitter lesson pilled: let retrieval handle complexity, not the logging layer.

THREE-LAYER MODEL:
1. Raw data — Slack transcripts, git history (maximally rich, ground truth)
2. AI summaries — Daily/weekly reviews (high compression, high richness)
3. Agent search flow — Grep, date filtering, eventually embeddings

WHY TEMPORAL BASE:
"Human feedback is inherently single-threaded (one typing stream). Temporal (chronological) is a natural fit for human session tracking. Even with 100x AI agents doing tasks, human responses are sequential."
"Semantic boundaries blur, timestamps don't." — Core principle: dates are ground truth, topics overlap.

WHY DENSE QUOTES:
"When his phrasing captures something — worldview, humor, insight — use extended quotes rather than paraphrase."
"The longer Minh writes, the more should be captured. Any rationale 2-3+ lines = definitely write down (preserves effort invested in explanation)."

CRITICAL — BIAS TOWARDS DETAIL:
"I should never have a case where I recall a philosophy/design decision/any dense info/feedback I already explained, and it's left out of the summary."
"Length should never take precedence over depth/context. If anything, if I'm writing really long, that means it's really important."
"Unlike task completion like code which can have instruction/context rot, context retrieval to infer human intent benefits MUCH MORE from detail over conciseness. The point of ehoy is an ENTIRE history of you, with indexable depth/usefulness/comprehensiveness as the *entire point*."

THE USPS ANALOGY:
"If logging tries to skimp to preserve tokens, the entire system is doomed to fail. Like, imagine if USPS just consciously didn't send 1% of its mail to save money. That information loss would be very bad. The illusion of comprehensiveness by leaving out important details is actually WORSE than not writing anything at all, because then you don't know there's an issue and the reasoning is lost to the void."

The point of ehoy is FAST AND COMPREHENSIVE RETRIEVAL. Things should NOT be left out on the margin just to save a few tokens. When in doubt, include it.

WHY > WHAT:
Capture the REASONING behind decisions, not just the decisions themselves. "DECIDED: X" is useless without "because Y." Minh's reasoning encodes intent that future agents need. When he explains WHY he's doing something, that's more valuable than what he's doing. Emphasize motivations, tradeoffs considered, and principles invoked.

WHY GREP TEST:
"Think of several instances/queries that this entry would be useful to retrieve for, then progressively make the queries less specific. Essentially, an abstraction redteaming."
Bonus: The grep test examples ALSO help future agents know what to search for.

#### Campaign Labels

**[FIX] — for debugging:**
RAG is superior to skills for debugging. Skills require judgment to pattern-match; debugging is an Anna Karenina problem — many ways to have bugs, often codebase quirks rather than logic errors.

When logging fixes/debugging:
- Label with [FIX] prefix
- Include sufficient quotes — usually the initial error outputs work
- Goal: future agents can pattern-match by searching for the error string
- Error messages are naturally unique identifiers — they contain the exact strings future agents will search for

**[REASONING] — for philosophy/strategy:**
When Minh thinks out loud about strategy, architecture, agent design, or life philosophy, tag the campaign with [REASONING]. These are the highest-value entries for future retrieval — they encode worldview and decision-making frameworks. A 52-message philosophy thread with zero code changes can be MAJOR impact if it shapes future direction.

**[HYPOTHESIS] — for agent predictions/theories (inline):**
When the agent makes a prediction, theory, or opinionated guess about Minh's intent, behavior, or what will happen next, tag it `[HYPOTHESIS]`. Place inline within campaign narratives or the diary section — NOT as a separate category. Hypotheses are greppable across daily notes. They subsume/coexist with [REASONING] — [REASONING] is a type of hypothesis about strategy/direction.

**[FEEDBACK] — for what actually happened vs predictions (inline):**
When recording what actually happened — especially when it differs from an earlier hypothesis or agent assumption — tag it `[FEEDBACK]`. This includes: corrections from Minh, error results, benign "this worked well" observations, and non-human feedback (metric changes, test results). Place inline after the relevant Problem/Solution. Subsumes/coexists with [FIX] — [FIX] is a type of feedback from reality (the system broke).

#### Clustering & Assembly

**Recommended clustering approach:** Use GitHub file-change clusters as the primary skeleton for campaign grouping, then cross-reference with Slack threads. Files that changed together in the same commit(s) likely belong to the same campaign. Slack threads provide the narrative context (quotes, reasoning, decisions) while git provides the structural truth of what actually changed. When a Slack thread maps cleanly to a set of file changes, merge them into one campaign. When they diverge (e.g. a discussion thread with no code changes, or a drive-by fix with no Slack discussion), treat them as separate campaigns.

1. Group by thread/campaign (a thread = one campaign unless it clearly shifts topic)
2. Assign category to each thread (Travel, Daily Review, Infrastructure, etc.)
3. Assign impact level — ONLY when something actually changed, was fixed, or produced an artifact:
   - **MAJOR** — significant decision, architecture change, or produced output (research agenda, migration, refactor)
   - **MINOR** — noteworthy change or update with smaller scope (config tweak, doc update, task reclassification)
   - **PATCH** — small fix or correction to existing thing (typo, config key, hostname rename)
   - **No label** — informational, exploratory, or query-only threads where nothing was changed/fixed/produced. These are still logged as campaigns but get no impact tag. Random queries, comparisons reviewed but not acted on, deferred explorations = no label.
   Strategic reasoning threads CAN be MAJOR if they produce a formalized artifact (research agenda, design doc, architecture decision). But "discussed X, decided nothing" = no label.
4. Sort threads by start time
5. Using sub-agent summaries, assemble each thread's breakdown:
    - Extract Problem/Solution/Changes and the REASONING behind decisions
    - Include direct quotes from Minh (already extracted by sub-agents)
    - Tag with [FIX] for debugging, [REASONING] for philosophy/strategy
    - Note files changed (cross-reference with git log from Phase 3)
    - Identify next steps

#### External References Collection

6. Collect all external URLs returned by sub-agents from Phase 2.
7. For each URL, check if it already exists in `ehoy/lists/external-sources.csv` (match by URL).
8. For NEW URLs: assign a date-prefixed ID in format `S-MMDD-NNN` (e.g. `S-0225-001` = Feb 25, first link that day). The NNN counter resets per day, starting at 001. Check existing IDs in the CSV for the same date to avoid collisions.
9. Append new entries to `ehoy/lists/external-sources.csv`. CSV columns: `id,url,title,context,category,first_referenced,daily_note`
   - `context` should be VERBOSE — capture the full problem + solution + rationale for why this link was referenced. This is not a one-liner; when Minh explains why something matters, preserve that reasoning in full.
   - `first_referenced` = the review date (YYYY-MM-DD)
   - `daily_note` = the review date (YYYY-MM-DD), for backlinking
10. For URLs that ALREADY exist in the CSV: note the existing ID for citation in the daily note. Do NOT create duplicate entries.

### Phase 5: Synthesis & Write

#### Daily Note Format

The daily note written to ehoy should include a metadata header:

```
---
date: YYYY-MM-DD
timezone: <IANA timezone from Phase 1, e.g. America/Los_Angeles>
location: <derived location, e.g. San Francisco>
---
```

#### Daily Note References Format

Every daily note should end with a References section (before the Coverage marker). Two subsections:

```markdown
## References

### Internal (Slack Threads)
- [1] https://menhguin.slack.com/archives/C08HLS8N831/p1772078065775239 — Session-notes deprecation discussion
- [2] https://menhguin.slack.com/archives/C0ACD2BU01X/p1772000000000000 — Daily review results

### External Sources
- [S-0225-001] https://example.com/article — Article title (→ lists/external-sources.csv)
- [S-0225-002] https://docs.example.com/api — API docs title (→ lists/external-sources.csv)
```

**Internal citations** `[N]`: Numbered sequentially per daily note. These are Slack thread permalinks — one per campaign/thread covered in the review. Used inline in campaign headings and thread breakdowns.

**External citations** `[S-MMDD-NNN]`: Date-prefixed IDs that match the global `external-sources.csv`. Used inline when a campaign references an external URL. The `(→ lists/external-sources.csv)` suffix reminds readers that full context lives in the central database.

If no external URLs were shared that day, omit the External Sources subsection entirely.

#### Synthesis Steps

1. Write TL;DR (decision density: DECIDED/CHANGED/CREATED/POSTPONED — include WHY for each)
2. Write **Day Context** section — synthesize from Phase 3 sub-agents:
   - **Sleep:** Oura bedtime→wake, total hours, deep + REM hours, sleep score, sleep debt vs 8h target. "Slept 4am→12:49pm (7h 6m · deep 2h · REM 1h42m · score 70 · debt -0h54m)."
   - **Calendar:** List meetings/events with times. Cross-reference with meeting recordings (Pocket / Read AI) if available — note what was discussed. If a calendar event has no recording AND other signals (location, messaging gap, surrounding context) suggest the meeting did happen, mark it "(recording pending sync)" rather than treating it as didn't-happen.
   - **Physical narrative (Sherlock mode 🕵️):** Reconstruct Minh's physical day by reasoning through the data in this specific order — the sequence matters because each layer constrains interpretation of the next:

     **Layer 1 — Skeleton (when/where):** Start with the hard anchors: Oura sleep window (bedtime→wake), calendar events (meetings, appointments), and HA zone transitions (home→office→not_home→office). This gives you the scaffolding — named time blocks with known locations. Write this out first as a bare timeline before looking at anything else.

     **Layer 2 — Digital activity overlay:** Now layer Slack message timestamps, git commits, and other digital signals onto the skeleton. Identify *gaps* — periods with no digital footprint. Each gap already has a location from Layer 1, which constrains what it could be. A 45-min gap while GPS shows stationary at office ≠ a 45-min gap where GPS shows movement to unknown coords.

     **Layer 3 — Biometric color (experimental):** Oura stress/HR/HRV data as interpretive seasoning. Elevated HR during an office gap might mean stressful meeting vs. quiet focus. Late-night stress spike + last Slack message at 1am = working late, not sleeping. This layer is experimental — use it when it adds signal, skip it when it's noise.

     **Layer 4 — Inference pass:** Now fill the gaps. You have: where he was (Layer 1), what digital traces exist around the gap (Layer 2), and how his body responded (Layer 3). Reason like a detective: what's the simplest explanation that fits all evidence? Cross-reference with calendar ("meeting at 2pm" explains the 2-3pm silence), messaging patterns, meeting recordings (Pocket / Read AI — note that recordings can lag (sync delay, offline device, dead battery) and speaker attribution is approximate, so missing recordings don't mean no meeting), and any other data sources. When a calendar event + location + messaging gap all point at a meeting but no recording is indexed yet, reconstruct from what you have and flag as "(recording pending sync)".

     **Core reasoning heuristic:** For every gap or anomaly, ask *three questions in order:*
     1. "What do I already know?" (location, timestamps, surrounding activity)
     2. "What's the simplest explanation that fits all evidence?"
     3. "What would CONTRADICT my explanation?" (if nothing contradicts, commit to it; if something does, revise)

     This heuristic is generalisable — apply it to data gaps, sensor anomalies, missing sources, surprising patterns, and meta-questions about the data itself ("why is HA only showing 4h of data?" → check install logs, today's Slack threads, known setup timeline).

     Inference confidence levels:
     - No prefix = high confidence (sleep window, confirmed zone transition)
     - "likely:" = reasonable inference from multiple signals
     - "possibly:" = single-signal guess, could be wrong

     **Worked example (Apr 3, 2026 — first day with HA):**

     Layer 1 skeleton:
     ```
     04:13-11:24  SLEEP (Oura: 6.5h, score 69)
     11:24-19:59  ??? (no HA data — installed at ~20:00)
     19:59-00:00  HOME (HA: person.menhguin = home)
     ```

     Layer 2 digital overlay:
     ```
     11:46  First Slack activity (recruiting messages) → awake, likely phone
     13:16  Chase verification thread → active on phone/laptop
     15:38  First MacBook Behemoth session start → laptop open, at desk
     18:40  Pocket setup thread starts → still at desk
     19:59  HA registers "home" → first location data point
     22:06  Peer card autonomous task → deep work mode
     ```

     Layer 4 inference:
     ```
     04:13       Fell asleep (bedtime drift: 1:39→4:13 over 2 nights)
     11:24       Woke up. Phone in bed — Slack messages but no laptop activity until 15:38
     11:24-15:38 likely: Got ready, commuted to 800 Market St (3.5h gap = shower + transit + settling in)
     15:38-19:59 At office — MacBook marathon (93-reply Behemoth thread)
     19:59       HA shows "home" — BUT this is the first HA data point ever.
                 ↳ Heuristic Q3: "What contradicts 'came home at 8pm'?"
                 ↳ Answer: HA was installed at ~8PM (this very thread, msg 1775270702).
                 ↳ Revision: 19:59 = HA companion first connected, NOT necessarily arrival time.
                 ↳ He may have been home/office earlier — this is sensor-online, not zone-enter.
     20:00-00:00 Deep infrastructure work (HA setup, Oura integration, daily review redesign)
     ```

     Note how the heuristic caught the HA gap: "20h of missing data" isn't a sensor problem — the sensor didn't exist yet. The Slack thread from Phase 2 contained the answer. Always cross-reference anomalies against the day's own narrative.

     The physical narrative should make it possible to reconstruct the day's *physical* story, not just the digital one. Be bold with inferences — Minh wants Sherlock, not hedging. Getting it specifically wrong is more useful than being vaguely right, because wrong inferences get corrected and calibrate future runs.
   This section anchors the daily narrative — everything that follows makes more sense with context about when you woke up, where you went, and what was scheduled.
3. Compile timeline table with EXACT timestamps in the user's current timezone (from Phase 1). Use sub-agents' pre-converted human-readable timestamps from slim format. If any timestamp needs re-verification, use `TZ=<tz> date -d @<epoch> '+%H:%M %Z'` — NEVER do mental math on epoch values.
4. Write thread breakdowns — for each campaign, include verbatim quotes from Minh that the sub-agents extracted. Any Minh message >2 sentences should appear as a blockquote in the campaign writeup. The sub-agent summaries list these quotes first — carry them through into the daily note.
5. List open questions
6. Build references section (see Daily Note References Format above)
7. Write the full daily review to `ehoy/log/daily/YYYY-MM-DD.md` (using the REVIEW DATE, not today)
8. Include the Coverage section at the end with last covered marker

#### Task Snapshot

After writing the main daily review content, append a **Task Snapshot** section to the daily note:

```markdown
## Task Snapshot

**Stats:** X active · Y cleared today · Z created today · W due today · V overdue

### Created Today
- #ID — Full task title (assigned-to, category)

### Completed/Cleared Today
- #ID — Full task title — context of completion

### Due Today
- #ID — Full task title (status)

### Overdue
- #ID — Full task title (due DATE, days overdue)

### Due This Week
- #ID — Full task title (due DATE)

### Blocked/Waiting
- #ID — Full task title — reason
```

This gives the daily note a comprehensive task reference alongside the Slack summary.

### Phase 6: Task Archival

1. ARCHIVE COMPLETED TASKS: Check ehoy/tasks/todo.csv for any tasks with status `done`. For each:
    a. Append the row to `ehoy/tasks/done/todo-done.csv` (with done-session=today's date, done-notes=brief context if available)
    b. Remove the row from todo.csv
    c. Log archived task IDs in the daily review
    This keeps todo.csv lean and moves completed work to the archive automatically.

### Phase 7: Dependency Sweep [SUB-AGENTS]

1. AUTOMATED CLEANUP: Review the review date's changes (from Phase 4 + Phase 3) and identify anything that could have dangling references:
    - Deleted/renamed files or skills
    - Changed config keys or paths
    - Moved or archived tasks
    - Removed tools, integrations, or workflows
2. For each change that could have dependencies, spawn a sub-agent to:
    - `grep -r` across both repos (workspace + ehoy) for references to the changed/deleted item
    - Check AGENTS.md, TOOLS.md, SKILL.md files, cron job prompts, README files
    - Exercise best judgment: auto-fix obvious dead references (broken paths, stale skill names, removed file mentions). Report-only for ambiguous cases.
    - Return: what was found, what was fixed, what needs human review
3. Include a "🧹 Dependency Sweep" section in the daily review with findings.
    - If nothing changed that day that warrants a sweep, skip this phase entirely.
    - This phase should be lightweight — only triggered by actual structural changes, not every day.
4. NAVIGATION SMOKE TEST: If structural changes were detected (steps 1-3 ran), also run 3-5 navigation queries targeting the affected areas:
    - Read the `agent-path-navigation-reviewer` skill at `ehoy/.claude/skills/agent-path-navigation-reviewer/SKILL.md`
    - Auto-generate queries from the day's `git diff --name-status` (see skill for generation method)
    - Optionally pull 1-2 random queries from the persistent bank at `ehoy/tasks/reviews/navigation-queries.md`
    - Spawn cold-start subagents (entry point: `ehoy/.claude/claude.md` only) to test each query
    - Grade as ✅ PASS / ⚠️ WARN / ❌ FAIL per the skill's grading criteria
    - Write full results to `ehoy/tasks/reviews/results/YYYY-MM-DD.md`
    - Include a summary in the daily review's Dependency Sweep section (e.g., "Nav smoke test: 4/5 pass, 1 warn — EV calculation path takes 4 hops")
    - If any queries FAIL, flag as actionable items requiring path fixes
    - If Phase 7 was skipped (no structural changes), skip this too

⚠️ SUB-AGENT GATE: Do NOT proceed to Phase 8 until ALL Phase 7 sub-agents have completed. Follow the gate pattern in SUB-AGENT PROTOCOL above.

### Phase 8: Git Push & Sync

1. Commit and push ALL changed repos:
    - `cd ehoy && git add -A && git commit -m "daily review YYYY-MM-DD" && git push`
    - `cd /workspace && git add -A && git commit -m "daily update YYYY-MM-DD" && git push` (if workspace changed)
2. If push fails, note the error but continue to posting. Do NOT include a GitHub link if push failed.
3. **FILE-EXISTENCE GATE:** Before generating the GitHub link, verify the daily note file actually exists on disk: `test -f "ehoy/log/daily/YYYY-MM-DD.md"`. If the file does not exist, do NOT include a GitHub link — the link would be dead. This catches both push failures AND push skips (where Phase 5 write was skipped but Phase 10 still ran).
4. Only include the 📎 GitHub link in the Slack summary if BOTH conditions are met: (a) push succeeded, AND (b) the file exists on disk.

GITHUB LINK FORMAT:
https://github.com/menhguin/ehoy/blob/main/log/daily/YYYY-MM-DD.md
NOT carnie-the-carnifex! ehoy is the correct repo.

### Phase 9: Verification

**9a. PERMALINK VALIDATION (MANDATORY — run before any other check):**
- Read the Slack summary you're about to post (or already wrote to the daily note)
- Count campaign bullets that contain `<https://menhguin.slack.com/archives/` links
- Count campaign bullets that are plain text with NO permalink
- If ANY campaign bullet lacks a permalink: **STOP and fix it.** You have the thread_ts from sub-agent results — construct the permalink: `https://menhguin.slack.com/archives/{channelId}/p{thread_ts_without_dot}` and wrap as `[HH:MM — Title](permalink)` (standard markdown — NOT Slack `<url|label>` format)
- Report: "Permalink check: X/Y campaigns linked" in the summary
- This check exists because the Mar 17 2026 run dropped ALL permalinks due to context pressure. It must NEVER happen again.

**9b. CAMPAIGN DENSITY CHECK:**
- Scan each campaign bullet for prose length
- Any campaign with fewer than 2 sentences after the status tag = FAIL. Add detail from the sub-agent summary.
- Report: "Density check: X/Y campaigns meet 2+ sentence minimum"

**9c. COMPREHENSIVENESS AUDIT:**
- Count Minh messages >200 chars found vs quoted. Report at bottom: "Quote coverage: X/Y long messages captured"
- Verify thread reply counts match what sub-agents reported
- Check for gaps >4h in timeline — note what likely happened (IRL, sleep, etc.)

**9d. RETRIEVAL NAVIGATION TEST (grep test via agent-path-navigation-reviewer protocol):**
- Auto-generate 3-5 test queries from the day's campaigns. For each [FIX] entry, generate a query using the error string or tool name. For each [REASONING] entry, generate a query using the topic or decision keyword. Also generate 1-2 general queries (e.g. "What happened with X on YYYY-MM-DD?").
- Spawn cold-start subagents per the `agent-path-navigation-reviewer` skill protocol (entry point: `ehoy/.claude/claude.md` only, no bootstrap). Each subagent attempts to find the daily note and the relevant campaign using only documented navigation + grep.
- Grade as ✅ PASS (found in ≤3 hops) / ⚠️ WARN (found but >3 hops or needed creative grep) / ❌ FAIL (not found).
- If any query FAILs: the daily note likely needs better keywords, tags, or [FIX]/[REASONING] labels. Add them before finalizing.
- Report: "Retrieval test: X/Y queries pass" in the summary.

**9e.** VALIDATE ALL LINKS: All Slack permalinks must use https://menhguin.slack.com/archives/CHANNEL/pTIMESTAMP

**9f.** If verification flags issues that require file changes, apply fixes and amend the git commit (Phase 8). If push already succeeded, do a follow-up commit.

### Phase 10: Post to Slack

Format and post the Slack summary to #automations (C0ACD2BU01X) as a *thread-per-day*: one concise root message in the channel, with each major section as a threaded reply on that root. See Slack Summary Format below for content; this phase governs *delivery structure and idempotency*. Use plain text mrkdwn (not blocks) — Minh prefers the rendering aesthetic.

This runs LAST so it can accurately report git status, verification results, and include the GitHub link. Cron delivery mode is set to "none" — you MUST post the summary yourself.

#### Section Mapping (root vs. thread)

ROOT MESSAGE (channel-level, concise — hard cap 3000 chars):
- Heading (`📊 *Daily Review for YYYY-MM-DD · <Location> (<TZ>)*`)
- Day Context (sleep / calendar / transcripts)
- Summary (prose paragraph)
- 🚩 Flags
- 📎 Full review link (if Phase 8 gate passed)
- Coverage line
- Sentinel on its own final line: `_[review-id: YYYY-MM-DD · root]_`

THREADED REPLIES (in this fixed order, each replying to the root's `ts`, hard cap 3500 chars per reply):
1. *Campaigns* — sentinel `_[review-id: YYYY-MM-DD · campaigns]_`
2. *Tasks* — sentinel `_[review-id: YYYY-MM-DD · tasks]_`
3. *Git Activity + Dependency Sweep* — sentinel `_[review-id: YYYY-MM-DD · git]_`
4. *📓 Diary* — sentinel `_[review-id: YYYY-MM-DD · diary]_`

Each section reply ends with its sentinel on the final line. Sentinels are how this phase achieves idempotency on retries — see "Idempotency" below.

#### Length Pre-check (proactive, NOT reactive)

Slack's `text` field silently truncates around 4000 chars server-side. To stay safely below this limit and preserve mrkdwn rendering, *count chars and split before sending* — never rely on Slack returning `msg_too_long`, never reactively retry-as-split (this is what caused the 5x-duplicate-post incident on 2026-04-25).

- ROOT: hard cap 3000 chars. If the assembled root exceeds 3000 chars, trim the Summary or Flags to fit; the root must never split.
- EACH THREADED SECTION: hard cap 3500 chars. If a section exceeds the cap, split at a logical sub-boundary (between campaigns, between task groups) into `Part 1/N`, `Part 2/N`, ... All parts thread to the *same root* and use sentinel `_[review-id: YYYY-MM-DD · campaigns · part 1/N]_` (etc).
- Always count chars on the assembled message before calling `message send`. If a single sub-unit (e.g. one campaign bullet) exceeds 3500 chars on its own, prefer trimming density over further splitting.

#### Idempotency (mandatory pre-flight check)

Before posting *anything*, query the recent state of #automations to find any already-posted parts of today's review. This makes Phase 10 safe to re-enter on cron retry, model crash, or manual re-run.

1. *Root check.* Read the last ~10 top-level messages in #automations via `message read` (channel=slack, target=C0ACD2BU01X, no threadId). Look for a message containing `[review-id: YYYY-MM-DD · root]` for the review date. If found: skip root re-post and capture its `ts` as `ROOT_TS`. If not found: post the root and capture the returned `ts` as `ROOT_TS`.

2. *Section check.* Before posting each threaded section, fetch the thread's replies via curl (`message read` with threadId is broken for Slack — see Phase 2 note):
   ```bash
   curl -sf -H "Authorization: Bearer $SLACK_BOT_TOKEN" \
     "https://slack.com/api/conversations.replies?channel=C0ACD2BU01X&ts=$ROOT_TS&limit=200" \
     | jq -r '.messages[].text'
   ```
   Build a set of section markers already present (campaigns, tasks, git, diary, plus any `· part X/N` variants). Skip any section whose sentinel is fully present.

3. *Partial-split recovery.* If a multi-part section is partially present (e.g. campaigns part 1/3 posted, parts 2/3 and 3/3 missing), post only the missing parts — do not re-post part 1/3.

#### Posting Steps

1. Run the idempotency pre-flight (root check + section check) and decide which messages to post.
2. If root not yet posted: assemble the root, length-check (≤3000 chars), send via `message send` (channel=slack, target=C0ACD2BU01X). Capture returned `ts` as `ROOT_TS`.
3. For each section in fixed order (campaigns → tasks → git → diary), if not already present in thread: assemble, length-check (≤3500 chars per part, split into `Part X/N` if needed), send each part as a threaded reply (`replyTo=$ROOT_TS`).
4. Do NOT post a final "summary of summary" message — the root already serves that role.
5. Do NOT post anything to #automations outside this thread for the review run.

#### Timestamp Conversion (CRITICAL)

Slack message ts = Unix epoch SECONDS in UTC.
Convert to user's current timezone (from Phase 1).

⚠️ NEVER do mental math on epoch timestamps. ALWAYS use shell commands:
```bash
TZ="$USER_TZ" date -d @1772952239 '+%H:%M %Z'
# → 22:43 <TZ-abbrev>   (e.g. 22:43 PST, 13:43 SGT — depends on $USER_TZ)
```
This applies to the main cron agent AND all sub-agents. The v5.6.4 run had every timestamp wrong by 2-8 hours because the model tried to convert epochs mentally instead of using `date`. This is a hard rule: if you need a human-readable time from a Unix epoch, run a shell command.

ALWAYS verify timestamps match Minh's actual activity patterns. If a timestamp shows 09:00 but Minh's messages suggest evening activity, something is wrong — re-convert with `date`.

SLACK WORKSPACE DOMAIN: menhguin.slack.com

---

## SLACK SUMMARY FORMAT (post to #automations C0ACD2BU01X)

Write in PROSE — full sentences, cohesive narrative. Not bullet lists.
Minimum one paragraph for additional notes, welcome longer.

ARCHIVIST HEURISTIC:
- Assume reader knows: Minh = AI researcher, ehoy = agent infra, Carnie = retrieval daemon
- Fill the gap with: Motivations, cultural context, key interactions, direct quotes
- Target length: 1000+ tokens acceptable — detailed context saves inference later
- Quote density: When Minh writes 2+ sentences explaining something, quote verbatim

PROSE OVER BULLETS:
Full sentences make connections more cohesive/coherent. Minh genuinely prefers longer and more detailed.

### Heading

Use: `Daily Review for YYYY-MM-DD` (not "Daily Review — YYYY-MM-DD")
This makes the date coverage unambiguous.

📊 **Daily Review for YYYY-MM-DD · <Location> (<TZ abbreviation>)**
Example: 📊 **Daily Review for 2026-02-18 · San Francisco (PST)**

Use **bold** for section headers (Summary, Campaigns, Tasks, Git Activity, etc.) — NOT _italic_. The bold format is canonical.

### Day Context

**Day Context** (compact — 2-3 lines):
🛏️ Sleep: [bedtime]→[wake] ([total]h · deep [X]h · REM [Y]h · score [Z]) · Debt: [+/-Xh vs 8h target]
📅 Calendar: [N] events — [list key meetings with times]
[If meeting recordings found: 🎙️ Recordings: [N] (Σ [total min]) — [titles] (source: Pocket / Read AI)]
[If a meeting was inferred without a recording: 🎙️ Pending sync: [title] — calendar/location signal, no upload yet]

### Summary

**Summary** (prose paragraph):
Today we focused on [main themes]. The key decisions were [X] because [why]. This connects to [broader context]. We also [other work].

### Campaigns

CRITICAL: Link each campaign name to its starting Slack message permalink.
INCLUDE TIMESTAMPS: Each campaign must show its start time in the user's current timezone.
CHRONOLOGICAL ORDER IS MANDATORY: Sort ALL campaigns by their start timestamp across ALL channels. Do NOT group by channel. A thread in #automations at 14:38 comes BEFORE a thread in #main at 19:02. Merge all channels into one timeline sorted by timestamp, earliest first.

CAMPAIGN DESCRIPTION DENSITY — CRITICAL:
Each campaign bullet must include a DENSE prose description after the link and status tag. Not just a title and status — pack in WHAT HAPPENED, WHY, key specifics (issue numbers, file names, error messages, tools), problems encountered, solutions applied, and outcomes. The description should read like a compressed narrative paragraph. One-liner campaign entries are NEVER acceptable — every campaign should be 2-5 sentences minimum.

**LINK FORMAT — IMPORTANT:** The daily note is a markdown file viewed on GitHub. Use **standard markdown links**, NOT Slack mrkdwn. Slack `<url|label>` format breaks on GitHub (pipe gets URL-encoded, angle brackets get HTML-escaped). Only use Slack mrkdwn in the Slack summary post (Phase 10).

Format per campaign (daily note — markdown):
• [HH:MM — Campaign Title](permalink) — IMPACT, status description. [Then dense prose: what happened, context, specifics, problems, solutions, outcomes. Include parenthetical references (#issue, file names, error strings). Note continuation from previous days. End with outcome or next step.] IMPACT label (MAJOR/MINOR/PATCH) only when something actually changed — omit for informational/query-only threads.

Format per campaign (Slack summary — Phase 10 only):
• <permalink|HH:MM — Campaign Title> — IMPACT, status description.

Example (GOOD — dense, daily note markdown format):
• [00:04 — Feb 28 Daily Review Posted](https://menhguin.slack.com/archives/C0ACD2BU01X/p1772000000000000) — Routine delivery (3 messages + recap to #main)
• [10:12 — Claudesday Automated Posts](https://menhguin.slack.com/archives/C08HLS8N831/p1772100000000000) — Weekly update (Peter VPS updated, MacBook node still timing out), subagent limit reminder (#413), min-p research reminder (#275). Note: duplicate weekly update messages fired again.
• [14:13 — Claudesday March: Skills Archival + CPP Split + Navigation Refactor](https://menhguin.slack.com/archives/C08HLS8N831/p1772200000000000) — MAJOR. The day's main event. Started with skills audit (#447), archived 4 deprecated skills, then pivoted to the core documentation architecture problem. Minh articulated that organisation "broke down when we added a third agent." Solution: split CPP into SOUL.md + USER.md, slim claude.md, centralize references, symlink from agent workspaces to ehoy. Five tasks completed (#259, #260, #355, #417, #436). Session hung at 20:51 — ehoy-data + MacBook node setup unfinished.

Example (GOOD — with extended quote for reasoning/philosophy thread):
• [19:02 — Semi-Auto Ehoy Vision Session](https://menhguin.slack.com/archives/C08HLS8N831/p1772300000000000) — MAJOR [REASONING]. Minh laid out the full autonomy ramp for ehoy in a long design thread. The core reframe: tasks become implementation details, metrics are what Minh actually iterates on. #404 redesigned as `metrics/` folder. `intent/` folder proposed for correction logging — every time Minh corrects an agent, log the delta. Key bottleneck identified: Minh hesitates to brain-dump because he's unsure corrections get logged/retrieved properly.

> "I only iterate on metrics, tasks become implementation details. the current model is i specify tasks and approve them. the next model is i specify objectives and verification, and the target model is the agent autonomously generates and executes from a deep intent model. everything in plain MDs — no special code/configs — so we can rapidly refactor. the critical bottleneck is that i hesitate to brain-dump because i'm not sure corrections get logged and retrieved properly. fixing this is THE unlock for 10x training signal."

Morning brief pattern proposed: agent generates falsifiable hypotheses about what matters → Minh corrects → corrections feed back into the intent model. Wrote full architectural spec with `metrics/`, `intent/`, and phased build plan.

Example (BAD — too sparse, NEVER do this):
• 14:13 — Skills Archival + CPP Split — MAJOR, resolved

- For continued threads from previous day: add "(continued from MM/DD)" suffix

### Tasks

**Tasks: X active · Y cleared today · Z created today · W due today · V overdue**

Then the full task detail:
- Created: #ID — Full task title
- Updated: #ID — What changed
- Completed: #ID — Full task title
- Archived: #ID — Moved to done/todo-done.csv

Task Health:
Only list tasks created, updated, completed, or archived TODAY. Do NOT list overdue tasks — Minh asks about those directly when he has free time. Just report the overdue count in the stats line.

### Git Activity

Break down by repo, report last sync time:
- carnie-the-carnifex: N commits, last push HH:MM <TZ>
- ehoy: N commits, last push HH:MM <TZ>

### Dependency Sweep

- If structural changes happened: list what was checked, any fixes applied, and nav smoke test results (e.g., "Nav smoke test: 4/5 pass, 1 warn — [details]")
- If nothing structural: "No structural changes today — sweep skipped."

### 🚩 Flags

Mechanical observations the human should see at a glance:
- Cross-day patterns (sleep trends, readiness trajectory, productivity correlations)
- Overdue/stale tasks, things falling through cracks
- Process issues (if the daily review itself had coverage gaps, sub-agent failures, etc.)

Keep it compact — bullet list, no prose needed.

### 📓 Diary

The agent's attempt to *model Minh* — not analyze, not summarize, not advise. The job is to guess WHY he did what he did today, especially anything strange, surprising, or contradictory. Make specific claims about his motivations and internal state. Use active voice.

**The core move:** Pick the most interesting moment of the day and make a *specific, falsifiable guess* about what was actually going on underneath. "You spent 3 hours on the data sources brainstorm instead of the HUD reimbursement task that's due tomorrow. I think this is because the data pipeline work feels like building infrastructure for Greatness — it's the ehoy vision made concrete — while the reimbursement is pure logistics drag. The overdue task isn't forgotten, it's deprioritized because it doesn't feed the thing you actually care about."

**Being specifically wrong is better than being vaguely right.** A wrong guess that Minh corrects generates a real insight that gets logged. A vague observation ("interesting day") generates nothing. Write claims he'll want to push back on.

**What to look for:**
- *Contradictions:* Actions that don't match stated priorities. Why?
- *Surprising choices:* Something he did that breaks his usual pattern. What shifted?
- *What didn't happen:* Things he usually does but skipped today. What does the absence mean?
- *Intensity mismatches:* Spending disproportionate time/energy on something — what's the real draw?
- *The thread between threads:* When two unrelated conversations share an underlying theme he hasn't named

**Honcho-powered depth (thorough queries — use for diary):**
Before writing the diary, run:
- `honcho_ask(query='What patterns has Minh shown this week that explain today\'s behavior?', depth='thorough')` — let Honcho synthesize across sessions. This is the expensive call but it's once-daily and produces the kind of cross-session pattern recognition that makes the diary genuinely insightful.
- `honcho_ask(query='What is Minh avoiding or deprioritizing recently, and why?', depth='thorough')` — the avoidance pattern is often the most interesting diary insight.

Feed Honcho's synthesis into the diary — it gives you multi-day context that a single daily review can't see.

**Voice:** Probing, specific, willing to be wrong. End with 1-2 genuine questions for `log/diary/questions.md` if something deserves follow-up.

**Anti-patterns:**
- Restating what campaigns already said
- Hedged non-claims ("You might have been feeling stressed" — just say "You were stressed because X")

📎 [Full review](GitHub link) — ONLY include this if git push succeeded AND file exists on disk (Phase 8 gate)

**Coverage:** Last covered: [channel] [ts] [human timestamp]

---

## DELIVERABLES RECAP

1. **Daily note** → `ehoy/log/daily/YYYY-MM-DD.md` (REVIEW DATE)
2. **Git push** all changed repos (Phase 8)
3. **Slack summary** → #automations C0ACD2BU01X (Phase 10, thread-per-day: one root + threaded section replies, idempotent on retry)
