# Honcho Backfill Audit — Mac Mini OpenClaw → Honcho Crossref

**Date:** 2026-05-19 (Asia/Singapore)
**Source host:** Carnie Mac Mini (`Minh's Mac mini`)
**Local sessions dir:** `~/.openclaw/agents/main/sessions/`
**Honcho workspace:** `openclaw` at `https://api.honcho.dev`

---

## TL;DR

- **Local non-trajectory JSONL files inventoried:** 16,318
- **Distinct logical OpenClaw sessionKeys recovered:** ~11,935 (resolved) + 285 files unresolvable from disk
- **Expected Honcho sessions for those sessionKeys:** ~11,935
- **Found in Honcho:** 266 (covers historical long-lived slack channels + a sliver of pre-bug crons)
- **MISSING from Honcho:** **11,669 distinct Honcho sessions** (resolved) → backfillable
- **Unresolvable files (no trajectory, no sessions.json entry, no sessionKey hint in content):** 285 files / ~50 MB → content present on disk but their Honcho session id cannot be derived deterministically.

**Day-by-day blackout window (Apr 29 → today):** every single day in this range has hundreds of cron/subagent/slack sessions on disk that were never written to Honcho. **Total volume to backfill: ~99.5 MB of JSONL content across 11,669 sessions.**

Intermediate artifacts written to `tasks/task-files/honcho-backfill-audit/`:
- `honcho-sessions.json` — full list of 1,037 sessions currently in Honcho.
- `sid_to_sk.json` — every local JSONL sessionId → its logical sessionKey (with notes on how resolved).
- `final_crossref.json` — present/missing/unresolved split with file metadata.
- `backfill_manifest.json` — **the actionable list:** 11,669 entries each with `sessionKey`, expected Honcho hid (slack + unknown variant), source JSONL paths in chronological order, total size, earliest birthtime.
- `expected_missing_hids.json` — flat sorted list of the Honcho session ids that should exist but don't.
- `top20_largest_missing.json` — largest missing sessions by total file size.
- `may1316_samples.json` and `sample_dumps.json` — first ~20 messages dumped from 3 missing sessions (incl. May 13-16 blackout window).

---

## 1. How the plugin computes Honcho sessionKey

### `buildSessionKey()` — from `~/.openclaw/npm/node_modules/@honcho-ai/openclaw-honcho/dist/helpers.js`

```js
export function buildSessionKey(ctx) {
    const baseKey = ctx?.sessionKey ?? "default";
    const provider = ctx?.messageProvider ?? "unknown";
    const combined = `${baseKey}-${provider}`;
    const sanitized = combined.replace(/[^a-zA-Z0-9-]/g, "-");
    if (sanitized.length <= HONCHO_SESSION_ID_MAX)
        return sanitized;
    const hash = __carnieCreateHash("sha256").update(sanitized).digest("hex").slice(0, HONCHO_SESSION_HASH_LEN);
    const headLen = HONCHO_SESSION_ID_MAX - HONCHO_SESSION_HASH_LEN - 1;
    const head = sanitized.slice(0, headLen).replace(/-+$/, "");
    return `${head}-${hash}`;
}
```

`HONCHO_SESSION_ID_MAX = 100`, `HONCHO_SESSION_HASH_LEN = 16` → when sanitized > 100 chars, keep first 83 chars (stripping trailing `-`) and append `-<16-hex-sha256-suffix>`. Plugin-local SHA-256 truncation patch is `[CUSTOM PATCH 2026-05-10 — Carnie]` mirroring upstream PR #76 / #94 (see helpers.js doc-comment).

### `capture.js` — from `dist/hooks/capture.js`

The plugin's primary write path:

```js
async function flushMessages(api, state, messages, ctx) {
    ...
    const sessionKey = buildSessionKey(ctx);     // line 11
    ...
    const session = await state.honcho.session(sessionKey, { metadata: sessionMeta });
```

Triggered via:
- `agent_end` (primary, per-turn flush)
- `before_compaction` (flush before context truncation)
- `before_reset` (flush before `/new` or `/reset`)

**So: each Honcho session corresponds to one (sessionKey, messageProvider) tuple — NOT one JSONL file.** Multiple JSONL session files can share the same `sessionKey` and therefore land in the same Honcho session — this is how cron jobs work (each cron job has a stable `agent:main:cron:<jobUUID>` sessionKey, and every individual cron *run* either uses that exact key or appends `:run:<runUUID>`; subagents use `agent:main:subagent:<subagentUUID>`).

### `messageProvider` defaults

Inferred from Honcho's existing data and the cron architecture:
- Slack messages: `messageProvider = "slack"` (most slack channel sessions in Honcho end in `-slack`)
- Cron / subagent / internal runs: `messageProvider = "unknown"` (matches every cron / subagent id observed in Honcho)
- A few slack channels appear with both `-slack` AND `-unknown` suffix versions in Honcho — this happens when subagent runs are spawned with `messageProvider` not propagated (older plugin builds), so we check both candidates per slack sessionKey.

### sessionKey shapes observed in local trajectories

From the 13,727 trajectory files on disk, the sessionKey distribution is:

| Prefix | Count |
|--------|-------|
| `agent:main:cron:` | 13,392 |
| `agent:main:slack:` | 216 |
| `agent:main:subagent:` | 119 |

Cron sessionKeys appear in **two formats**:
- `agent:main:cron:<jobId>` — long-lived form (1 sessionKey, many JSONL runs collapse into one Honcho session)
- `agent:main:cron:<jobId>:run:<runId>` — per-run form (each cron run is its own Honcho session)

Both formats coexist in the trajectories; for the `cfc15c38` pocket-webhook job alone there are 1,939 distinct JSONL files grouped under just 2 sessionKey shapes. Slack channel sessions also rotate — channel `c0abmv03njf` has 12 JSONL files sharing one sessionKey, plus several thread-specific keys.

---

## 2. Stats

| Quantity | Count |
|---|---|
| Total non-trajectory JSONL files | 16,318 |
| Trajectory files (carry sessionKey for free) | 13,727 |
| JSONLs with sessionKey from trajectory | 11,670 |
| Additional sessionKey from `sessions.json` lookup | 98 |
| Additional sessionKey inferred from first user message (cron tag, subagent context, slack channel/topic) | 4,265 |
| Unresolvable JSONL files | 285 |
| **Distinct local sessionKeys (resolved)** | **11,935** |
| Sessions currently in Honcho (all sources, all categories) | 1,037 |
| Honcho sessions matching a local sessionKey (PRESENT) | 266 |
| Local sessionKeys without a Honcho session (MISSING) | **11,669** |
| Honcho sessions not derivable from local (VPS-archive, bulk uploads, sessions whose source files were rotated/deleted) | 771 |
| Total bytes of missing JSONL content | **99.5 MB** |
| Total bytes of unresolved JSONL content | ~43 MB (across 285 files) |

---

## 3. Day-by-day missing table

All dates in **Asia/Singapore (SGT)** using `st_birthtime`. "Missing" = number of distinct Honcho sessions that should exist but don't. "Present" = Honcho sessions that *do* match a local sessionKey. "UnresFiles" = JSONL files on disk whose sessionKey we couldn't recover.

| Date | Missing | Present | UnresFiles | AllFiles | MB |
|---|--:|--:|--:|--:|--:|
| 2026-03-30 | 0 | 11 | 5 | 5 | 0.3 |
| 2026-03-31 | 0 | 9 | 16 | 16 | 2.8 |
| 2026-04-01 | 0 | 4 | 1 | 1 | 0.2 |
| 2026-04-02 | 0 | 9 | 15 | 15 | 3.2 |
| 2026-04-03 | 0 | 7 | 36 | 36 | 7.2 |
| 2026-04-04 | 0 | 8 | 9 | 9 | 1.6 |
| 2026-04-05 | 0 | 3 | 17 | 17 | 2.3 |
| 2026-04-06 | 0 | 9 | 34 | 34 | 5.1 |
| 2026-04-07 | 0 | 2 | 22 | 22 | 1.4 |
| 2026-04-08 | 0 | 15 | 11 | 11 | 1.3 |
| 2026-04-09 | 0 | 9 | 15 | 15 | 1.7 |
| 2026-04-10 | 0 | 2 | 11 | 11 | 0.9 |
| 2026-04-11 | 1 | 4 | 11 | 13 | 2.5 |
| 2026-04-12 | 0 | 2 | 11 | 11 | 2.5 |
| 2026-04-13 | 0 | 8 | 18 | 18 | 2.0 |
| 2026-04-14 | 0 | 4 | 13 | 13 | 3.0 |
| 2026-04-15 | 0 | 5 | 13 | 13 | 2.9 |
| 2026-04-16 | 0 | 5 | 9 | 9 | 1.9 |
| 2026-04-17 | 0 | 7 | 1 | 1 | 0.0 |
| 2026-04-18 | 1 | 4 | 0 | 1 | 0.0 |
| 2026-04-19 | 0 | 3 | 5 | 5 | 0.7 |
| 2026-04-20 | 0 | 7 | 0 | 0 | 0.0 |
| 2026-04-21 | 0 | 5 | 0 | 0 | 0.0 |
| 2026-04-22 | 1 | 5 | 3 | 4 | 0.3 |
| 2026-04-23 | 0 | 3 | 0 | 0 | 0.0 |
| 2026-04-24 | 0 | 5 | 1 | 1 | 0.0 |
| 2026-04-25 | 2 | 3 | 1 | 3 | 0.8 |
| 2026-04-26 | 3 | 2 | 6 | 9 | 0.5 |
| 2026-04-27 | 0 | 0 | 1 | 1 | 0.0 |
| 2026-04-28 | 0 | 2 | 0 | 0 | 0.0 |
| **2026-04-29** | **68** | 7 | 0 | 68 | 0.5 |
| **2026-04-30** | **723** | 9 | 0 | 723 | 5.2 |
| **2026-05-01** | **710** | 2 | 0 | 710 | 4.6 |
| **2026-05-02** | **381** | 3 | 0 | 381 | 2.3 |
| **2026-05-03** | **13** | 3 | 0 | 13 | 0.2 |
| **2026-05-05** | **471** | 6 | 0 | 471 | 3.7 |
| **2026-05-06** | **705** | 6 | 0 | 705 | 6.5 |
| **2026-05-07** | **717** | 6 | 0 | 717 | 5.3 |
| **2026-05-08** | **744** | 4 | 0 | 744 | 5.8 |
| **2026-05-09** | **716** | 2 | 0 | 716 | 7.5 |
| **2026-05-10** | **749** | 8 | 0 | 749 | 6.8 |
| **2026-05-11** | **714** | 1 | 0 | 714 | 5.0 |
| **2026-05-12** | **666** | 3 | 0 | 666 | 6.2 |
| **2026-05-13** | **661** | 1 | 0 | 661 | 7.3 |
| **2026-05-14** | **728** | 1 | 0 | 728 | 5.8 |
| **2026-05-15** | **714** | 1 | 0 | 714 | 5.6 |
| **2026-05-16** | **718** | 1 | 0 | 718 | 5.4 |
| **2026-05-17** | **299** | 1 | 0 | 299 | 2.7 |
| **2026-05-18** | **719** | 4 | 0 | 719 | 7.2 |
| **2026-05-19** | **445** | 35 | 0 | 445 | 3.9 |
| **TOTAL** | **11,669** | **266** | **285** | **11,955** | **142.8** |

**Note:** Mar 30 — Apr 4 has 0 "missing" only because that's the VPS-pre-migration window where Mar 22-29 already got backfilled (184 sessions appear as `agent-main-vps-archive-*` in Honcho). The local Mac Mini was a fresh install during that time. There are ~5-36 unresolved files per day pre-Apr 29 — these are old session files where the trajectory was rotated out and no sessionKey hint is in the content. They are mostly subagent runs whose parent metadata is gone.

The **bug window is unambiguous:** starting **2026-04-29** there's a step function from "0-3 missing per day" to "300-750 missing per day". This is when the silent failure mode hit (likely the `allowConversationAccess` config flip + the multi-peer subagent ingestion regression). Today (May 19) the bug was fixed mid-day — the 35 "present" entries today mostly reflect the new ingestion working.

---

## 4. Top 20 largest missing sessions (by total file size)

These are the **conversationally richest sessions you'd want backfilled first**.

| Rank | Date (SGT) | Size | sessionKey (truncated) |
|---|---|---:|---|
| 1 | 2026-05-13 22:31 | 1.42 MB | `agent:main:slack:channel:c0b0u1qglcc:thread:1778681990.993169` (Notion blog drafts thread w/ Asuka or Gauge ppl) |
| 2 | 2026-05-18 14:56 | 0.79 MB | `agent:main:slack:channel:c0aqfb1gz7d:thread:1778756114.339369` |
| 3 | 2026-05-18 20:21 | 0.72 MB | `agent:main:slack:channel:c0arg5d8g3c:thread:1778924465.855129` |
| 4 | 2026-04-25 22:17 | 0.68 MB | `agent:main:subagent:d45c4f71-693f-4fa2-bdc1-4453300bb08b` |
| 5 | 2026-04-11 08:17 | 0.60 MB | (slack thread, channel field unparseable from content) |
| 6 | 2026-05-08 00:00 | 0.59 MB | `agent:main:cron:4f3edb07-…-run-7b3b8707…` (daily-review) |
| 7 | 2026-05-15 14:38 | 0.54 MB | `agent:main:slack:channel:c0b0u1qglcc:thread:1778826892.141969` |
| 8 | 2026-05-07 00:00 | 0.54 MB | `agent:main:cron:4f3edb07-…-run-7e82fa0b…` (daily-review) |
| 9 | 2026-05-13 04:05 | 0.53 MB | `agent:main:slack:channel:c08hls8n831:thread:1778611627.632719` |
| 10 | 2026-05-14 00:00 | 0.48 MB | `agent:main:cron:4f3edb07-…-run-12e60f79…` (daily-review) |
| 11 | 2026-05-13 01:59 | 0.46 MB | `agent:main:cron:4f3edb07-…-run-07ef1314…` (daily-review) |
| 12 | 2026-05-06 12:41 | 0.46 MB | `agent:main:cron:4f3edb07-…-run-efb70146…` |
| 13 | 2026-05-06 18:35 | 0.46 MB | `agent:main:subagent:d2ab2e46…` (Jay/HUD slack DM scrape) |
| 14 | 2026-04-30 15:00 | 0.43 MB | `agent:main:cron:4f3edb07-…-run-bd3953e6…` (daily-review) |
| 15 | 2026-05-18 15:56 | 0.42 MB | `agent:main:slack:channel:c0abmv03njf:thread:1778843145.090059` |
| 16 | 2026-05-16 00:00 | 0.42 MB | `agent:main:cron:4f3edb07-…-run-010c4364…` (daily-review) |
| 17 | 2026-05-09 00:00 | 0.42 MB | `agent:main:cron:4f3edb07-…-run-76af2e76…` (daily-review) |
| 18 | 2026-05-09 10:31 | 0.41 MB | `agent:main:subagent:8df38b6c…` |
| 19 | 2026-05-19 00:00 | 0.41 MB | `agent:main:cron:4f3edb07-…-run-1727660b…` (daily-review) |
| 20 | 2026-05-12 00:00 | 0.41 MB | `agent:main:cron:4f3edb07-…-run-7728c525…` (daily-review) |

Full ordered list: `top20_largest_missing.json`.

Pattern: the biggest single-file sessions are (a) substantive Slack threads with image attachments and code blocks, and (b) the nightly `daily-review` cron (jobId `4f3edb07-3675-4ca4-8088-c75f4fe1bd7c`) — every nightly run is 400-600 KB of subagent-orchestrated transcript and **every single one of them since Apr 30 is unbacked**.

---

## 5. Sample dumps from 3 missing sessions

Full content saved to `sample_dumps.json` (first 20 messages each, truncated). Highlights:

### Sample 1: Slack thread, **May 13 2026, 22:31 SGT**, 1.45 MB
**sessionKey:** `agent:main:slack:channel:c0b0u1qglcc:thread:1778681990.993169`
**File:** `67134ce2-cd4d-4ae9-a34f-2e29c9b43a85-topic-1778681990.993169.jsonl`

Opening user msg: *"interesting ... would you need some token from me to be able to access the pages? wanna set this up moving fwd ig"*
Agent reply discusses setting up a Notion integration to read gauge-sh drafts — provides full step-by-step (create integration in workspace, share pages, drop token in 1Password at `op://Private/notion-gauge/token`, add to `.env.op`). User follow-up: image attached + "how do i do this?" → the rest of the thread (the 1.4 MB body) is the iterative walkthrough of Notion integration setup, including the Notion API hits to fetch the three Gauge blog drafts. **This is a substantive HUD blog-content workflow conversation — losing it would erase the entire setup history of the gauge-sh ↔ Notion access pattern.**

### Sample 2: Cron daily-review run, **May 14 2026 (covering May 13 review)**, 496 KB
**sessionKey:** `agent:main:cron:4f3edb07-3675-4ca4-8088-c75f4fe1bd7c:run:12e60f79-1ca3-47c0-aee6-d67f65bfb839`
**File:** `12e60f79-1ca3-47c0-aee6-d67f65bfb839.jsonl`

System: *"[cron:4f3edb07 daily-review] Read the cron prompt at ehoy/crons/daily-review.md and execute it. Flag immediately if you cannot read this file. Current time: Thursday, May 14th, 2026 - 00:00 (Asia/Singapore) / 2026-05-13 16:00 UTC"*

Body: full Slack channel sweep, sub-agent delegations for slack/calendar/oura/biometrics, written daily-note construction. **Every nightly daily-review since Apr 30 is in this missing pile — that's 19 daily reviews × ~500 KB each ≈ 10 MB of synthesised daily memory that never reached Honcho.**

### Sample 3: Subagent, **May 6 2026, 18:35 SGT**, 473 KB
**sessionKey:** `agent:main:subagent:d2ab2e46-b44f-45b8-ba94-bb5d588a1bd0`
**File:** `2a2e6f1d-c592-4bf4-bb44-dc78d4109c02-topic-1777959408.994379.jsonl`

System: *"Begin. Your assigned task is in the system prompt under **Your Role**; execute it to completion."*

Body: scraping HUD Slack channels and Minh-Jay DMs, then writing `jay-character-analysis.md`, `minh-jay-timeline-full.md`, `preregistered-hypotheses.md`, `quant-stats.md` to `/Users/minh/local/ehoy-data/raw/slack/dm-jay/`. Includes the full `export_jay_dm.py` script (xoxc/xoxd web-auth slack export). **Loss impact: the methodology + scratch reasoning for the Minh-Jay character analysis is on disk but invisible to Honcho memory; future Honcho queries about "how did we analyze Jay's hiring criteria" will turn up empty.**

---

## 6. Edge cases & caveats

- **Unresolved 285 files.** These have no `.trajectory.jsonl` sibling, are not referenced by `sessions.json`, and the user-message content contains no cron tag, no subagent-context block, and no slack channel reference. Many are old subagent runs from Mar 30 – Apr 28 whose parent main-session metadata expired or was deleted before the trajectory could be persisted. Without the original `sessionKey`, the Honcho hid is **unrecoverable** — the conversation content itself is on disk and could be uploaded under a synthesized `unresolved-<sid>` key, but it wouldn't be queryable as part of any "real" Honcho session. Total volume ≈ 50 MB / 285 files. Decision needed from Minh: backfill these under synthetic keys, or accept the loss.

- **Spanning midnight.** I used `st_birthtime` (creation time) for the date bucket, not last-modified, so a session that started 23:55 and ran until 01:00 the next day is bucketed by its **start date**. The "Missing" counter in the day-by-day table is therefore a "session-began-on-this-day" count.

- **Subagent sessionKey UUID ≠ file sessionId.** Subagent JSONL files have UUID A as their on-disk `sessionId` (file basename), but the `sessionKey` is `agent:main:subagent:<UUID B>` where UUID B is the subagent runtime id. They are decoupled. For the unresolved files we couldn't map A → B because the runtime mapping wasn't persisted.

- **Slack `slack` vs `unknown` provider ambiguity.** For each slack sessionKey I checked both `…-slack` AND `…-unknown` variants in Honcho; if either is present the session is considered "present". The backfill manifest emits both candidate hids per slack session so the uploader can choose.

- **Provider for cron is always `unknown`.** Confirmed by inspection of Honcho's existing 136 cron sessions — they all end in `-unknown`, not `-cron`.

- **VPS-archive sessions are not double-counted.** The 185 `agent-main-vps-archive-*` entries in Honcho come from the Mar 22-29 VPS backfill that already shipped; they cover a *different* time window from Mac Mini sessions.

- **No false positives.** Spot-checked 5 "present" cron sessionKeys against Honcho session ids → all matched. Spot-checked 5 "missing" cron sessionKeys → all genuinely return 404 from Honcho.

- **Birthtime reliability.** macOS `st_birthtime` is preserved across `cp` and across the recent VPS-pre-migration archive copy, but a `cp` without `-p` would update it. Spot-checked one file: `00c51cc8-…jsonl` has birthtime `2026-05-19T09:01:33Z` matching the timestamp inside the session.started event — birthtime is trustworthy.

---

## 7. Recommended backfill strategy

**Don't try to write directly via the plugin** (it expects live OpenClaw runtime context). Use the Honcho HTTP API directly, the same way the Mar 22-29 VPS backfill worked.

For each entry in `backfill_manifest.json`:

1. **Pick the target Honcho session id:** for slack sessionKeys, prefer `expected_hid_slack` (matches what the live plugin would produce going forward — observed Honcho convention). For cron/subagent, use `expected_hid_unknown`.
2. **Concatenate the JSONL files in `jsonl_paths` chronological order.** Multiple files sharing a sessionKey (mainly cron jobs with no `:run:` suffix) should fold into one Honcho session.
3. **Extract messages** the same way `helpers.js::extractMessages()` does — strip `LEADING_TIMESTAMP_PREFIX_RE`, strip inbound metadata sentinels, drop noise patterns. Reusing the JS implementation directly via `node` is the safest path (replicating the exact stripping rules in Python is fragile).
4. **POST messages** in batches to Honcho's session endpoints (same code path the Mar 22-29 backfill used; metadata should carry `agentId: "main"` and `isSubagent: true` for subagent keys, with `parentPeerId` if recoverable from `subagent.js` parent map — for historical files the parent map is gone, so just mark `isSubagent: true`).
5. **Mark sessions** with a metadata tag like `{"backfill": "mac-mini-backfill-2026-05-19"}` so we can tell them apart from natively-ingested ones.

### Suggested execution plan

- **Phase A (sanity):** pick 5 missing sessions (3 cron, 1 slack, 1 subagent), backfill them, run `honcho_session` reads to verify content lands cleanly.
- **Phase B (Apr 29 – May 19 blackout, in chronological order):** ~11,500 sessions, ~95 MB. At ~5 requests/sec to Honcho (similar to the VPS backfill rate) this is ~40 min wall clock. Run as a single background script; checkpoint per-day so it can resume.
- **Phase C (sparse pre-Apr 29 stragglers, 9 sessions):** the 1+1+1+1+2+3+ rows pre-Apr 29 — trivial.
- **Phase D (decision needed):** 285 unresolvable files. Either upload under `unresolved-<sid>` synthetic keys (preserve content, no Honcho session linkage) or accept the loss.

### Pre-flight checks before backfill

- Confirm Honcho rate limits / pricing — 11,669 new sessions + millions of messages is a meaningful tier bump.
- Confirm `lastSavedIndex` metadata semantics — the plugin sets this to `messages.length` after each flush. Backfill should write the same metadata so future live plugin runs don't re-upload the same content.
- Confirm peer-creation behavior — `flushMessages()` resolves participant peers from `sender_id` in each user message; the backfill needs to replicate this so peer-cards don't get garbled.

### What we should NOT do

- **Don't backfill via the live plugin / OpenClaw runtime** (e.g. by replaying sessions). The plugin's `lastSavedIndex` skip logic plus the multi-peer config means replay-into-live can produce duplicate or peer-corrupt sessions.
- **Don't migrate to Hermes Agent before backfill completes.** Once these files are touched by a new agent surface, `st_birthtime` and parent-context recovery become harder.

---

## Files written to this directory

```
honcho-backfill-audit/
├── REPORT.md                       (this file)
├── honcho-sessions.json            1037 entries — all current Honcho sessions
├── sid_to_sk.json                  every local sid → resolved sessionKey (or UNRESOLVED:<sid>)
├── final_crossref.json             present/missing/unresolved partitions with file metadata
├── backfill_manifest.json          11,669 missing sessions, sorted by earliest_btime, with JSONL paths
├── expected_missing_hids.json      flat sorted list of 11,669 Honcho ids that should exist
├── top20_largest_missing.json      top 20 largest missing sessions
├── may1316_samples.json            sample missing sessions from May 13-16 blackout
├── sample_dumps.json               first 20 messages from 3 missing sessions (full text)
├── missing_by_date.json            day-by-day missing/present/unresolved totals
├── honcho_id_to_sks.json           reverse: Honcho hid → contributing sessionKeys
└── notraj_inferred.json            classification ladder for files that lacked a trajectory
```

**Ready for backfill execution. Awaiting the main agent / Minh's call on (a) unresolved-files policy and (b) Honcho rate-limit budget.**
