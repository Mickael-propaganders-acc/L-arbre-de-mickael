# ehoy

**(E**ntire **H**istory **o**f **Y**ou) — Agent-first navigation of everything in Minh's life.

ehoy is a personal knowledge corpus designed to be operated on by AI agents. Every file, folder, and convention exists to make it easy for agents to find, update, and reason about Minh's life context — daily logs, personal admin, projects, contacts, health, finances, research, and reflections. The human reads it too (via Obsidian, GitHub, or grep), but the primary interface is agents. The repo *is* the Obsidian vault.

## The Three Repos

ehoy lives in a trio of GitHub repos. Treat them as different organs:

| Repo | Role | Description |
|---|---|---|
| [`menhguin/ehoy`](https://github.com/menhguin/ehoy) | **Brain** | This repo. Knowledge, structure, plans, prose, navigation, skills, tasks, daily logs. Read-and-write surface most agents touch. |
| [`menhguin/ehoy-data`](https://github.com/menhguin/ehoy-data) | **Nerves** | Raw and processed data files only — browser history, conversations, exports, transcripts, screenshots. Large files (Git LFS) and sensitive data are gitignored. Append-only by default. |
| [`menhguin/carnie-the-carnifex`](https://github.com/menhguin/carnie-the-carnifex) | **Agent identity** | OpenClaw workspace for Carnie (the assistant). Kept deliberately ~80% close to the OpenClaw default, minus a few OpenClaw-specific skills, to maintain cross-agent-framework compatibility — Claude Code navigates ehoy directly, and migration to Hermes/other runtimes stays cheap. |

The brain (`ehoy`) is portable across runtimes; the nerves (`ehoy-data`) follow it; the agent identity (`carnie-the-carnifex`) is per-runtime and can be swapped without losing context.

## For Agents

Start with `.claude/claude.md` for operating instructions, navigation, and skills (loaded as `CLAUDE.md` for Claude Code/Desktop and as `TOOLS.md` for OpenClaw agents via symlink). See `SOUL.md` for who you are. See `USER.md` for who Minh is.

For the canonical platform reference table — which file to read when, dependency map — see `architecture/README.md`.

## Structure

```
ehoy/
├── .claude/              # Agent config (auto-loaded)
│   ├── claude.md         # Shared operating instructions + navigation
│   ├── settings*.json    # Permissions
│   └── skills/           # On-demand playbooks (also loaded by OpenClaw via skills.load.extraDirs)
│
├── AGENTS.md             # Agent entry point
├── SOUL.md               # Agent identity + philosophy
├── USER.md               # Who Minh is
├── MEMORY.md             # Durable behavior guidance
│
├── hive/                 # Knowledge — durable life-area state
│   ├── about-me/         # Self-model, identity, personality assessments
│   ├── admin/            # Personal admin
│   ├── ai-research/      # interp, min-p, moondream, ragen, etc.
│   ├── dating/           # Dating-related notes
│   ├── effective-altruism/ # EA hackathon work, EAG contacts
│   ├── ehoy/             # ehoy project meta + self-improving-agents
│   ├── fashion/          # Style reference
│   ├── finance/          # EV framework, banks, investing (CFP 8-domain), subscriptions, pay
│   ├── food/             # Food / nutrition
│   ├── health/           # FHIR-aligned chart: profile, problems, medications, labs/, vitals/, genomics/, etc.
│   ├── hud/              # HUD work: liveweb, moneybench, hiring
│   ├── investing/        # Stub — folded under hive/finance/investments/ (2026-05-26)
│   ├── irl/              # IRL context
│   ├── people/           # Per-person notes (e.g. asuka/)
│   ├── research/         # Academic research
│   ├── shopping/         # Shopping wishlists, decisions
│   ├── smu/              # SMU education
│   └── travel/           # Travel docs, schedules
│
├── log/                  # Temporal
│   ├── daily/            # Ground-truth daily logs (YYYY-MM-DD.md)
│   └── diary/            # Agent reflections + questions for Minh
│
├── lists/                # Accumulation (CSVs: external-sources, shopping, contacts, travel-leads, …)
│
├── architecture/         # Platform + tool reference docs — "how things work"
│                         #   (Carnie/Peter OpenClaw hosts, Hermes, Claude Code, Tailscale,
│                         #    1Password, IBKR, HUD inference, ehoy-data spec, snapshots, …)
│
├── tasks/                # Task management
│   ├── todo.csv          # Active tasks
│   ├── task-files/       # Detailed task specs (active)
│   └── done/             # Completed
│       ├── todo-done.csv
│       └── task-files-done/
│
├── crons/                # All recurring cron prompts (daily, weekly, monthly)
├── goals/                # Goal docs
├── drafts/               # In-progress prose
├── scripts/              # Python tools and helpers
├── bin/                  # Small executables
└── archive/              # Retired files
```

## Conventions

- **`architecture/` vs `hive/`**: `architecture/` = how things work (technical reference). `hive/<area>/` = current state (portfolios, watchlists, personal facts, durable life knowledge). Established 2026-05-22. See `architecture/README.md` § Conventions and `.claude/claude.md` § Navigation for the full rules.
- **Health chart** under `hive/health/` mirrors FHIR resource categories so a future specialist physician can navigate it like an EHR. Default placement for future health additions follows FHIR unless explicitly overridden.
- **Dates** are ISO `YYYY-MM-DD` everywhere.

## Migration history

- **March 2026 (#492):** `Obsidian Vault/` flattened to repo root. Historical `Obsidian Vault/...` paths in daily notes are artifacts.
- **March 2026 (#186):** `Personal/` + `Projects/` → `hive/`; `Daily Notes/` + `diary/` → `log/`; `sources/` + scattered CSVs → `lists/`. Historical path references in `log/daily/` are left as-is.
- **May 2026:** `hive/investing/` folded under `hive/finance/investments/` (CFP 8-domain refactor); `hive/health/` restructured FHIR-aligned (2026-05-18).

*Last updated: 2026-06-03*
