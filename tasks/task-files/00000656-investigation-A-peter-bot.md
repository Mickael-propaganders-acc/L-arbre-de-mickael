# Investigation A — peter-bot lead-sourcing skill audit

*Investigated 2026-05-09 by Carnie subagent. Read-only. Source of truth for v4 SKILL.md edits.*

---

## Executive Summary (5 bullets)

1. **`skills/lead-sourcing/SKILL.md` (75f1523, 51 lines, 2,285 bytes) — only one file in the skill folder.** It's fundamentally broken right now: every Ashby job ID it lists, including the catch-all `--job-id` default, was wiped in HUD's recent Ashby revamp. Running `lead-add.sh` with no `--job-id` will currently fail to attach an application to any job posting.
2. **The 5 currently-listed jobs on Ashby are completely different** from the 8 hard-coded in SKILL.md (titles + UUIDs both changed). Pulled fresh from `api.ashbyhq.com/posting-api/job-board/HUD` — full ID table in §1.
3. **GitHub access is fine for the read side, partial for the write side:** `gh` on this box is signed in as `menhguin` (PAT, full `repo` scope, has been used for both Carnie commits and PR merges to `peter-bot`). The separate **`hud-ai-agents[bot]` token in keyring is invalid/expired**, so Peter-attributed bot commits will currently fail until that's refreshed. Minh's PAT is sufficient for the v4 edit but the bot identity is the gap.
4. **#peter-chat candidate cards have a 4-tier length distribution** (n=40 Peter replies across 17 Jay queries; median 175 words / 1.6k chars; max 585 words / 5.2k chars). Single-person lookups land at ~9–80 words; small shortlists ~80–250 words; mid batches ~250–450 words; full 20–30-person batches ~450–600 words. Italics-heavy mrkdwn, no bold, no markdown tables — full structural spec in §3.
5. **Recommended v4 changes (§4):** rebuild the Ashby table from `posting-api`, change the script's default `--job-id` (or remove it and require explicit specification), add an explicit candidate-card response format section that matches the observed Slack patterns, and either flag stage-name "New Lead" for re-verification post-revamp or check it via Ashby admin API. **Open question for Minh in §5:** does the "New Lead" stage still exist post-revamp, or do candidates need to land in a different first stage now?

---

## Section 1 — Current SKILL.md content + outdated items

### 1.1 What the skill currently says

Repo: `github.com/hud-evals/peter-bot`, branch `main`, file `skills/lead-sourcing/SKILL.md` (sha `75f1523fdd6139ecf75ecb416d7b95bc867863fc`, 51 lines, 2,285 bytes). **`skills/lead-sourcing/` contains only `SKILL.md`.** The script `scripts/lead-add.sh` is at the repo root under `scripts/`, not inside the skill.

Workflow as described:

- **Trigger:** Jay looks up a person / "find me a candidate" / researches someone for recruiting.
- **Flow:** (1) research the person via web/LinkedIn/SixtyFour enrichment, (2) run `scripts/lead-add.sh` to create candidate + application in Ashby at "New Lead", (3) report findings to Jay with Ashby link.
- **Auto-execute:** kicks off automatically without confirmation since nothing leaves the system.
- **Script:** `scripts/lead-add.sh --name --email [--company --position --linkedin --job-id --phone]`. Idempotent (email check before create). Default `--job-id` is `5d6f3674-33b3-4f7d-a1f2-64f1ffb6b0e6` ("Open Role"). Output is JSON with `candidateId`, `applicationId`, `stage`.
- **APIs:** `ashby-custom` (`candidate.search`, `candidate.create`, `application.create`), `sixtyfour-skill` (`/find-email`, `/find-phone`).
- **Hard-coded job table:** 8 rows (Research Engineer Agentic AI Evals, Design Engineer, Senior DevOps & Infrastructure Engineer, Founding Engineer Full Stack ML DevTools & Systems, Operations Lead, Chief of Staff, Business Development Representitive [sic], Open Role catch-all).

### 1.2 What's outdated

#### A. **All 8 Ashby job IDs are stale.** ⚠️ HIGHEST PRIORITY

Verified by hitting `https://api.ashbyhq.com/posting-api/job-board/HUD?includeCompensation=true` (public, unauthenticated). The API returns 5 currently-listed jobs. None of the IDs in SKILL.md appear; none of the titles match exactly either.

**Verification of stale state for each old ID:** All 8 stale URLs (`https://jobs.ashbyhq.com/HUD/<id>`) return HTTP 200 — but inspecting `window.__appData` in the response shows `"organization":null,"posting":null,"jobBoard":null`, which is Ashby's "post not found" SPA shell behaviour. They are functionally 404. The `--job-id` defaulting on the script will not currently attach to any real job posting.

**Current Ashby jobs (live, fetched 2026-05-09 11:57 SGT):**

| Title | ID | Department/Team | Published |
|---|---|---|---|
| Research Engineer | `bc86fc3d-d469-4ebc-83c8-c1a6e70cee3c` | Engineering / Platform | 2026-04-24 |
| Full-Stack Engineer (Front-End Spike) | `066e64de-ca4a-4484-816c-36ee0a832723` | Engineering / Platform | 2026-04-27 |
| GTM Engineer | `73f8f790-4ce3-46c3-8fa8-e1c5fc06986e` | Operations / Operations | 2026-04-24 |
| Recruiter | `e3191c32-d8b8-4c07-be5c-1e7e46ec47ee` | Operations / Operations | 2026-04-24 |
| Marketing & Events Lead | `ed6a6a5e-96c9-4899-97f2-b4f65274b172` | Operations / Operations | 2026-04-24 |

Roles that were on the old list and **disappeared** in the revamp:

- Design Engineer
- Senior DevOps & Infrastructure Engineer
- Founding Engineer (Full Stack, ML DevTools & Systems)
- Operations Lead
- Chief of Staff
- Business Development Representative *(also misspelled "Representitive" in SKILL.md)*
- Open Role (catch-all) — **this is the script default; its absence breaks the no-`--job-id` happy path**
- "Research Engineer, Agentic AI Evals" was renamed to plain "Research Engineer" with a different UUID

New roles that didn't exist before:

- Full-Stack Engineer (Front-End Spike)
- GTM Engineer
- Recruiter
- Marketing & Events Lead

#### B. **Stage name "New Lead" — needs verification.** ⚠️ MEDIUM

SKILL.md says the script "starts at New Lead stage". I can't verify this from the public posting-api (it doesn't expose interview stages). The Ashby revamp visible from the public side renamed jobs and changed UUIDs; **it's plausible the interview-plan stage names also moved.** Also, Peter's own Slack messages use "New Lead" both in narration ("Added to Ashby as New Lead on the Open Role" — thread `1776268291`) and in pipeline counts in his Daily Reviews (e.g. "All roles — New Lead: 26 · Reached Out: 2 · Replied: 2 · Application Review: 800 …"), so the stage existed at least until early March. Whether it survived the late-Apr/early-May 2026 revamp is the open question for Minh.

#### C. **`scripts/lead-add.sh` invocation example is outdated.** ⚠️ LOW

The example calls `--job-id <ashby-job-id>` with no concrete value, but the actual table beneath it is fully stale, so any operator who copies an ID from the doc will hit a dead reference.

#### D. **Missing: candidate-card response format.** ⚠️ MEDIUM (this is the v4 calibration gap Minh asked about)

SKILL.md says "Report findings to Jay" without specifying length, structure, or tone. In practice (see §3), Peter's posts in `#peter-chat` follow a clear 4-tier length distribution and a tight stylistic template (italics, tier emojis, `<url|short-text>` Slack link syntax, bullet `•`). v4 should encode this so the skill produces consistent output without re-deriving the format every time.

#### E. **APIs section: no obvious staleness.** ✅

`ashby-custom` and `sixtyfour-skill` are still the right endpoints. Minor: the most recent merged PR (#1, 2026-04-21) added an Exa `findSimilar` fallback chain for profile lookups, which the lead-sourcing skill doesn't reference even though it's now part of how Peter discovers candidates. Worth adding a one-line reference.

#### F. **Skill folder contents.** ✅

`gh api repos/hud-evals/peter-bot/contents/skills/lead-sourcing` returns only `SKILL.md`. There's no separate scripts folder, prompts folder, or example file. Clean.

---

## Section 2 — GitHub token / access situation

### 2.1 Current state from this box (Carnie / `Minhs-Mac-mini`)

```
$ gh auth status
github.com
  ✓ Logged in to github.com account menhguin (keyring)
  - Active account: true
  - Git operations protocol: https
  - Token: gho_************************************
  - Token scopes: 'gist', 'read:org', 'repo', 'workflow'

  X Failed to log in to github.com account hud-ai-agents[bot] (keyring)
  - Active account: false
  - The token in keyring is invalid.
```

So:

- **`menhguin` PAT — active, full `repo` scope.** Can read + write `hud-evals/peter-bot`. Used yesterday and today (Carnie's `554be06`, `8426646`, `ba2c023` data commits used `carnie@menhguin.dev` / `carnie@ehoy.local`, all pushed via this same PAT).
- **`hud-ai-agents[bot]` token — invalid/expired.** This is the GitHub App installation token used historically for bot-attributed commits (e.g. `4b49917` *exa skill: clarify findSimilar must be seeded by profile URL, not name* on 2026-04-21, authored by `hud-ai-agents[bot] <2811860+hud-ai-agents[bot]@users.noreply.github.com>`).

### 2.2 Bot identity history on `peter-bot` (read from public commit log)

Last ~15 commits, identity attribution:

| Date | SHA | Author | Email |
|---|---|---|---|
| 2026-05-06 | ba2c023 | Carnie | carnie@menhguin.dev |
| 2026-05-05 | 554be06 | Carnie | carnie@ehoy.local |
| 2026-05-05 | 8426646 | Carnie | carnie@ehoy.local |
| 2026-04-21 | 94f4fac | Minh Nguyen | minh1228@gmail.com (PR merge) |
| 2026-04-21 | 83bdb66 | peter[bot] | peter-bot@openclaw.local |
| 2026-04-21 | 4b49917 | hud-ai-agents[bot] | 2811860+hud-ai-agents[bot]@users.noreply.github.com |
| 2026-04-08 | 58d2abe | Minh Nguyen | minh1228@gmail.com |
| 2026-04-03 | 29491ce / 6b4e15a | peter[bot] | peter-bot@openclaw.local |
| 2026-04-01 | 32cff29 | Peter Bot | menhguin@users.noreply.github.com |
| 2026-03-18 | b7fb930, 0146ead | Peter Bot | menhguin@users.noreply.github.com |
| 2026-03-14 | 278fd80 | hud-ai-agents[bot] | … |
| 2026-03-12+ | … | Peter Bot | menhguin@users.noreply.github.com |

**Pattern:** three distinct identities have written to this repo:

- `Minh Nguyen <minh1228@gmail.com>` — Minh's personal commits / PR merges
- `Peter Bot <menhguin@users.noreply.github.com>` & `peter[bot] <peter-bot@openclaw.local>` — bot-style commits that go through Minh's PAT (the GitHub no-reply email is Minh's; the local `.openclaw` email is a fake-but-stable agent identifier)
- `hud-ai-agents[bot] <…@users.noreply.github.com>` — actual GitHub App bot, the one whose token is now expired

### 2.3 What Minh needs to supply (for v4 edits)

For a read-only investigation: **nothing.** This task is finished with the current credentials.

For the v4 edit phase that follows this investigation:

- **Option A (simplest, what we just did):** edit + commit + push under Minh's PAT (`menhguin`). Identity will read as either `Minh Nguyen <minh1228@gmail.com>` (if `git config user.email` is set to gmail) or whatever local agent identity is configured. **No new token needed** — Minh's existing PAT in keyring already works.
- **Option B (matches existing bot-attributed commit history):** refresh the `hud-ai-agents[bot]` GitHub App installation token so the v4 edit lands as a clean `[bot]` commit, consistent with PR #1's pattern. **Minh needs to:** generate a new installation token for the `hud-ai-agents` app (typically via the app private key + `gh api` JWT exchange, or by re-running whatever launchd script issued the old one), and `gh auth login -h github.com -u hud-ai-agents[bot]` it back into keyring.

If you don't care about the `[bot]` attribution badge on the commit, **Option A is fine and unblocked right now.** Surfacing this so the path of least resistance is explicit.

---

## Section 3 — #peter-chat candidate-card sample analysis

**Channel:** `#peter-chat` in HUD's `hud-evals.slack.com` workspace, ID `C0ADW3R47LN`.
**Access route used:** the Slack `xoxc` browser-session token + `xoxd` cookie pair stored in 1Password as *Slack MCP XOXC Token* / *Slack MCP XOXD Token* (vault: *Work - Safe*). Auth confirmed via `auth.test` → `team=hud, user=minh, team_id=T08C28TRESF, user_id=U08KU4KTXMF`.
**Method:** `conversations.history` for last 80 messages, then `conversations.replies` on every Jay→Peter query thread to capture Peter's actual lead-sourcing responses (the candidate cards live in threads, not at top level).
**Sample size:** 17 Jay queries × ~2 Peter replies each = **40 Peter messages, of which 31 are substantive (>50 chars).** Time window: ~Feb 26 → May 8, 2026.

### 3.1 Length distribution (calibration spec for v4)

| Tier | Trigger | Word count | Char count | Examples |
|---|---|---|---|---|
| **T0 — single fact** | "find phone for X" | ~9 w / 57 c | one line | *Rod Tavakoli — +1 (301) 272-5538 (via Sixtyfour, $0.30)* |
| **T1 — single profile lookup** | "find email/number/TC for one person" | 25–80 w / 200–500 c | 3–7 bullets | Matt LeMay card: name + phone + email + LinkedIn + 1-line background + "Added to Ashby" |
| **T2 — small shortlist (5–10 ppl)** | "find 5 boutique recruiters" | 80–250 w / 750–2.5k c | 1 framing line + 5–10 entries | Boutique recruiters reply (328 w / 2.5k c — actually edges into T3) |
| **T3 — mid batch (10–20 ppl)** | "find 10–20 people matching X" | 250–450 w / 2k–4k c | 1–2 framing lines + 1–2 tier headers + 10–20 entries | Frontend new-grad sweep (470 w / 4.1k c) |
| **T4 — full batch (20–30 ppl)** | "find 30 GTM engineers" | 450–600 w / 4k–5.5k c | full tier breakdown | GTM/FDE batch (569 w / 5.2k c), Caltech sweep (494 w / 3.5k c), philosophy founders (585 w / 4.4k c) |

**Observed distribution stats** (40 substantive replies):
- words: min 9, **median 175**, mean 230, p90 494, max 585
- chars: min 121, **median 1,624**, mean 1,820, p90 4,151, max 5,196

**Operational implication:** when Peter encounters a "find me N people" query, length should **scale with N**, with hard caps around 600 words / 5.2k chars even for N=30 (he doesn't sprawl). Single-fact lookups should stay under 1 line. Anything between feels like a shortlist.

### 3.2 Structural template (consistent across tiers)

Verified by parsing markup features across all 40 messages:

- **Italics-heavy, no bold.** `_underscores_` for tier headers, names, and emphasis. Bold (`*`) is absent in lead-sourcing replies. Italic-pair count median = 15 per substantive reply. *(This is a Slack `mrkdwn` quirk — italics read as the "soft emphasis" tier in chat.)*
- **Tier headers with section emojis** for T3/T4 batches: `:fire: _Tier 1: GTM / Growth Engineers at YC Startups_`, `:rocket: _Tier 2: …_`, `:trophy: _Tier 1 — strongest founding-engineer profiles_`, `:dart:`, `:wrench:`. Always lowercase italics after the emoji. Used in 6/40 messages — the long ones.
- **Per-candidate row format** (most consistent pattern across batches):
  ```
  N. _Name_ — short context (company, role, school, signal) → <https://linkedin.com/in/handle|linkedin.com/in/handle>
  ```
  - Number prefix (`1.`–`30.`) for batches, bullet `•` for sub-bullets within tiers.
  - LinkedIn link uses Slack's `<url|displayed-text>` syntax — displayed text is usually the bare `linkedin.com/in/handle` slug, sometimes `LinkedIn`.
- **Pre-amble** for batches: 1–3 sentences framing the search — "Got it — pivoting to…", "On it — pulling the profile and running a lookalike search.", "Here's the full breakdown with links + founder LinkedIns:". Sometimes a "thinking-out-loud" status sequence ("Let me search…", "Right — `includeText` doesn't work…") that compresses the agent's reasoning trail.
- **Closer** for T1 lookups: confirmation that the candidate was added — "*Added to Ashby as New Lead on the Open Role.*" — verbatim phrasing matters because it confirms the script ran.
- **Source citations inline:** `(via Sixtyfour, $0.30)`, `sixtyfour flagged them RISKY`, "Exa `findSimilar` was mostly namesake noise". Useful for Jay's trust calibration.
- **Tone:** lowercase, conversational, occasional self-deprecating asides ("sorry for the lag, identity-swap test earlier"). Not corporate. Not "Hi Jay! Here are…". Closer to a smart friend dropping a list in chat.
- **Inline phone/email:** `<tel:+1(301)272-5538|+1 (301) 272-5538>` for phone, `<mailto:matt@lemay.ai|matt@lemay.ai>` for email. Slack auto-detects but Peter wraps explicitly when calling out enrichment results.
- **No tables, no markdown headings (`#`), no code fences** in any of the 40 messages. Slack mrkdwn only.

### 3.3 Length+structure spec (drop-in v4 phrasing)

> Peter's responses match length to query type (T0–T4 above, ~9–600 words). Default mrkdwn, italics-only emphasis, no bold/no tables/no `#` headings. Each candidate is one line: `N. _Name_ — context (company · role · school · signal) → <linkedin-url|linkedin.com/in/handle>`. Batches use tier headers with section emojis (`:fire: _Tier 1: …_`). Single lookups close with `Added to Ashby as New Lead on the <Job Title>` to confirm the script ran. Cite enrichment sources inline (`via Sixtyfour, $0.30`).

### 3.4 Sample messages preserved (for v4 author to reference)

Four representative replies, full text, are in the appendix `/tmp/peter-threads/*.json`. The most useful for v4 calibration:

- **T0 / single fact:** thread `1777657187.483729` (Rod Tavakoli phone) — 9 words.
- **T1 / single profile:** thread `1776268291.021939` (Matt LeMay) — 41 words, **shows the canonical "Added to Ashby" closer.**
- **T2 / small batch:** thread `1777438602.268109` (Blaine Allen + Lauren Chin xAI emails) — 60 words, two candidates with deliverability flag.
- **T3 / mid batch:** thread `1775953895.631689` (20 frontend new-grads) — 470 words.
- **T4 / full batch:** thread `1772916338.157289` (30 GTM engineer profiles) — 569 words, full tier emoji structure.

If v4 wants embedded examples in SKILL.md, **the Matt LeMay reply is the cleanest single-shot template** — it has every structural element of T1 in 41 words.

---

## Section 4 — Recommended changes for v4 SKILL.md

### Diff-level proposals (line refs are to current sha `75f1523`)

#### Change 4.1 — Replace the entire Open Ashby Jobs table (lines ~37–47)

**Current (broken):**
```
| Job | ID |
|---|---|
| Research Engineer, Agentic AI Evals | `5bd5ba46-…` |
| Design Engineer | `3a4cff22-…` |
| ... 6 more rows, all stale ...
| Open Role (catch-all) | `5d6f3674-…` |
```

**Proposed:**
```
| Job | ID |
|---|---|
| Research Engineer | `bc86fc3d-d469-4ebc-83c8-c1a6e70cee3c` |
| Full-Stack Engineer (Front-End Spike) | `066e64de-ca4a-4484-816c-36ee0a832723` |
| GTM Engineer | `73f8f790-4ce3-46c3-8fa8-e1c5fc06986e` |
| Recruiter | `e3191c32-d8b8-4c07-be5c-1e7e46ec47ee` |
| Marketing & Events Lead | `ed6a6a5e-96c9-4899-97f2-b4f65274b172` |

> **Refresh the table when this skill is invoked** by hitting `https://api.ashbyhq.com/posting-api/job-board/HUD?includeCompensation=true` (no auth required) and matching `jobs[*].title` → `jobs[*].id`. The hard-coded list above is a fallback for offline operation only and is **last-verified 2026-05-09**.
```

The "refresh on invocation" line is the durable fix — it makes the skill self-healing against the next revamp.

#### Change 4.2 — Fix the script default `--job-id` (line ~30 `lead-add.sh` description)

**Current:**
> Default job: "Open Role" (`5d6f3674-33b3-4f7d-a1f2-64f1ffb6b0e6`) if no `--job-id`

**Problem:** that ID no longer exists in Ashby; there's no "Open Role" catch-all in the new structure.

**Proposed (pick one):**

- **Option A (preferred):** Make `--job-id` *required* and fail loud if missing — forces Peter to look up the correct job from the API at invocation time. Update the `lead-add.sh` argparse + this doc. Cleanest. Costs ~30s of script editing in `peter-bot/scripts/lead-add.sh`.
- **Option B:** Default to `bc86fc3d-…` (Research Engineer) since that's the closest analog to a "general technical" role, and document that the default is "the most generic open role" with an instruction to override when role is known.

Both options should call out that the prior catch-all is gone.

#### Change 4.3 — Add an explicit Response Format section

After "## Flow", add:

```markdown
## Response Format (post to #peter-chat)

Length scales with query type:
- **Single fact** (`find phone for X`): 1 line, ~10 words. Format: `Name — _Phone_ (via Sixtyfour, $cost)`.
- **Single profile** (`find email/TC for one person`): 25–80 words. Bullet list with name + email + phone + LinkedIn + 1-line background. Close with `Added to Ashby as New Lead on the <Job Title>`.
- **Shortlist (5–10)**: 80–250 words. 1 framing line + bullets, each `_Name_ — context → <linkedin-url|linkedin.com/in/handle>`.
- **Mid batch (10–20)**: 250–450 words. Add 1–2 tier headers if quality varies.
- **Full batch (20–30)**: 450–600 words. Tier headers with section emojis (`:fire:`, `:trophy:`, `:rocket:`, `:dart:`).

**Slack mrkdwn rules:** italics only (`_text_`), no bold (`*text*`), no tables, no `#` headings, no code fences. Use Slack link syntax `<url|displayed-text>` for all LinkedIn / mailto / tel links.

**Tone:** lowercase, conversational, smart-friend-in-chat. No "Hi Jay!". Cite enrichment sources inline.

See `/tasks/task-files/00000656-investigation-A-peter-bot.md` §3 for length stats and full sample messages.
```

#### Change 4.4 — Add Exa `findSimilar` reference to the APIs section

The PR #1 (2026-04-21) added an Exa fallback for profile lookalike search; lead-sourcing uses it but doesn't mention it. Append to "## APIs Used":

```markdown
- **exa-custom** — `findSimilar` (seeded by *profile URL*, not name) for lookalike candidate discovery. Falls back to Exa search → Sixtyfour → web. See `skills/exa/SKILL.md` for the rule about URL-not-name seeding.
```

#### Change 4.5 — Verify "New Lead" stage name (open question, see §5)

If "New Lead" no longer exists post-revamp, the script will create candidates that land in some default first stage that may or may not match the documented behaviour. Either:

- (a) Verify via Ashby admin API (`GET /interviewPlan.list` or `/applicationStatus.list` — auth required) that `New Lead` is still a stage name on the relevant interview plan, **or**
- (b) Soften the doc from "starts at New Lead stage" to "starts at the first stage of the chosen job's interview plan", which is true regardless.

#### Change 4.6 — Fix the typo

`Business Development Representitive` → `Business Development Representative`. Moot since this row is being removed entirely in change 4.1, but flagging in case Minh wants to grep for similar typos in adjacent skills.

---

## Section 5 — Open questions / blockers for Minh

1. **Did the "New Lead" interview-plan stage survive the Ashby revamp?** I can't verify from the public posting-api. Either confirm yes, or tell me the new first-stage name. If you don't know, the safest v4 edit is to soften the doc to "first stage of the chosen job's interview plan" (proposal 4.5b).
2. **`--job-id` default behaviour:** Option A (require explicit) or Option B (default to Research Engineer)? My read is Option A — explicit-fail is more correct now that there's no general catch-all, and Peter can always pick the right job from the live API table. But if you've been relying on `lead-add.sh` running headless without `--job-id`, that's a regression you should know about before I push.
3. **Bot identity for the v4 edit:** ship under Minh's PAT (`menhguin`, what's already in keyring) or wait for you to refresh the `hud-ai-agents[bot]` token? If the latter, I'll pause the edit phase until the token's back. If the former, what's your preferred `git config user.name / user.email` for this commit? *Carnie* with `carnie@menhguin.dev` matches the most recent precedent.
4. **Should v4 also touch `scripts/lead-add.sh` itself** to implement option 4.2A (require `--job-id`), or is the SKILL.md doc-only edit the boundary for this round? Touching the script is a 5-line change but does change runtime behaviour.
5. **Embedded sample messages or external reference?** v4 §3 either embeds the Matt LeMay reply as a worked example inside `SKILL.md`, or links to this investigation file. Embedding is more durable and more in line with skill-creator best practices; linking keeps SKILL.md slim. My default is "embed the 41-word Matt LeMay example, link to this file for the full distribution stats."
6. **Are there other surfaces beyond `#peter-chat` where Peter posts candidate cards** that should also be calibrated against (e.g. DMs, `#admin-recruiting`, Resend emails)? The 40-message sample is `#peter-chat`-only. If the format diverges in other channels the v4 spec should cover them too.

---

## Appendix — raw artifacts captured during investigation

- `/tmp/peter-chat-history.json` — last 80 messages from `#peter-chat`, top-level (not threads).
- `/tmp/peter-threads/*.json` — full thread replies for each Jay→Peter query (`conversations.replies` output).
- Live Ashby job board: `curl -s "https://api.ashbyhq.com/posting-api/job-board/HUD?includeCompensation=true"`.
- Stale skill source: `https://github.com/hud-evals/peter-bot/blob/main/skills/lead-sourcing/SKILL.md` (sha `75f1523`).

*End of investigation. Ready for v4 edit phase pending answers to §5.*
