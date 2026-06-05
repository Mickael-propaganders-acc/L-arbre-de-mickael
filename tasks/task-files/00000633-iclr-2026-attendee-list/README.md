# Task #00000633: ICLR 2026 attendee list — programmatic export + downstream enrichment

## Slack Thread

- Channel: `C0ARG5D8G3C` (#admin-and-travel)
- Thread start: `1776731389.689209` (Mon 2026-04-20 17:29 PDT, "carnie, any idea how i can programmatically export the entire ICLR attendee list?")
- Kickoff message from Minh on why: decision-maker targeting for HUD (not the student/recruiting-skewed opt-in DB), decision-deferred until we had a better sense of what was scrapeable.

## Context

ICLR 2026 is Apr 23-27 in Rio de Janeiro (Riocentro). Minh is attending. HUD use case is
sales/recruiting targeting — specifically the *decision-maker cohort* (sponsor-company
employees physically at ICLR), not the student/recruiting-opt-in subset.

Key discovery while researching:
- There is no public/programmatic export of the full registrant list.
- The ICLR sponsor "opt-in recruiting database" (Silver tier $12,500, startup carve-out
  applies to HUD) is mostly students/job-seekers, not decision-makers. Not worth the cost
  for the list alone.
- However, `iclr.cc/chat-directory` has *7,038+ attendees visible by default* because:
  "Authors & speakers are visible by default, change this at any time." — this means
  essentially all registered authors/speakers are enumerable, plus anyone who didn't
  opt to hide.
- Vendelux (third-party, $2-5k) sells an enriched attendee list but accuracy is
  model-inferred (60-80%) and gated behind a demo call.

Architecture decisions made during round 1:
- **Chose:** Playwright-over-CDP (`chromium.connectOverCDP`) attached to a debug-enabled
  Chrome running on Behemoth. User-facing: launch special Chrome with
  `--remote-debugging-port=9222 --user-data-dir=~/tmp/chrome-iclr-profile`, log in once,
  agent drives autonomously from SSH. No cookie extraction, no Chrome relaunch in main
  profile, full automation.
- **Rejected:** DevTools console paste (manual), Whova scrape (ICLR 2026 uses a custom
  ICLR-branded app, not Whova), cookie extraction + curl (Chrome DB is locked while
  running, Keychain access complexity).
- **Skipped (for round 1):** Per-attendee profile page scrape that would yield papers.
  Minh's call: "paper cross-ref can be obtained elsewhere (OpenReview), would slow
  parsing a lot, and we'll re-run closer to conference anyway."

Pacing: 4.5–5.5s randomized per-page delay (user-specified, polite, below any plausible
rate-limit threshold).

## First-run deliverable

**Status: ✅ complete** (2026-04-21 01:01 UTC-3 / Apr 20 21:01 PDT)

Location (on Behemoth):
- `~/local/ehoy-data/raw/iclr/2026/iclr-2026-attendees-20260421-010115.csv` (369 KB)
- `~/local/ehoy-data/raw/iclr/2026/iclr-2026-attendees-20260421-010115.json` (1.1 MB)

Columns: `name, affiliation, events_count, avatar, avatar_alt`

Stats (7,022 unique rows, 19 dupes dropped):
- name: 100.0% populated
- affiliation: 99.1% populated (66 empty — attendees who didn't fill in)
- events_count: 98.2% populated (127 with no listed papers/events — attendees without contributions)
- avatar: 10.1% populated (most users use text-initial bubbles, not uploaded images)

Top affiliations sanity check: Tsinghua (117), Peking (108), Zhejiang (82), Stanford (79),
USTC (78), MIT (71), NUS (70), Seoul National (70), SJTU (69), Oxford (63), Fudan (63),
CMU (61), KAIST (61 + 46 under alt name), Georgia Tech (44), Cambridge (42), NTU (42),
HKUST (41), EPFL (40), NYU (40). Realistic distribution for a major 2026 ML conference.

## Infrastructure artifacts created

All persisted at `~/local/ehoy-data/raw/iclr/2026/` on Behemoth (Mac mini has the same
files synced to `/Users/minh/local/ehoy-data/raw/iclr/2026/` via the earlier
scp + source-of-truth copies).

| File | Purpose |
|------|---------|
| `launch-iclr-chrome.sh` | One-command launcher: debug-enabled Chrome, isolated profile at `~/tmp/chrome-iclr-profile`, port 9222. |
| `iclr-scraper-driver.js` | Playwright-over-CDP scraper. Configurable max rows via CLI arg and `PAGE_PAUSE_MIN_MS`/`MAX_MS` env vars. Timestamped outputs. |
| `scrape-chat-directory.js` | Legacy DevTools console version (same parser, same timestamping). Kept as fallback if CDP approach breaks. |
| `package.json` + `node_modules/playwright` | Minimal npm setup. |

## Round-2 resume plan

When re-running closer to conference (~Apr 22 PDT, day-of or day-before to catch
last-minute registrants):

1. On Behemoth, ensure the debug Chrome is still running (or relaunch via
   `~/local/ehoy-data/raw/iclr/2026/launch-iclr-chrome.sh` and re-login if session expired).
2. Navigate the debug Chrome tab to `https://iclr.cc/chat-directory`, Attendees tab,
   Show: 100.
3. From Carnie: `ssh minh-macbook-pro-behemoth 'cd ~/local/ehoy-data/raw/iclr/2026 && node iclr-scraper-driver.js 10000'`
4. Output lands at `iclr-2026-attendees-{YYYYMMDD-HHMMSS}.csv/json` alongside round-1
   files. Diff against round-1 to see the deltas (new registrants).

Nice-to-haves if we have time:
- Merge rounds programmatically and emit a `diff.csv` of new vs returning attendees.
- Affiliation normalization (fold "CMU, Carnegie Mellon University" and "Carnegie
  Mellon University" into one canonical string; dozens of KAIST variants; etc.). Easy
  Python pass, probably worth it once before handoff to downstream use.
- Cross-ref against sponsor-company list (Anthropic, Google, Citadel, Jane Street,
  D.E. Shaw, Apple, Microsoft, Tencent, Huawei, ByteDance, Salesforce, Turing,
  Prolific, Encord, Normal, WizardQuant, AfterQuery, Handshake, 42, Ant Group) to
  pull out the HUD-ICP sub-list.
- OpenReview enrichment: join this list against OpenReview author profiles to recover
  homepages, Scholar IDs, paper history. Much more valuable for cold outreach.
- Per-attendee profile-page scrape (papers they're on) — explicitly deferred for round 1
  per Minh's note, but the `iclr-scraper-driver.js` card-click flow is straightforward to
  extend if Jay wants it later.

## Round-3+ possibilities (not planned yet)

- **Vendelux demo** — gets the exec/sponsor-BD layer that the `chat-directory` misses.
  Costs $2-5k but may be worth it if round-2 data looks thin on actual sponsor-company
  employees (i.e. if the attendees turn out to be mostly authors and not recruiters/execs).
- **Sponsor ally ask** — DM someone at Anthropic/Google/Citadel/etc. (HUD sponsor list on
  https://iclr.cc/Conferences/2026/Sponsors) for a copy of their opt-in recruiting DB.
  Same student-skewed data but free, and confirms whether the Vendelux layer adds value.
- **Post-conference refresh** — run once more after conference to capture people who
  registered only to attend certain sessions.

## Verification

- [x] Output CSV exists at timestamped path
- [x] Row count matches "Showing X of Y" total on site (7,041 scraped; 19 dupes → 7,022 unique)
- [x] First and last rows parse correctly (alphabetically sorted: "(Andrew) Zhanke Zhou" → "Łukasz Staniszewski")
- [x] Affiliation population >99%
- [x] No "2 events/papers" or similar badge text appearing in affiliation column
- [x] Top institutions look realistic
- [ ] (round-2) Timestamp diff against round-1 shows reasonable delta
- [ ] (round-3 optional) Sponsor-company cross-ref produces the HUD-ICP shortlist

## Progress

### 2026-04-20 18:12 PDT — Research phase
Surveyed options for attendee list export. Concluded: no official export exists; Vendelux
is the paid option; chat-directory scrape is the free high-coverage option. Presented 4
tiers to Minh for forwarding to Jay (CEO).

### 2026-04-20 19:40 PDT — Confirmed attendee directory exists
Minh found `iclr.cc/chat-directory` on phone app: 7,038 entries across 704 pages. Tried
to open ICLR iPad app on Mac → blocked by Secure Boot (Permissive Security policy
disables iOS-on-macOS). Explained fix (boot to Recovery → Reduced Security) but decided
not worth it since we could scrape the web version.

### 2026-04-20 20:19 PDT — Architecture decision
Minh asked about Tailscale'ing in and extracting from his open Chrome. Explained why
that's not possible remotely (cookie DB locked, no CDP port). Proposed three paths:
DevTools console snippet, Playwright-over-CDP with fresh Chrome profile, peekaboo GUI
automation. Minh chose Playwright-over-CDP. Confirmed Behemoth is reachable via
`minh-macbook-pro-behemoth.tailcc8211.ts.net`, Chrome is installed, port 9222 is free.

### 2026-04-20 20:36 PDT — Setup + test run (200 rows)
Copied `iclr-scraper-driver.js` and `launch-iclr-chrome.sh` to Behemoth. Installed
Playwright (no browser download needed since we attach to running Chrome). Minh ran the
launcher, logged in, navigated to chat-directory. First test run extracted *1 row per
page* — DOM parser bug (walked up to the whole list container and treated it as one
card). Inspected DOM via CDP: the actual card selector is `.attendee-card`, 37-100 per
page depending on Show setting. Rewrote parser to iterate cards directly. Also dropped
`profile` column (cards are `role="button"` with no href — JS-only click, no URL to
scrape). Second test: 200/200 clean, affiliation 97.5% populated, Aarash Feizi's badge-
as-affiliation bug fixed.

### 2026-04-20 20:53 PDT — Full run
Minh set Show:100 manually (bootstrap-select widget didn't respond to programmatic
events — needs real click). Updated driver with 4.5–5.5s randomized delay. Ran in
background on Behemoth (PID 28806). 71 pages × ~5s = ~6 min wall time.

### 2026-04-20 21:01 PDT — Scrape complete
7,041 rows collected, 7,022 unique. Outputs at
`iclr-2026-attendees-20260421-010115.{csv,json}`. See "First-run deliverable" section
for stats. Minh decided this is a good save-point; second run closer to conference.

### 2026-04-20 21:21 PDT — Upload to Minh's personal Drive
Minh asked to upload to Drive folder `12ZAxUcYcZy44YsvCCsv8zmg13iMmzKpV`
(personal `minh1228@gmail.com` account). Hit a blocker: `op` CLI hanging on
every invocation in agent-exec subshells. Spent ~30 min diagnosing: stack sample
showed `open()` syscall stuck; traced to `op` reaching into
`~/Library/Group Containers/2BUA8C4S2C.com.1password/` (1Password desktop app
integration) which is in a broken filesystem state on Carnie (every syscall
against it returns `Interrupted system call`). The desktop app isn't even
installed, but `op` reaches for its settings anyway. Fix discovered via
`strings $(which op) | grep OP_`: undocumented env var
`OP_LOAD_DESKTOP_APP_SETTINGS=false` skips the handshake entirely. After setting
it, `op whoami` returns in <1s and full gog chain works. Added to
`~/.openclaw/.env.op` for persistence. Documented in
`architecture/gog.md §Troubleshooting`. Task #00000634 for this fix now archived
as done.

Upload succeeded via `gog drive upload --convert-to sheet`. Initially uploaded
to Minh's personal Drive at his request, then Minh clarified he wanted it in the
HUD work Drive instead — re-uploaded via the `hud.so` gog client to the correct
"Outbound leads - Sales, Hiring, Env buying" folder, personal copy trashed.

**Final location (work account):**
https://docs.google.com/spreadsheets/d/1j_5qxDbn_-CtmCvyJtxM8rJc6TBTEaTm5J4BnJ3ymE0/edit

- Sheet ID: `1j_5qxDbn_-CtmCvyJtxM8rJc6TBTEaTm5J4BnJ3ymE0`
- Parent folder: `1c2JuKrrU9IzjAhbZDWYEyr9URnqeX4fy` ("Outbound leads - Sales, Hiring, Env buying" in HUD Drive)
- Account: `minh@hud.so` via `hud.so` gog client
- Name: `ICLR 2026 Attendees (round 1, 2026-04-21)`

**Validated:** Both gog client + account switching works end-to-end on Carnie after
the op fix. Personal (default client) and work (`--client hud.so`) OAuth tokens both
resolve correctly and can upload to their respective Drives.

## Handoff note

If picking this up later (especially round-2 or beyond):
1. `cat` this README first.
2. Read "Round-2 resume plan" above — it has the exact command sequence.
3. Verify `iclr-scraper-driver.js` still works with current DOM (ICLR may update site
   between now and conference). Re-run the inspect snippet from the 20:36 progress entry
   if cards parse empty.
4. Previous run outputs sit alongside the new ones — diff for deltas.
