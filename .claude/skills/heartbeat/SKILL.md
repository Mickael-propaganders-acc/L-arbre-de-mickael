---
name: heartbeat
description: "Periodic headspace model update — poll signal sources, infer what Minh is working on, update the hourly log, and optionally surface contextually relevant retrieval. Triggered by heartbeat or manual invocation ('run headspace pulse', 'what am I working on', 'headspace update')."
---

# Headspace Pulse

Lightweight periodic skill that maintains a rolling model of Minh's current headspace. The output feeds the autonomy trial, contextual retrieval, and ambient agent capabilities.

## When to Run

- **Heartbeat:** When HEARTBEAT.md references this skill
- **Manual:** "run headspace pulse", "update headspace", "what do you think I'm working on"
- **Pre-autonomy:** Before each autonomy trial run, to warm up context

## Signal Sources (Tiered)

Check in order. Skip any source that's unavailable or errors — never block on a single source.

### Tier 1 — Always Check
1. **Oura Ring** — readiness score, sleep score, last night's sleep duration. Infer energy state.
   ```bash
   curl -sf -H "Authorization: Bearer $OURA_API_TOKEN" \
     "https://api.ouraring.com/v2/usercollection/daily_readiness?start_date=$(date +%Y-%m-%d)&end_date=$(date +%Y-%m-%d)"
   ```
2. **Slack activity** — which channels/threads had Minh messages in last 2 hours. Use `conversations.history` with `oldest` param. Key signal: what topics he's actively engaged in.
3. **Honcho** — `honcho_search_messages` for Minh's recent messages across sessions. Look for themes, repeated topics, emotional tone shifts.

### Tier 2 — Check When Available
4. **Browser history** (hourly export) — SSH to Behemoth, read `~/local/ehoy-data/raw/google-chrome/hourly/YYYY-MM-DD.csv`. Group URLs by domain, identify clusters: what's he researching? Reading? Building?
   ```bash
   ssh minh@minh-macbook-pro-behemoth "cat ~/local/ehoy-data/raw/google-chrome/hourly/$(date +%Y-%m-%d).csv" 2>/dev/null
   ```
5. **Calendar** — next upcoming events. `gog calendar events primary --from <now> --to <+24h>`
6. **Todo.csv** — recently created/updated/due tasks ONLY (not the full backlog — backlog will dominate signal). Filter: `due <= today+3 days` OR `created >= today-2 days` OR `status = in-progress`.

### Tier 3 — Background (Check Occasionally)
7. **Peter's HUD workspace** — SSH to Peter's Mac Mini, check recent peter-chat activity for HUD context. Graceful if unavailable.
8. **Git activity** — recent commits across repos (ehoy, carnie-the-carnifex, any HUD repos accessible).

## Output Format

Append to `ehoy/log/hourly/YYYY-MM-DD.md`:

```markdown
## HH:MM PDT

**Energy:** Readiness [score] · Sleep [score] · [hours]h slept
**Mode:** [inferred: deep-work / meetings / logistics / exploration / building / low-energy / social]
**Active on:** [channels/threads with recent activity]
**Calendar:** [next event + time until, or "clear"]
**Browser:** [top 3 domain clusters if available, e.g. "github.com (12 hits), docs.anthropic.com (5), slack.com (8)"]
**Hypothesis:** [1-2 sentences: what is Minh focused on right now and why do I think that]
```

Create the file and directory if they don't exist. Append, don't overwrite — each pulse adds a new timestamp section.

## Contextual Retrieval (Optional)

After updating the log, consider: is there something relevant I could surface?

**Trigger conditions:**
- Detected a clear active thread (e.g. "researching ICLR hotels" from browser + Slack)
- Found something in a previous daily note or Honcho that connects to current activity
- An Exa search on the inferred topic returns genuinely novel/useful results

**Quality bar:** Only surface if it would make a knowledgeable friend say "oh, you should see this." One perfect link per day beats five mid ones. If nothing clears the bar, surface nothing.

**Delivery:** If surfacing, send to the most relevant Slack channel/thread or DM. Format:
> Saw you're working on [X] — [link]: [why this is relevant in 1-2 sentences]

## Engagement Tracking

At the end of each pulse, check: did Minh engage with the last retrieval suggestion (if any)?
- Replied / clicked / reacted → log as `[ENGAGEMENT: positive]`
- Ignored (>2h, no response) → log as `[ENGAGEMENT: ignored]`
- Explicitly dismissed → log as `[ENGAGEMENT: dismissed]`

Over time, use this to calibrate: what kinds of suggestions land vs miss?

## Anti-Patterns

- **Don't spam.** If the last pulse was <30 min ago and nothing changed, skip or write a minimal update.
- **Don't over-infer.** "Minh visited GitHub" doesn't mean he's coding. Look for clusters and duration, not single page visits.
- **Don't nag about overdue tasks.** Flag them in the hypothesis if relevant, but the pulse is about understanding, not task management.
- **Don't block on unavailable sources.** Every source is optional. A pulse with only Slack data is still useful.
