# Online-meeting recording surfaces — scoping note

> **Scope:** capture for *online* meetings (Zoom / Google Meet / Teams).
> **Not in scope:** voice memos, in-person, ambient. Those stay on Pocket AI for now.
> **Parent task:** #645 (Granola vs Pocket vs Gemini for *all* recording surfaces).
> **Cross-refs:** Hermes migration #693, daily-review multi-recorder scan thread
> https://menhguin.slack.com/archives/C0ACD2BU01X/p1778042970531409
> Authored: 2026-06-05 SGT.

## TL;DR

- **Hermes built-in `google_meet` plugin (v0.2.0)** materially changes the math
  for **Google Meet specifically** — once #693 lands, the agent itself joins
  Meet calls and scrapes captions, no third-party bot needed.
- **Pocket AI is the wrong tool for online meetings** — it's a wearable mic
  catching one side of a desktop call via headphone leak. Keep it for
  in-person + voice memos. Don't try to fix online-meeting capture with it.
- **Granola** is the strongest no-bot desktop option across Zoom/Meet/Teams
  (system-audio capture, no participant-list noise, no consent UX in the call).
- **Read AI** is already wired into the daily-review multi-recorder scan and
  covers Zoom/Meet/Teams with bot-join + good analytics. Keep it.
- **Workspace Meet REST API** (transcripts + transcripts.entries) gives us
  a programmatic backstop for Meet calls regardless of which agent joined —
  worth wiring into daily-review as a Meet-specific source.

**Recommendation: fold this into #645 as a "online-meeting axis", do NOT split
into its own task.** The decision is per-platform (Meet vs Zoom vs Teams)
and per-modality (no-bot vs bot vs native API), and #645 already has the
shape for that.

## Surfaces compared

| Surface                  | Modality                     | Meet | Zoom | Teams | API/export | Cost | Bot visible? |
|--------------------------|------------------------------|------|------|-------|------------|------|--------------|
| **Hermes `google_meet`** | First-party agent bot (Playwright Chromium) | ✅ | ❌ | ❌ | Native (`meet_transcript`) | $0 (self-hosted) | Yes — joins as "Hermes Agent" |
| **Granola**              | Desktop app, system-audio    | ✅ | ✅ | ✅ | MCP (all plans, last 30d on free); Enterprise REST API ($35/u/mo) | Free / $14 / $35 per user/mo | **No** (silent, host-side) |
| **Pocket AI**            | Wearable mic + webhooks      | ⚠️ poor — picks up speaker leak only | ⚠️ poor | ⚠️ poor | Existing webhook pipeline (`~/.openclaw/pocket-webhooks/`) | Existing sub | No (physical device) |
| **Workspace Gemini + Meet API** | Native Workspace, server-side | ✅ | ❌ | ❌ | Meet REST v2 — `conferenceRecords.transcripts.list/get`, `transcripts.entries` (entries 30d, Docs in Drive per retention) | Included in Workspace plan | "Take Notes for Me" notice (post May 2026 consent rules) |
| **Read AI**              | Bot joins via calendar       | ✅ | ✅ | ✅ | Already in daily-review (Drive search → docs.cat) | $19.75/mo Pro | Yes — bot in roster |
| **Otter**                | Bot joins                    | ✅ | ✅ | ✅ | API + Zapier | $8.33–$17/mo | Yes |
| **Fireflies**            | Bot joins                    | ✅ | ✅ | ✅ | API + deep CRM | $10–$19/mo | Yes |
| **Fathom**               | Desktop + bot fallback       | ✅ | ✅ | ✅ | Salesforce/HubSpot | Free tier solid; $15–$30/mo | Yes (when bot) |
| **Tactiq**               | Chrome ext (captions scrape) | ✅ | ⚠️ | ⚠️ | Light | Free–$20/mo | No |

Accuracy in 2026 third-party tests clusters tight (~94–97%, all use Whisper
variants under the hood). Speaker attribution is the soft underbelly across
all of them — already flagged in the daily-review cron.

## Hermes `google_meet` plugin — what it actually does

(Source: `/opt/homebrew/Cellar/hermes-agent/<ver>/.../plugins/google_meet/`.
Confirmed locally on this host.)

- **Tools provided:** `meet_join`, `meet_leave`, `meet_status`,
  `meet_transcript`, `meet_say`.
- **Local mode:** spawns headless Chromium (Playwright) on the gateway host,
  joins a passed `meet.google.com/...` URL, scrapes captions to a transcript
  file.
- **Realtime mode (v2):** OpenAI Realtime + BlackHole/PulseAudio audio bridge
  for two-way audio (agent can speak).
- **Remote node mode (v3):** gateway on Linux, Chrome with signed-in profile
  on a separate Mac, gateway↔node WebSocket RPC. Node CLI: `hermes meet node
  approve <name> <url> <token>`. Explicit-by-design: only joins URLs passed
  in. No calendar scanning, no auto-dial.
- **Consent:** plugin prompt explicitly tells the agent it must announce
  itself in the meeting. After May 2026 Workspace update, depending on the
  org's admin config, Meet may *require* explicit participant consent before
  notes/recording/transcription start — the agent will need to handle that
  dialog.

**Implication for online-meeting capture:**

- For Meet, once #693 ships, we have a first-party path that lives inside the
  agent runtime. The transcript is directly readable by the agent without
  Drive-search → docs-cat → parse. Daily-review can call `meet_transcript`
  on any meeting Carnie attended.
- For Zoom/Teams, **none of this helps**. Hermes has no equivalent plugin.
  The recording is still a third-party tool (Read AI / Granola / Otter /
  Fireflies) or absent.

## Pocket AI's role going forward (online-meeting axis)

Pocket should be **explicitly de-scoped from online-meeting capture** and
kept as the voice-memo + in-person + walking-thought surface. Reasons:

- The hardware is a single wearable mic. For online meetings it captures
  whatever leaks from headphones/speakers — far below the
  speaker-isolated audio every other surface uses.
- The webhook pipeline is great for the surfaces it was built for and
  shouldn't carry online-meeting load.
- Daily-review's STEP A (Pocket) is already correct: it queries Pocket for
  any recording in the day, doesn't expect it to cover Meet specifically.

This isn't a downgrade — it's just clarifying the boundary. Pocket stays the
default capture surface for "I had a thought / a hallway convo / a phone
call" and Granola or Hermes-Meet or Read AI handles "I had an online
meeting".

## Workspace Gemini / Meet REST API

(Distinct from "Workspace Gemini meeting summary" UX — what matters here is
**API/export access** for the daily-review pipeline.)

- **Endpoints:** `conferenceRecords.transcripts.list`,
  `.transcripts.get`, `.transcripts.entries.list`. OAuth scopes:
  `meetings.space.created` or `meetings.space.readonly`.
- **Retention:** transcript *entries* via the API are deleted 30 days after
  the conference. The Google Docs transcript artifact in the organizer's
  Drive persists per Drive retention rules.
- **Coverage:** auto-recording / auto-transcript can be pre-configured per
  space (`ArtifactConfig` on `SpaceConfig`). Recording captions are
  English-only.
- **May 2026 consent change:** admins can require explicit participant
  consent before notes/recording/transcription start. Already enabled on
  Business/Enterprise/Edu Plus by default.

This is independent of which bot (or no bot) joined the call — if Workspace
auto-recorded, we can pull the structured transcript via API afterwards.
Worth a small daily-review STEP C: list `conferenceRecords` for the day,
fetch `transcripts.entries`, merge.

## What this means for #645

The online-meeting axis isn't really a "pick one tool" question. It's a
**per-platform fallback chain**:

1. **Google Meet**
   - Primary (post-#693): `hermes meet_join` → `meet_transcript` for meetings
     Carnie attends.
   - Retroactive backstop: Workspace Meet REST API for Meet calls Carnie
     didn't attend (or attended pre-migration).
   - Parallel: Read AI continues (already in daily-review).
2. **Zoom**
   - Either Read AI (current — keep) or Granola (no-bot trial worth running).
   - Pocket NOT a serious option here.
3. **Teams**
   - Same as Zoom: Read AI or Granola. We don't actually use Teams much, so
     this is lowest priority.

If Granola passes the #645 side-by-side, the natural endpoint is **Granola +
Read AI in parallel + Hermes-Meet for Meet specifically + Workspace Meet API
as a backstop**. Daily-review's "scan all recorders unconditionally"
design (commit `bfedfea`) already supports this: add sources, don't swap.

## Recommendation

- **Fold this into #645, do not split.** The decision shape is the same
  (per-source keep/drop/parallel-capture); this note adds the Meet-specific
  axis (Hermes plugin + Workspace API) and the explicit de-scoping of Pocket
  for online meetings.
- **Sequencing:** complete Hermes migration #693 *before* finalising #645,
  because the Hermes Meet plugin only counts if we're actually on Hermes.
- **Pre-#693 work that's still useful:** wire up the Workspace Meet REST API
  STEP C in daily-review (independent of which agent surface we're on),
  install Granola and start parallel-capture for 1–2 weeks of real Zoom/Meet
  calls to feed the #645 side-by-side.
