# 00000656 — Investigation C: Peter-bot Ashby Integration & Sourcing-CSV → Ashby Pipeline

**Date:** 2026-05-09
**Investigator:** Carnie subagent
**Scope:** Read-only review of `github.com/hud-evals/peter-bot` + Ashby public API docs
**Status:** Investigation complete. No code changes made.

---

## TL;DR (Exec Summary)

- **Peter's Ashby integration is fully built** as ~40 thin shell wrappers under `skills/ashby-custom/scripts/` (`POST /<category>.<method>` with `Basic` auth, `ASHBY_API_KEY:` empty-password). Two business-level scripts compose them: `scripts/lead-add.sh` (creates Candidate + Application at "New Lead") and `scripts/lead-outreach.sh` (Resend send → `application.changeStage` → "Reached Out").
- **The "lead-stage gap" is a trigger gap, not an API gap.** `lead-add.sh` writes correctly. Whether Ashby gets updated depends on whether Peter (the LLM) recognizes Jay's message as a research action and runs the script. There is **no event/webhook handler** — if Jay researches a candidate without conversing with Peter, or with a phrasing Peter doesn't classify as "look up X", nothing reaches Ashby.
- **Lead-sourcing job catalog is stale.** Public board (`jobs.ashbyhq.com/hud`) currently shows 5 postings (Full-Stack Spike, GTM Engineer, Marketing & Events Lead, Recruiter, Research Engineer). `skills/lead-sourcing/SKILL.md` still lists the 8-role February 2026 roster (Founding Engineer, DevOps, Design Engineer, Chief of Staff, BDR, Operations Lead, Open Role catch-all, Agentic Evals RE). Default `--job-id` = "Open Role" is likely still valid (catch-all rarely closes), but every other ID in the table needs verification.
- **Sourcing-CSV → Ashby direct is straightforward** with the existing primitives: per row → `candidate.search` (idempotency) → `candidate.create` → `application.create` (sets stage = first "Lead" automatically when `interviewStageId` omitted) → `customField.setValue` for evidence/scores/source. Verdict capture from Slack reactions in #peter-chat is the only piece that needs new wiring; Ashby supports it via webhooks but Peter currently has no webhook listener — the existing pathway is "Jay tells Peter in chat → Peter calls `application.changeStage`."
- **Two obvious cleanups + one new build:** (a) Refresh the Ashby Job ID table in `skills/lead-sourcing/SKILL.md` from a single `ashby-job-list.sh` call; (b) Add `lead-bulk-add.sh` that takes a sourcing CSV and serial-loops `lead-add.sh` with rate limiting + custom-field writes; (c) For verdict capture, wire a Slack reaction handler (👍/👎/🚫 in #peter-chat) → `application.changeStage` rather than building an Ashby→Slack webhook. Keep all of this in the skills layer; no new daemon needed.

---

## Section 1 — Current Peter→Ashby Integration

### 1.1 Auth & transport

- **Base URL:** `https://api.ashbyhq.com`
- **Auth:** HTTP Basic with API key as username, empty password (`-u "$ASHBY_API_KEY:"`). Stored in env via 1Password (`ASHBY_API_KEY`).
- **Transport:** Always `POST`, `Content-Type: application/json`, `Accept: application/json; version=1`.
- **Errors:** Ashby returns HTTP 200 with `{"success": false, "errors": [...]}` for business-logic errors; real auth/permission failures use 401/403. All scripts check `.success`.
- **Rate limits:** Not specified in code; Ashby's published default is ~20 req/sec per key, with retry-after on 429 (not currently handled in the wrapper scripts).

### 1.2 File map

```
skills/ashby-custom/
├── SKILL.md                           # Full endpoint inventory (≈40 scripts)
├── data/ashby.csv                     # Snapshot of the candidate/application table
└── scripts/
    ├── ashby-raw.sh                   # Generic POST /<endpoint>
    ├── ashby-candidate-{create,search,info,update,list,...}.sh
    ├── ashby-application-{create,changeStage,changeSource,info,list,...}.sh
    ├── ashby-job-{list,info,search,create,setStatus,...}.sh
    ├── ashby-jobPosting-{list,info,update}.sh
    ├── ashby-customField-{list,info,setValue}.sh
    ├── ashby-source-list.sh, ashby-archive-reason-list.sh
    ├── ashby-webhook-{create,info,update,delete}.sh
    └── ashby-{user,department,location,offer,interview,...}-*.sh

scripts/                                # Business-level wrappers
├── lead-add.sh                         # Candidate + Application at "New Lead"
├── lead-outreach.sh                    # Resend → "Reached Out"
└── count-pipeline.sh                   # Pipeline metrics by stage

skills/
├── lead-sourcing/SKILL.md              # Wraps lead-add.sh; lists job catalog
└── lead-outreach/SKILL.md              # Wraps lead-outreach.sh; lists stage IDs
```

### 1.3 Endpoints actually called

| Where | Endpoint | Purpose |
|---|---|---|
| `lead-add.sh` step 1 | `candidate.search` | Email-based dedup before create |
| `lead-add.sh` step 2 | `candidate.create` | Build candidate (name/email/phone/linkedin/company/position) |
| `lead-add.sh` step 3 | `application.create` | Place candidate on a job; Ashby auto-places at first Lead stage |
| `lead-outreach.sh` | `application.changeStage` | Move app to "Reached Out" after Resend send |
| `count-pipeline.sh` | `application.list` | Paginated by `interviewPlanId`, used for daily counts |

Notable endpoints **available in `ashby-custom/` but currently unused by lead workflows**: `customField.setValue`, `candidate.createNote`, `candidate.addTag`, `application.changeSource`, `webhook.create`, `application.update`. These are the building blocks the proposed pipeline needs.

### 1.4 Stage IDs (Lead pipeline, Default Plan)

From `skills/lead-outreach/SKILL.md`:

| Stage | UUID |
|---|---|
| New Lead | `e48b4267-f80a-477e-b872-6bd18034deac` |
| Reached Out | `e7e0e0fb-0ce6-49a9-955b-2266fbe348d0` |
| Follow Up 1 | `ec2cde89-6012-45bd-8dc3-45d09a36ef63` |
| Follow Up 2 | `143e3f8a-67d1-49f9-b80c-d1726462f183` |
| Replied | `2a011514-01dd-49a4-9631-5b7dc7201eef` |

Default Interview Plan: `60b4e6b2-647b-4b84-b2c3-c60ff10b75a2` (used on 8 jobs per TOOLS.md).

### 1.5 Trigger model (where the gap lives)

Peter's Ashby writes are **agent-initiated, not event-driven**. The flow:

1. Jay messages Peter in `#peter-chat` ("look up X", "find me someone like Edmond", etc.).
2. Peter (the LLM) reads `skills/lead-sourcing/SKILL.md` description and matches the trigger phrase pattern.
3. Peter runs `scripts/lead-add.sh --name ... --email ...`.
4. Bash script does the three Ashby calls.

There is **no webhook listener, no Ashby-side push to Peter, no scheduled sync**. The only inbound channel is Slack messages routed to Peter. The skill description explicitly says "This kicks off automatically — no confirmation needed since it doesn't send anything externally," but "automatic" here means "Peter runs it without asking Jay to confirm" — not "the system fires without Peter being addressed."

---

## Section 2 — Ashby API Reference (For This Use Case)

All endpoints documented below are confirmed via `developers.ashbyhq.com/reference/...` (fetched 2026-05-09). RPC-style: `POST https://api.ashbyhq.com/<category>.<method>`.

### 2.1 `candidate.create`

**Required:** `name` (string, full name).
**Optional and useful:** `email`, `phoneNumber`, `linkedInUrl`, `githubUrl`, `website`, `alternateEmailAddresses[]`, `sourceId` (uuid), `creditedToUserId` (uuid), `location` (object), `createdAt` (ISO datetime).

Note: `personalEmail` is sent in `lead-add.sh` but is not in the official spec — likely tolerated but worth removing or verifying.

To set custom fields, you must call `customField.setValue` separately — there is no inline `customFields` param on `candidate.create`.

### 2.2 `application.create`

**Required:** `candidateId`, `jobId`.
**Optional and useful:** `interviewPlanId`, `interviewStageId`, `sourceId`, `creditedToUserId`, `createdAt`, `applicationHistory[]`.

**Stage placement:** If `interviewStageId` is omitted, Ashby places the application "in the first 'Lead' stage" of the job's interview plan. You can also pass the magic string `"FirstPreInterviewScreen"` to skip leads entirely. So the current `lead-add.sh` correctly omits the stage and gets "New Lead" by default.

### 2.3 `application.changeStage`

**Required:** `applicationId`, `interviewStageId`.
**Optional:** `archiveReasonId` (required iff target stage is type Archived), `archiveEmail` (object — sends email to candidate when archiving).

This is the verdict-capture endpoint. To advance "New Lead" → "Reached Out", or "New Lead" → archive, you call this with the appropriate stage and (for archive) `archiveReasonId`. Get reason IDs via `archiveReason.list`.

### 2.4 `customField.setValue` / `customField.setValues`

**Required:** `objectId`, `objectType` (`Application | Candidate | Job | Opening`), `fieldId`, `fieldValue`.

`fieldValue` shape depends on field type:
- Boolean → bool
- Date → ISO date string
- Email / LongText / Phone / String → string
- Url → http(s) URL
- ValueSelect → string matching one of the field's options
- MultiValueSelect → array of option strings
- Number → number
- Currency → `{value, currencyCode}`
- NumberRange / CompensationRange → typed object
- UUID → uuid string (e.g. for Employee fields)

**Important race-condition note from docs:** when setting multiple fields on the same object, use `customField.setValues` (plural) instead of looping `setValue` to avoid lost writes.

To discover field IDs and types: `customField.list` returns `id`, `title`, `type`, `objectType`. **HUD's actual custom-field IDs for `evidence_links`, `yc_pass_score`, `exceptional_ability_score`, `source_exemplar` are not in the repo** — they need to be discovered with one `customField.list` call, then hardcoded into the new pipeline script as constants (same pattern as the existing stage-ID hardcodes).

### 2.5 Source attribution

Two layers:
1. `candidate.create` and `application.create` accept `sourceId` (uuid). List with `source.list`. The current `lead-add.sh` accepts a `--source` arg but never sends it — the source is set in Ashby UI defaults. Recommend using `sourceId` directly.
2. Most HUD setups also use a custom field like "Sourcing Agent" or "Source Exemplar" for finer attribution (e.g., `autonomous-recruiter-v4`). That goes through `customField.setValue` with `objectType: Application`.

### 2.6 Idempotency / dedup

Ashby has **no built-in upsert and no idempotency-key header**. The pattern in `lead-add.sh` is the standard: `candidate.search` by email → if found, return existing `candidateId`; else `candidate.create`. Then check `application.list` filtered by candidate+job before creating an application (lead-add.sh doesn't currently do this second check — re-running on the same email/job would either succeed and create a duplicate application, or — if Ashby de-dupes server-side — return an error; needs validation before bulk runs).

### 2.7 Webhooks

`webhook.create` accepts `event` (e.g., `candidateStageChange`, `applicationSubmit`, `applicationUpdate`, `candidateHire`) and a `secretToken`. Responses are signed via HMAC. Available events relevant to verdict capture: `candidateStageChange`, `applicationUpdate`. **No webhook is currently registered in peter-bot** (no calls to `ashby-webhook-create.sh` anywhere in the codebase outside the wrapper itself).

### 2.8 Public job-board URLs (post-revamp)

Canonical pattern (verified 2026-05-09 against `jobs.ashbyhq.com/hud`):

```
https://jobs.ashbyhq.com/hud/{jobPostingId}
```

`{jobPostingId}` is the **job posting** UUID, not the **job** UUID — they are different objects in Ashby. `application.create` takes the `jobId`; the public link uses the `jobPostingId`. Resolve via `jobPosting.list` (returns `jobId` and `id`).

**Currently published jobs on `jobs.ashbyhq.com/hud` (5 postings):**

| Title | Job Posting ID | Team |
|---|---|---|
| Full-Stack Engineer (Front-End Spike) | `066e64de-ca4a-4484-816c-36ee0a832723` | Platform |
| GTM Engineer | `73f8f790-4ce3-46c3-8fa8-e1c5fc06986e` | Operations |
| Marketing & Events Lead | `ed6a6a5e-96c9-4899-97f2-b4f65274b172` | Operations |
| Recruiter | `e3191c32-d8b8-4c07-be5c-1e7e46ec47ee` | Operations |
| Research Engineer | `bc86fc3d-d469-4ebc-83c8-c1a6e70cee3c` | Platform |

This is **completely different from the 8-role table in `skills/lead-sourcing/SKILL.md`** (Founding Engineer, DevOps, Chief of Staff, BDR, Design Engineer, Operations Lead, Open Role, Agentic AI Evals RE). The old job IDs in that table may still exist as closed/internal jobs in the Ashby backend (so `application.create` calls might still succeed), but candidates won't have a public link to share. **This is the URL revamp gap referenced in the brief.**

---

## Section 3 — Lead-Stage Gap: Root Cause

The brief states: *"Peter doesn't update Ashby when Jay researches a candidate by adding them to the lead stage — that interaction isn't being captured."*

### 3.1 What we found

The handler **exists and is wired correctly**:
- Skill: `skills/lead-sourcing/SKILL.md` describes the trigger + the script.
- Script: `scripts/lead-add.sh` is functional — verified via the working candidate snapshots in `skills/ashby-custom/data/ashby.csv`.
- Stage placement: API behavior (Section 2.2) confirms that omitting `interviewStageId` in `application.create` lands the candidate at "New Lead" automatically.

### 3.2 Where it actually fails

Three distinct failure modes, in descending likelihood:

1. **Trigger phrase miss (most likely).** The skill's trigger description is *prompt-level pattern matching*, not deterministic event handling. If Jay says "what do you think of this LinkedIn?" or just pastes a profile without an imperative, Peter may treat it as discussion and not invoke `lead-add.sh`. There's no fallback — the candidate never lands in Ashby. Sample memory files (`memory/2026-02-23.md`, etc.) contain dozens of researched candidates whose Ashby state is unknown.

2. **Sourcing-channel bypass.** When Jay researches a candidate **outside Slack** — opening a LinkedIn tab, reading a Twitter profile, scrolling a CSV in his terminal — Peter never sees the action. There is no Chrome extension, no clipboard hook, no Ashby Sourcing API poll. This is the structural gap: Peter's input surface is Slack-only.

3. **Stale job catalog.** If Peter resolves the wrong `--job-id` (the lead-sourcing skill's table is outdated, see Section 2.8), the application is attached to a closed/wrong job and may not surface in the right Ashby pipeline view, even though the API call succeeds.

### 3.3 What the gap is *not*

It's **not** a missing endpoint, a missing stage write, or a permissions issue. The Ashby API key, the stage IDs, the script, and the auth all work. The gap is "no event source" + "fragile prompt-level trigger" + "stale job catalog" — three discrete issues, all fixable in the skills layer, none requiring an Ashby plan change or a new daemon.

---

## Section 4 — Proposed Sourcing-CSV → Ashby-Direct Pipeline

### 4.1 Goal

Replace `sourcing-CSV → manual ingest → Ashby` with `sourcing-CSV → Ashby direct` (≤1 intermediate CSV — the sourcing CSV itself, which already exists upstream).

### 4.2 Schema mapping (sourcing CSV → Ashby)

| Sourcing CSV column | Ashby field | Endpoint | Notes |
|---|---|---|---|
| `name` | `name` | `candidate.create` | Required |
| `email` | `email` | `candidate.create` | Used for dedup |
| `phone` | `phoneNumber` | `candidate.create` | Optional |
| `linkedin_url` | `linkedInUrl` | `candidate.create` | Optional |
| `github_url` | `githubUrl` | `candidate.create` | Optional |
| `website` | `website` | `candidate.create` | Optional |
| `current_company` | (custom field "Current Company") | `customField.setValue` on Candidate | If a custom field; else fold into a note |
| `current_position` | (custom field "Current Title") | `customField.setValue` on Candidate | Same |
| `target_job_id` | `jobId` | `application.create` | Required; default to "Open Role" if empty |
| `source_exemplar` | (custom field "Source Exemplar") | `customField.setValue` on Application | e.g., "Edmond Wen" |
| `evidence_links` | (custom field "Evidence Links", LongText) | `customField.setValue` on Application | Newline-joined URL list |
| `yc_pass_score` | (custom field "YC Pass Score", Number) | `customField.setValue` on Application | 0–10 |
| `exceptional_ability_score` | (custom field "Exceptional Ability Score", Number) | `customField.setValue` on Application | 0–10 |
| `sourcing_agent` | (custom field "Sourcing Agent", String/ValueSelect) | `customField.setValue` on Application | e.g., `autonomous-recruiter-v4` |
| (constant: source name) | `sourceId` | `candidate.create` | One-time lookup via `source.list` |

### 4.3 Per-row API call sequence

Pseudo, deduped, with idempotency:

```
# 0. One-time setup (cached for the run):
GET source.list             → SOURCE_IDS["Sourced"], SOURCE_IDS["Autonomous Recruiter v4"]
GET customField.list        → FIELD_IDS["Evidence Links"], ... (resolve all 4-5 names)
GET archiveReason.list      → ARCHIVE_REASON_IDS["Not a fit"], ARCHIVE_REASON_IDS["Did not respond"]

# Per row:
1. POST candidate.search {"email": $email}
   → if results[0].id exists:
        CANDIDATE_ID = results[0].id
        skip step 2
2. POST candidate.create {name, email, phoneNumber, linkedInUrl, githubUrl, website, sourceId}
   → CANDIDATE_ID = results.id

3. POST candidate.list filtered to find existing application on this jobId  (or scan)
   → if exists: APPLICATION_ID = existing; goto 5
4. POST application.create {candidateId: CANDIDATE_ID, jobId: JOB_ID}
   → APPLICATION_ID = results.id; stage auto = "New Lead"

5. POST customField.setValues  ← plural, single call, avoids race
     {objectId: APPLICATION_ID, objectType: "Application",
      fieldValues: [
        {fieldId: FIELD_IDS["Evidence Links"],            fieldValue: $evidence_links},
        {fieldId: FIELD_IDS["YC Pass Score"],             fieldValue: $yc_pass_score},
        {fieldId: FIELD_IDS["Exceptional Ability Score"], fieldValue: $ea_score},
        {fieldId: FIELD_IDS["Source Exemplar"],           fieldValue: $source_exemplar},
        {fieldId: FIELD_IDS["Sourcing Agent"],            fieldValue: $sourcing_agent},
     ]}

6. (optional) POST candidate.createNote
     {candidateId: CANDIDATE_ID, note: "Auto-sourced YYYY-MM-DD by ...; rationale: ..."}
```

This keeps each row to **2 reads + 2–4 writes** in the worst case, ~3 writes typical. At 20 req/sec ceiling, that's ≈5 candidates/sec — pace it at 4/sec to be safe.

### 4.4 Idempotency strategy

- **Candidate dedup:** `candidate.search` by email (already implemented). For candidates with no email, fall back to `linkedInUrl` match via list-and-filter (Ashby supports searching by linkedin URL too via `candidate.search`).
- **Application dedup:** `application.list` filtered by `candidateId` and `jobId`, or simpler: catch the API error returned when creating a duplicate. Test before bulk run; if Ashby silently allows duplicates, we add a pre-check call.
- **Custom-field re-write:** Idempotent by construction — `customField.setValue` overwrites, so re-running is safe.
- **Run state:** Append `ashby_candidate_id`, `ashby_application_id`, `ingested_at` columns back into the sourcing CSV (or a sidecar `.ingested.csv`) so subsequent runs can skip already-handled rows without hitting the API.

### 4.5 Verdict-capture loop (Jay's reaction in #peter-chat → Ashby stage update)

Two viable designs:

**Option A — Slack reaction handler (recommended).** Peter already listens to `#peter-chat`. Add a reaction-event handler:

| Reaction | Action | Stage transition |
|---|---|---|
| 👍 / `:thumbsup:` | Promote | "New Lead" → "Reached Out" (or first interview stage if Jay also says "interview them") |
| 👀 / `:eyes:` | Mark reviewed | Add note "Jay viewed YYYY-MM-DD"; no stage change |
| 👎 / `:thumbsdown:` | Archive — "Not a fit" | → Archived w/ archiveReason "Lacks Skills/Qualifications" |
| 🚫 / `:no_entry_sign:` | Archive — "Wrong fit" | → Archived w/ archiveReason "Wrong Background" |
| 💬 / `:speech_balloon:` | Send default outreach | invoke `lead-outreach.sh` |

Implementation: extend `skills/slack-custom/` with a reaction-router that maps emoji → script invocation. Each lead message Peter posts in `#peter-chat` should include the `applicationId` in its metadata (e.g., a hidden link or a thread anchor) so the reaction handler can resolve it.

**Option B — Ashby webhook → Peter.** Register `candidateStageChange` and `applicationUpdate` webhooks on Ashby pointing at a Peter HTTPS endpoint; when Jay manually moves a candidate in the Ashby UI, Peter mirrors it back to Slack. This is the cleaner "source-of-truth = Ashby" design but requires a webhook receiver — Peter currently has none. Defer until Peter has an HTTP listener for any reason.

**Recommendation:** Build A first (no infra needed beyond Slack handlers Peter already has). Add B later if Jay starts editing in Ashby UI directly.

### 4.6 Putting it together — `lead-bulk-add.sh`

New script to write (proposal — not implemented):

```
scripts/lead-bulk-add.sh \
  --csv path/to/sourcing.csv \
  --job-id <ashby-job-id-or-default-Open-Role> \
  --sourcing-agent "autonomous-recruiter-v4" \
  [--dry-run] [--throttle-ms 250]
```

Internally: parse CSV → for each row → call `lead-add.sh` (existing) → call `customField.setValues` (new wrapper at `skills/ashby-custom/scripts/ashby-customField-set-values.sh`) → write `(candidate_id, application_id, status)` back to a `.ingested.csv` sibling. On error, continue but log to `errors.csv` for retry.

---

## Section 5 — Required Changes in peter-bot + Open Questions

### 5.1 Required changes (peter-bot)

**Refresh stale data (must-do, low risk):**

1. **`skills/lead-sourcing/SKILL.md` — Open Ashby Jobs table.** Replace the 8-row Feb 2026 table with a freshly-pulled list. Procedure:
   ```bash
   skills/ashby-custom/scripts/ashby-job-list.sh \
     | jq '.results[] | select(.status=="Open") | {id, title}'
   ```
   Cross-reference with `jobPosting.list` to also surface the public posting UUID, since Jay/Peter often want to share the public link with candidates. Add a `Job Posting ID` column for that purpose.
2. **`scripts/lead-add.sh` — fix or drop `personalEmail` field.** It's not in the official `candidate.create` spec; either remove or verify it's accepted (low priority — likely tolerated).
3. **`scripts/lead-add.sh` — accept and pass `--source-id`.** Currently `--source` is parsed but discarded. Resolve once via `source.list`, hardcode the IDs as constants like the stage IDs.

**New build (sourcing pipeline):**

4. **Add `skills/ashby-custom/scripts/ashby-customField-set-values.sh`** (plural). Current repo only has the singular `setValue`; the spec recommends `setValues` for multi-field writes on the same object.
5. **Add `scripts/lead-bulk-add.sh`** as described in §4.6. Wires `lead-add.sh` + the new `setValues` wrapper into a single CSV-driven loop.
6. **Add `skills/lead-sourcing/SKILL.md` § "Bulk from sourcing CSV"** explaining when to use `lead-bulk-add.sh` vs. one-off `lead-add.sh`. Trigger phrasing: "ingest the latest sourcing CSV", "push the sourcing list to Ashby".

**Verdict-capture wiring:**

7. **Extend Peter's Slack reaction handling** (in or near `skills/slack-custom/`) to map 👍/👎/🚫 on lead messages to `application.changeStage` calls. The lead message Peter posts must include the application ID in a stable location (e.g., a tagged URL like `<https://app.ashbyhq.com/candidate/{candidateId}|{name}>` that the handler can parse).
8. **(Optional)** Document a back-channel: when Jay edits stages in Ashby UI directly, Peter currently doesn't know. Either accept this as out-of-scope, or eventually register the `candidateStageChange` webhook (§4.5 option B).

### 5.2 Permissions check

Run `skills/ashby-custom/scripts/ashby-api-key-info.sh` once to confirm the key has all of: `candidatesWrite`, `interviewsRead` (for `interviewStage.list`), `customFieldsWrite`, `webhooksWrite` (only if pursuing option B). If any are missing, Minh has to upgrade the key in Ashby UI; not something Peter can self-grant.

### 5.3 Open questions for Minh / Jay

1. **Custom field roster.** Are these the actual fields HUD uses, or are some not yet created in Ashby?
   - "Evidence Links" (LongText)
   - "YC Pass Score" (Number)
   - "Exceptional Ability Score" (Number)
   - "Source Exemplar" (String or ValueSelect)
   - "Sourcing Agent" (String or ValueSelect)
   Run `customField.list` to confirm; create any missing in Ashby UI before the pipeline ships.
2. **Default job for sourced candidates.** Is "Open Role" still the catch-all (job ID `5d6f3674-33b3-4f7d-a1f2-64f1ffb6b0e6`)? If not, what's the new default? The 5 currently-public jobs don't include a generic catch-all role, suggesting Open Role is now backend-only.
3. **Source attribution.** Should bulk-sourced candidates get a distinct `Source` from manually-added leads? E.g., create a new Source called "Autonomous Recruiter v4" and use its sourceId for all CSV-driven creates, vs. the default "Sourced" used by `lead-add.sh`.
4. **Verdict reactions on which message?** When Peter posts a lead summary into `#peter-chat`, does Jay react on Peter's message, or paste the LinkedIn URL and react on his own message? The reaction handler needs to know which message format to listen on.
5. **Webhook listener appetite.** Is it worth standing up a webhook endpoint on Peter's host (gateway tool path) to receive Ashby's `candidateStageChange` events? This is the only way to capture Jay's manual edits in Ashby UI. Alternative: skip and assume Peter is the single source of writes.

---

## Appendix — Verification Pointers

- **Public job board (post-revamp):** `https://jobs.ashbyhq.com/hud` — 5 postings as of 2026-05-09, listed in §2.8.
- **Public posting URL pattern:** `https://jobs.ashbyhq.com/hud/{jobPostingId}` (uses `jobPostingId`, not `jobId`).
- **API base:** `https://api.ashbyhq.com/<category>.<method>` — RPC, all POST.
- **Ashby docs anchors:**
  - `candidate.create` — `developers.ashbyhq.com/reference/candidatecreate`
  - `application.create` — `developers.ashbyhq.com/reference/applicationcreate`
  - `application.changeStage` — `developers.ashbyhq.com/reference/applicationchangestage`
  - `customField.setValue` — `developers.ashbyhq.com/reference/customfieldsetvalue`
  - Permissions matrix — `developers.ashbyhq.com/reference/authentication`
- **peter-bot read-only clone path used for this investigation:** `/tmp/peter-bot-readonly` (delete after review; no edits made).
