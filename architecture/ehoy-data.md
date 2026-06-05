# ehoy-data Reference

*Last verified: 2026-04-03*

*Canonical reference for the [ehoy-data](https://github.com/menhguin/ehoy-data) repo. Update this file when structure changes — the repo README points here.*

External data repo for ehoy. Separate repo to keep large files (LFS) and sensitive data out of the main brain.

- **GitHub:** `github.com/menhguin/ehoy-data`
- **Local (Mac):** `~/local/ehoy-data/`
- **Carnie VPS:** `~/.openclaw/workspace/ehoy-data/`

---

## Layout

```
ehoy-data/
├── archive/                    # Retired docs (INTERFACE.md, etc.)
├── processed/                  # Agent-generated outputs
│   ├── classification/         # Google Drive document classification logs
│   ├── claude/
│   │   ├── daily-reviews/      # All daily reviews consolidated (Jan 12 – Feb 6 2026, 18 files)
│   │   └── deep-research-reports/   # 8 deep research exports
│   ├── deep-research/          # Deep research outputs
│   ├── honcho/                 # Honcho memory exports/snapshots
│   ├── screenshots/            # Captured screenshots
│   └── transcripts/            # Compaction transcripts (journal.txt)
└── raw/                        # Raw exports from external sources
    ├── active-windows/         # 30-sec interval app focus tracking (CSV, 16 files, Feb 21 – Mar 8 2026)
    ├── app-usage/              # App usage data exports
    ├── screen-state/           # Screen state captures
    ├── chase-bank/             # Chase US bank transactions (CSV, 1 file, ~263 rows)
    ├── chatgpt/                # ChatGPT conversation exports (JSON) — LFS
    ├── dbs/                    # DBS Singapore bank statements (60 monthly PDFs, 2021–2025) + transaction CSVs
    ├── gmail/                  # Planned — task prompt only, no data yet
    ├── health/                 # Medical records (WAIS/TOVA/Conners neuropsych PDF)
    ├── google-chrome/          # Session Buddy snapshots + daily visit CSVs (Feb 21 – Mar 7 2026)
    ├── lac/                    # LAC store order receipts (9 PDFs, Dec 2024 – Nov 2025)
    ├── reddit/                 # Full Reddit GDPR export (38 CSVs, account: hard_on_collider, 2015–2026)
    ├── slack/                  # MCP setup docs only, no exported data
    ├── telegram/               # 563 chat exports (JSON, synced 2026-01-07, ~135MB)
    ├── twitter/                # Full Twitter/X archive (Dec 2025 export, ~141MB, LFS for data files)
    ├── voice-recordings/       # Voice recording exports
    └── whatsapp/               # 3 chat exports (HUD SG corporate + personal)
```

> For the latest directory structure, run `find . -maxdepth 2 -type d` in the ehoy-data repo.

## Data Source Details

| Source | Format | Date Range | Size | Notes |
|--------|--------|------------|------|-------|
| `raw/telegram/` | JSON per chat | All-time (synced Jan 7 2026) | 135MB, 563 chats | Richest personal data source. Largest: Hannah Chia (26k msgs) |
| `raw/twitter/` | Official export (JS + media) | All-time (exported Dec 31 2025) | 141MB | JS data files are LFS — need `git lfs pull` on VPS |
| `raw/reddit/` | GDPR CSV export | 2015–2026 | 17MB, 38 files | Comments, posts, saved, DMs, votes, subscriptions |
| `raw/google-chrome/` | CSV (snapshots + daily visits) | Feb 21 – Mar 7 2026 | 18MB | Daily: `visit_time, title, url, duration_seconds, transition_type` |
| `raw/active-windows/` | CSV per day | Feb 21 – Mar 8 2026 | 720KB, 16 files | `timestamp, app_name, window_title` at 30s intervals |
| `raw/dbs/` | PDF + CSV | Jan 2021 – Mar 2025 | 60 monthly statements + 3 transaction CSVs | DBS/POSB consolidated statements + SGD transaction exports |
| `raw/chase-bank/` | Bank CSV | ~2026-03-03 | 36KB, 1 file | USD transactions, account ending 6685 |
| `raw/chatgpt/` | JSON + HTML | Exported Jan 3 2026 | LFS pointers only on VPS | conversations.json, user.json, etc. |
| `raw/whatsapp/` | TXT + media | Various | 2.3MB, 3 chats | HUD SG Corp Matters (EP/CPF docs), HUD SG office, Gail Shan |
| `raw/lac/` | PDF receipts | Dec 2024 – Nov 2025 | 3MB, 9 files | Purchase history |
| `raw/health/` | PDF | One-time | 323KB | WAIS/TOVA/Conners neuropsych assessment |

## Cross-References in ehoy

Data here is referenced from these ehoy locations:

| ehoy-data path | ehoy reference |
|----------------|---------------|
| `raw/dbs/`, `raw/chase-bank/` | `hive/finance/` |
| `raw/health/` | `hive/health/` |
| `processed/claude/daily-reviews/` | Nightly review cron outputs |
| `raw/twitter/` | `ehoy/scripts/internal/twitter/` scripts |

## Gitignored (local only)

- `raw/twitter/*.zip` — 6.2GB, exceeds GitHub LFS 2GB per-file limit

## Scripts

All retrieval/processing scripts live in `ehoy/scripts/`. Key paths:
- `RAW_DIR` → `ehoy-data/raw/`
- `PROCESSED_DIR` → `ehoy-data/processed/`

## Git LFS

Large files tracked via Git LFS: `*.zip`, `*.mp4`, `*.mov`, `raw/chatgpt/**/*.json`, `raw/twitter/data/**/*.js`.

```bash
git lfs ls-files          # list LFS-tracked files
git lfs pull              # fetch actual LFS content (needed on VPS)
git lfs status            # check LFS upload status
```

## Known Issues

### LFS not checked out on Carnie host (2026-03-18)

**Status:** active
**Symptom:** `raw/chatgpt/` and `raw/twitter/data/*.js` contain LFS pointer stubs instead of actual file content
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

~~**Duplicate daily review locations**~~ — Resolved. Consolidated into `processed/claude/daily-reviews/`.

---

*Last updated: 2026-03-19*
