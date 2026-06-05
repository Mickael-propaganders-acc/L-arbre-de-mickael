# ehoy-data Reference

*Last verified: 2026-06-03*

Canonical reference for the [ehoy-data](https://github.com/menhguin/ehoy-data) repo — the "nerves" of the [three-repo ehoy ecosystem](https://github.com/menhguin/ehoy#the-three-repos) (brain = `ehoy`, nerves = `ehoy-data`, agent identity = `carnie-the-carnifex`). Kept separate to hold large files (LFS) and sensitive data out of the main brain. Update this file when structure changes; the repo README points here.

- **GitHub:** `github.com/menhguin/ehoy-data`
- **Local (Mac mini Carnie + Behemoth):** `~/local/ehoy-data/`
- **Carnie VPS:** `~/local/ehoy-data/`

---

## Layout

```
ehoy-data/
├── README.md                          # Three-repo framing + pointer to this file
├── .gitattributes / .gitignore        # LFS tracking + gitignored paths
├── archive/                           # Historical docs (e.g. INTERFACE.md, superseded by this file)
├── admin-documents/                   # GITIGNORED. Sensitive scans (passport/visa, RFE petitions). Local-only.
├── backups/                           # GITIGNORED. Local debug logs (honcho nuke/reingest), tool safety archives (bird).
├── processed/                         # Agent-generated outputs (writes from ehoy scripts/crons)
│   ├── 1password-probe/               # 1P scope-probe results (task #709, May 2026)
│   ├── classification/                # Google Drive document classification logs
│   ├── daily-reviews/                 # Nightly daily-review cron outputs (YYYY-MM-DD.md)
│   ├── hermes-migration/              # Hermes migration baseline + probe captures (task #693)
│   ├── honcho/                        # Honcho memory exports / snapshots
│   ├── hud/                           # HUD work artifacts (merged 2026-06-03):
│   │   ├── hiring/                    #   triage outputs (Jiarui forwards, dated batches)
│   │   ├── notion-export-2026-05-26/  #   one-shot HUD Notion workspace export
│   │   └── slack-dms/                 #   per-counterparty Slack DM exports (hansel, jay, rec-channels)
│   ├── photos/                        # Geotag CSVs + photo-derived data
│   ├── portfolio-snapshots/           # IBKR portfolio JSON snapshots (timestamped)
│   ├── research-reports/              # Deep-research outputs split by provider
│   │   ├── claude/                    # Claude-authored research reports
│   │   ├── exa/                       # Exa deep-research outputs
│   │   ├── misc/                      # Other / mixed-source
│   │   └── sixtyfour/                 # Sixtyfour profile enrichment outputs
│   └── transcripts/                   # Compaction transcripts (journal.txt)
└── raw/                               # Raw exports from external sources
    ├── active-windows/                # 30-sec app focus CSV (Feb 21 – Mar 8 2026)
    ├── app-usage/                     # App usage exports (daily/)
    ├── apple-health/                  # Apple Health exports
    ├── chase-bank/                    # Chase US transactions (CSV)
    ├── chatgpt/                       # ChatGPT conversation exports (JSON, LFS)
    ├── dbs/                           # DBS/POSB statements (60 PDFs 2021–2025) + transaction CSVs
    ├── gauge/                         # Gauge biomarker exports
    ├── gmail/                         # Planned — task prompt only, no data yet
    ├── google-chrome/                 # Session Buddy + daily visit CSVs (Feb 21 – Mar 7 2026)
    ├── health/                        # Medical records (WAIS/TOVA/Conners PDF, Innoquest 2024-10-16)
    ├── home-assistant/                # HA snapshots + exports (~71 MB)
    ├── hud/                           # HUD telemetry: inference-usage-365d.jsonl, pull-state, etc.
    ├── ibkr/                          # IBKR exports (statements, activity)
    ├── iclr/                          # ICLR 2026 paper crawl (718 files, 118 MB)
    ├── iherb/                         # iHerb order receipts (auto via gog)
    ├── iras-tax-forms/                # IRAS (SG tax authority) NOA + tax form acknowledgements (was raw/iras/ + raw/taxes/ pre 2026-06-03)
    ├── knowledgeC-snapshots/          # macOS knowledgeC.db monthly archives (LFS); daily/ is gitignored
    ├── lac/                           # LAC SG order receipts (PDFs, Dec 2024 – Nov 2025)
    ├── location-backfill/             # Location history backfill data
    ├── luma/                          # Luma event-attendee scrapes (hud-hiring path; see architecture/luma.md)
    ├── misc/                          # One-off probes that belong with data (1p-scope-probe-task709, hermes-migration-probes)
    ├── neurips2026/                   # NeurIPS 2026 paper crawl
    ├── notion/                        # Notion exports
    ├── nucleus-genomics/              # Nucleus Genomics raw export
    ├── openreview/                    # OpenReview bulk crawl (2289 files, 56 MB)
    ├── oura/                          # Oura ring daily JSON (624 files, 16 MB)
    ├── pocket/                        # Pocket AI device recordings
    ├── reddit/                        # Reddit GDPR export (38 CSVs, account hard_on_collider, 2015–2026)
    ├── screen-state/                  # Screen state captures (114 files)
    ├── slack/                         # MCP setup docs only, no exported data
    ├── smu/                           # SMU records / exports
    ├── telegram/                      # 563 chat exports (JSON, synced 2026-01-07, ~135 MB)
    ├── voice-recordings/              # Voice recording exports
    ├── warp/                          # Warp (HUD contractor payroll) markdown dumps
    ├── whatsapp/                      # WhatsApp chat exports (HUD SG corp + personal)
    ├── wise/                          # Wise multi-currency transaction CSVs (dated)
    └── x/                             # X (formerly Twitter) data — merged 2026-06-03:
                                       #   Dec 2025 official GDPR archive (LFS .js) + saved-tweets via xurl + DMs +
                                       #   monthly bookmark exports under bookmarks/YYYY-MM-DD/ (monthly-finance cron)
```

> For the latest directory structure, run `find . -maxdepth 2 -type d` in the ehoy-data repo.
>
> *Note (2026-06-03):* `raw/twitter/` was merged into `raw/x/` (humans say "Twitter", bots use the post-rename `x/` convention everywhere on disk). The Dec 2025 official GDPR archive, xurl-fetched saved-tweets, DM JSON exports, and the post-2026-05 monthly bookmark exports all live under `raw/x/` now. See `architecture/x-api.md` for the historical split.

## Data Source Details

| Source | Format | Date Range | Size | Notes |
|--------|--------|------------|------|-------|
| `raw/telegram/` | JSON per chat | All-time (synced Jan 7 2026) | 135MB, 563 chats | Richest personal data source. Largest: Hannah Chia (26k msgs) |
| `raw/x/` (Dec 2025 GDPR archive) | Official export (JS + media), under `raw/x/twitter-<date>-<hash>/` | All-time (exported Dec 31 2025) | 141MB | JS data files are LFS — need `git lfs pull` on VPS. Folder name keeps the original `twitter-...` slug for provenance. |
| `raw/reddit/` | GDPR CSV export | 2015–2026 | 17MB, 38 files | Comments, posts, saved, DMs, votes, subscriptions |
| `raw/google-chrome/` | CSV (snapshots + daily visits) | Feb 21 – Mar 7 2026 | 18MB | Daily: `visit_time, title, url, duration_seconds, transition_type` |
| `raw/active-windows/` | CSV per day | Feb 21 – Mar 8 2026 | 720KB, 16 files | `timestamp, app_name, window_title` at 30s intervals |
| `raw/dbs/` | PDF + CSV | Jan 2021 – Mar 2025 | 60 monthly statements + 3 transaction CSVs | DBS/POSB consolidated statements + SGD transaction exports |
| `raw/chase-bank/` | Bank CSV | ~2026-03-03 | 36KB, 1 file | USD transactions, account ending 6685 |
| `raw/chatgpt/` | JSON + HTML | Exported Jan 3 2026 | LFS pointers only on VPS | conversations.json, user.json, etc. |
| `raw/whatsapp/` | TXT + media | Various | 2.3MB, 3 chats | HUD SG Corp Matters (EP/CPF docs), HUD SG office, Gail Shan |
| `raw/lac/` | PDF receipts | Dec 2024 – Nov 2025 | 3MB, 9 files | Purchase history |
| `raw/health/` | PDF | One-time | 323KB | WAIS/TOVA/Conners neuropsych assessment |
| `raw/x/bookmarks/` | JSON (folder-aware) | Monthly from 2026-05 | varies | New-API bookmark export via `monthly-finance` cron; folders + flat root under `bookmarks/YYYY-MM-DD/`. See `architecture/x-api.md`. |
| `raw/x/saved-tweets/`, `raw/x/users/`, `raw/x/dms-*.json` | JSON | Ad-hoc | small | Per-tweet xurl archives, per-handle timeline scrapes, headless DM exports (see `scripts/internal/twitter/`). |
| `raw/oura/` | JSON per day | Daily | 16 MB, 624 files | Oura ring per-day exports (sleep/readiness/activity). Pulled via `oura-analytics` skill. |
| `raw/home-assistant/` | Mixed (DB + JSON) | Rolling | ~71 MB | HA snapshots + exports; see `architecture/home-assistant.md`. |
| `raw/openreview/` | JSON | Crawl-based | 56 MB, 2289 files | Per-paper records from `openreview-py`; powers ICLR/NeurIPS targeting tasks. |
| `raw/iclr/` / `raw/neurips2026/` | JSON + PDF | One-shot crawls | 118 MB / 7.7 MB | Venue-specific paper crawls. |
| `raw/knowledgeC-snapshots/` | SQLite (monthly archives LFS; daily/ local-only) | Rolling 60d daily + monthly archive | 32 MB | macOS knowledgeC.db; daily/ gitignored, monthly LFS-tracked. |
| `raw/misc/` | Mixed (.py, .sh) | Ad-hoc | small | Probes that belong with data, not the brain: `1p-scope-probe-task709-2026-05.py` (#709), `hermes-migration-probes/` (#693). |

## Manual export procedures

For sources without automated retrieval, this is the human-in-the-loop click path. Run on a monthly cadence (or after notable activity) and drop the file into the listed directory using the existing naming convention. Filenames are usually preserved as-downloaded.

### Chase (US) — `raw/chase-bank/`
*Source:* `chase.com` (web; not on Mac app). Two accounts to export each time.

1. Log in → *Accounts* (top nav) → click the account tile to open *Transactions*
2. On the transactions page, click the *download* icon (top-right of the transaction table, next to the search/print icons)
3. Choose *Spreadsheet (Excel, CSV)*, *Account = TOTAL CHECKING (…6685)* (or *Credit Card …5728*), *Activity = All transactions* → *Download*
4. Repeat for the other account.

*Output naming:* `Chase<last4>_Activity_<YYYYMMDD>.CSV` (matches Chase's default filename; preserve it).
*Accounts:* `6685` = Total Checking, `5728` = credit card.

### DBS (SG) — `raw/dbs/`
*Source:* `dbs.com.sg` digibank web. Mobile app does not expose CSV export.

1. Log in → *Home* (left nav) → click the *My Account* tile (120-747738-6, the deposit account with the SGD balance)
2. On the account/transactions page, click *Download* (above the transaction list, next to *Filter*)
3. *Save as = CSV (for spreadsheets, e.g. Excel, Google Sheets)*, *Transaction Period = Last 6 months* → *Download*

*Cadence:* Monthly is fine — the 6-month window gives 5 months of overlap with the prior export, which is intentional for catching backdated entries / cleared pending transactions.
*Output naming:* preserve DBS's default filename (something like `Transaction-History.csv`); rename on save if there's a collision.
*Statement PDFs* (the `DBS_POSB Consolidated Statement_<Mon><YYYY>.pdf` files) are a separate flow — these come via paper-statement email or are downloaded from *eStatements* in the same digibank interface.

### Wise — `raw/wise/`
*Source:* `wise.com` web statement. No API export available.

1. Log in → *Account* → *Transactions* → *Statement*
2. Date range = *All time* (or *Last 12 months* incremental). Format = CSV.
3. Save to `raw/wise/<YYYY-MM-DD>-wise-transaction-history.csv`

*Cadence:* ad-hoc when needed. Low activity (~13 rows total as of May 2026).

### Warp (HUD contractor payroll) — `raw/warp/`
*Source:* <https://app.joinwarp.com/payments> + `/payments/invoices`. **No structured export available.**

1. Log in → *Payments* tab → paginate through both result pages
2. *Invoices* tab → same
3. Copy-paste both tables into `raw/warp/<YYYY-MM-DD>-warp-payments-and-invoices.md`
4. Match existing file format (markdown tables) so downstream parsing stays consistent.

*Cadence:* ad-hoc. Tracks HUD contractor pay history; useful for tax season + cross-check with DBS/Chase deposits.

### iHerb — `raw/iherb/`
*Source:* `sg.iherb.com` order confirmation emails to `minh1228@gmail.com`. Now automatable via `gog`.

```bash
op run --env-file=/Users/minh/.openclaw/.env.op -- \
  gog -a minh1228@gmail.com gmail search 'from:noreply@info.iherb.com subject:"Order Confirmed"' --max 10
```

Take the message id, `gog gmail show <id>`, parse the HTML receipt, write a markdown summary to `raw/iherb/YYYY-MM-DD-order-<order-number>.md`. See `2026-05-11-order.md` for the file shape (line-item table, totals, tracking, ship-to).

*Fallback:* paste the receipt body directly into a markdown file if the gmail run fails.

### LAC (SG) — `raw/lac/lac-store-order-history/`
*Source:* `lac.com.sg` *My Account → Order History*. All orders so far are `Type of Order: Offline` (in-store). LAC does not send email confirmations for in-store purchases — only marketing blasts from `lac@email.lac.sg`. Gmail / gog can't help here.

1. Log in to `lac.com.sg` → account menu → *Order History*
2. Click into the most recent unsaved order → *Print* / *Save as PDF* from the browser
3. Name as `YYYY-MM-DD-lac-order.pdf` (purchase date, not save date)

*Cadence:* after each in-store purchase. Low volume (≈9 PDFs across Dec 2024 – Nov 2025).

---

## Cross-References in ehoy

Data here is referenced from these ehoy locations:

| ehoy-data path | ehoy reference |
|----------------|---------------|
| `raw/dbs/`, `raw/chase-bank/`, `raw/wise/` | `hive/finance/` (net-worth.md cites Wise CSVs by filename) |
| `raw/health/`, `raw/apple-health/`, `raw/gauge/` | `hive/health/` (Innoquest 2024-10-16 GS1613, WAIS/TOVA/Conners PDF — see `hive/health/data-sources.md`) |
| `raw/nucleus-genomics/` | `hive/health/genomics/` |
| `processed/daily-reviews/` | Nightly review cron outputs (consumed by `hive/health/README.md`, MEMORY.md) |
| `processed/research-reports/{claude,exa,misc,sixtyfour}/` | Per-task research outputs; linked from `tasks/task-files/<id>/` |
| `processed/hud/hiring/` | `hive/hud/hiring/` |
| `processed/hud/notion-export-2026-05-26/` | One-shot HUD Notion workspace dump (May 26 2026) |
| `processed/hud/slack-dms/` | Per-counterparty Slack DM exports (hansel-tantohari, jay-ram, rec-channels) used by HUD work threads |
| `processed/1password-probe/` | Task `tasks/task-files/00000709-1password-notes-format-sweep.md` |
| `processed/hermes-migration/` | Task `tasks/task-files/00000693-openclaw-to-hermes-migration.md`, `architecture/hermes/breakage-matrix.md` |
| `raw/x/` | `ehoy/scripts/internal/twitter/` (programmatic X API scripts — archive-tweet, export-bookmarks, dm-export, etc.); `crons/monthly-finance.md` (autonomous bookmark export); `architecture/x-api.md` |
| `raw/iclr/`, `raw/openreview/`, `raw/neurips2026/` | `tasks/task-files/00000633-iclr-targeting/README.md` + venue-targeting tasks |
| `raw/misc/1p-scope-probe-task709-2026-05.py` | `tasks/task-files/00000709-1password-notes-format-sweep.md` |
| `raw/misc/hermes-migration-probes/` | `architecture/hermes/breakage-matrix.md`, `tasks/task-files/00000693-openclaw-to-hermes-migration.md` |
| `backups/asuka/lagrangepoint-archive/` | `hive/people/asuka/lagrangepoint-archive/` (stub note in `assets/`) |
| `admin-documents/2026-o1-RFE/` | `hive/admin/2026-o1/2026-o1-RFE/PETITION-MOVED.md` |

---

## Large file policy

*Added 2026-04-28 after a 470 MB ehoy bloat audit.*

**Rule:** Any artifact larger than ~1 MB that lives inside `ehoy/` (tasks,
hive, log, archive, etc.) should be moved to `ehoy-data/` with a small
pointer file left behind in the original location.

**Why:** ehoy is the brain — it should stay small enough to grep, clone,
and reason over without dragging gigabytes of binary payloads. Anything
that is *data* (raw exports, screenshots, scans, telemetry dumps, photo
archives) belongs in ehoy-data; ehoy keeps only the *pointers, prompts,
and reasoning*. This keeps the cost of `git clone`, `find`, and full-repo
agent context loads bounded.

**Where it goes by category:**

| Kind of artifact | ehoy-data location |
|------------------|--------------------|
| Raw scrape outputs (CSVs, JSON dumps, page archives) | `raw/<source>/<date-or-task>/` |
| Screenshots from tasks | `processed/screenshots/<agent-or-host>/` |
| HUD/API telemetry exports | Refetchable — don't store; leave a `*.md` note with the API path |
| Personal site / blog archives | `backups/<person>/<site>/` |
| Local-only tool/binary safety archives (upstream went private, etc) | `backups/<tool>/` — e.g. `backups/bird/` (npm package + safe wrapper after `github.com/steipete/bird` went private 2026-05) |
| Sensitive admin docs (visa, passport, legal scans) | `admin-documents/<case>/` (gitignored) |
| Bank statements, health records | `raw/<source>/` (mirrors existing layout) |

**The pointer file pattern:** when moving, leave a sibling file named
`<original>.MOVED.md` (or a similar self-describing name) at the original
path, with:

1. New ehoy-data path (absolute and repo-relative)
2. Date of move + 1-line reason
3. Any context the original location's docs need to stay coherent

Also update any `README.md` / index files that referenced the moved
artifact so navigation still works.

**Bloat-prevention `.gitignore` patterns** (in `ehoy/.gitignore`):

- `tasks/**/trace_*.json` — HUD telemetry, refetchable
- `tasks/**/trace_summary_*.json` — same family
- (Add new patterns here when a new bloat source appears.)

**When in doubt:** if a file is >1 MB and you'd happily lose it for a
plain-text summary, move it. If you wouldn't, write the reason it has
to live in ehoy in a comment near it.

---

## History rewrite events

ehoy uses force-push only for deliberate `git filter-repo` history
rewrites. Each one is logged below so future agents can audit what
changed and when. *General procedure / diagnostics for downstream
sync after a rewrite live in `architecture/github.md` § History
Rewrites — Downstream Sync Playbook* (read that before re-syncing
any clone).

### 2026-04-28 — Phase 2 bloat purge

**Pack:** 56 MB → 17 MB. **Total `.git`:** 82 MB → 18 MB.

**Paths fully purged from history** (all already removed/moved from the
working tree in commit `206eb11` earlier the same day):

- `tasks/done/task-files-done/00000569-hud-trace-qa-torchtitan/trace_*.json` (50 files, ~228 MB raw / ~35 MB packed)
- `hive/people/asuka/lagrangepoint-archive/assets/DSC08385.jpg` (16 MB)
- `tasks/task-files/00000633-iclr-targeting/openreview/paper-authors.csv` (5.3 MB)
- `tasks/task-files/00000635-phone-screen-rearrange/current-homescreen-2026-04-21.png` (4.8 MB)

**What was *not* touched:** `tasks/todo.csv` history (24 MB / 423 blobs)
— actively edited daily, packs well as text deltas, rewriting it would
lose commit-level edit history without meaningful pack savings.

**Tools:** `git filter-repo --invert-paths --paths-from-file <list>`,
then `git reflog expire --expire=now --all && git gc --prune=now --aggressive`
*(only on the host that ran filter-repo — not on downstream clones, that
deletes stash reflog; see github.md)*.

**Backup of pre-rewrite `.git`:** `~/local/ehoy-backups/ehoy.git.bak.20260428-102421.tar`
on Carnie Mac mini (77 MB tarball).

**Downstream re-sync (2026-04-28):** Behemoth, Peter Mac mini, Carnie VPS
all reset to origin/main same day. Peter VPS offline (last seen 22 d
ago) — will need re-sync when it next comes up. Carnie VPS `gh` auth
required switching active account from invalid `hud-ai-agents[bot]` to
`menhguin`. One stash lost on Behemoth (`task #321 ehoy-data Git LFS
setup` WIP — obsoleted, content already documented in this file).

## Gitignored (local only)

- `raw/x/*.zip` — 6.2GB, exceeds GitHub LFS 2GB per-file limit (formerly `raw/twitter/*.zip` pre 2026-06-03)
- `admin-documents/` — sensitive scans (passport/visa, RFE petitions, etc.). Live on disk only.
- `secrets/`, `*.env`, `*.session` — standard secret hygiene

## Scripts

All retrieval/processing scripts live in `ehoy/scripts/`. Key paths:
- `RAW_DIR` → `ehoy-data/raw/`
- `PROCESSED_DIR` → `ehoy-data/processed/`

## Git LFS

Large files tracked via Git LFS: `*.zip`, `*.mp4`, `*.mov`, `raw/chatgpt/**/*.json`, `raw/x/twitter-*/data/**/*.js` (the Dec 2025 GDPR archive's `.js` data files — was `raw/twitter/data/**/*.js` pre 2026-06-03).

```bash
git lfs ls-files          # list LFS-tracked files
git lfs pull              # fetch actual LFS content (needed on VPS)
git lfs status            # check LFS upload status
```

## Known Issues

### LFS not checked out on Carnie host (2026-03-18)

**Status:** active
**Symptom:** `raw/chatgpt/` and `raw/x/twitter-*/data/*.js` (Dec 2025 GDPR archive) contain LFS pointer stubs instead of actual file content
**Affects:** Carnie host (Mac Mini / VPS) when cloned without LFS pull

**Mechanism:** Git LFS stores large files as lightweight pointer files by default. The actual content is only fetched on explicit `git lfs pull`. Clones on new hosts get pointers only.

**Workaround:** Run `git lfs pull` in the ehoy-data repo on the affected host.

**Obsolescence signal:** Run `git lfs ls-files` — if all files show `*` (downloaded) instead of `-` (pointer), this is resolved.

---

### Stale data exports (2026-03-18)

**Status:** active
**Symptom:** Data exports are outdated — Telegram sync last ran Jan 7 2026, browser data collection stopped after Mar 8 2026
**Affects:** `raw/telegram/`, `raw/google-chrome/`, `raw/active-windows/`

**Mechanism:** Export scripts are manual or semi-automated. Without scheduled re-runs, data goes stale.

**Workaround:** Re-run the relevant export scripts in `ehoy/scripts/` to refresh data.

**Obsolescence signal:** Check file timestamps in affected directories. If recent files exist (within last 7 days), exports are current.

---

### Empty data sources (2026-03-18)

**Status:** active
**Symptom:** `raw/gmail/` and `raw/slack/` directories exist but contain no actual exported data
**Affects:** Any workflow expecting Gmail or Slack data in ehoy-data

**Mechanism:** These were created as placeholders for planned data ingestion that hasn't been implemented yet.

**Workaround:** None — data ingestion needs to be built. `raw/gmail/` has a task prompt file only. `raw/slack/` has MCP setup docs only.

**Obsolescence signal:** Check if directories contain actual data files (not just docs/prompts).

---

### Duplicate daily review locations (2026-03-18)

**Status:** resolved — consolidated into `processed/daily-reviews/` (the intermediate `processed/claude/daily-reviews/` path from the first cleanup pass was further flattened; current canonical path drops the `claude/` interstitial).

---

### Orphan `raw/transaction-history.csv` (2026-06-03)

**Status:** resolved
**Symptom:** A `raw/transaction-history.csv` sat at the top level of `raw/` outside any source-specific subdir.
**Mechanism:** Wise download default-named the file `Transaction-History.csv`; a stray copy was committed at `raw/` instead of inside `raw/wise/`. Verified md5-identical to `raw/wise/2026-05-11-wise-transaction-history.csv`.
**Fix:** `git rm raw/transaction-history.csv`. The Wise dump at `raw/wise/2026-05-11-wise-transaction-history.csv` is the canonical copy.
