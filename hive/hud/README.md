# hud

Work at HUD (YC W25) — AI agent infrastructure.

## Navigation

| Area | Location | Description |
|------|----------|-------------|
| **GEO / AI SEO** | `geo/` | Gauge partnership, prompts, Reddit analysis, call notes |
| **LiveWeb** | `liveweb/` | Browser-based real-world evaluation benchmark |
| **Moneybench** | `moneybench/` | Autonomous commerce benchmarks |
| **Working Understanding** | `working-understanding.md` | Comprehensive HUD product/team knowledge base |
| **Analyst Arena** | `Analyst Arena -- BLOG.txt` | Trading agent blog post |
| **Tasks** | `tasks.yaml` | HUD-specific task definitions |

## External Data

- **Transcripts:** `~/local/ehoy-data/raw/transcripts/` (Fireflies exports) — Carnie/Behemoth only; Peter does not have `ehoy-data` cloned.
- **Fireflies API:** 1Password `Work - Safe/Fireflies API Key`
- **Gauge API:** 1Password `Work - Safe/Gauge API Key`

## Where HUD work artifacts live

HUD-related output is split across three repos by size + audience:

| Artifact type | Goes in | Example |
|---------------|---------|---------|
| Knowledge hub, design notes, cross-agent task files, prompts, working understanding | `ehoy/hive/hud/` (this directory) | `working-understanding.md`, `geo/`, `hiring/criteria.md` |
| Peter's day-to-day operational task files (HUD-internal, small, not needed by Carnie) | `peter-bot` repo on peter-mac | Peter session scratch, internal task files |
| Large bulk scrapes, transcripts, raw exports | `ehoy-data` (Carnie/Behemoth only) | Fireflies transcripts, Gauge query dumps, scraped Reddit corpora |

If Peter generates a large scrape worth keeping, hand it over to Carnie via `scp`/`rsync` over Tailscale and Carnie commits it to `ehoy-data`. Ad-hoc, no sync script. See `.claude/claude.md` § Repo Scope & Data Separation for the full convention.

## History

For project history, use `.claude/commands/project-history.md` command.
