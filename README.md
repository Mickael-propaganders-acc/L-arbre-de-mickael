# ehoy

**(E**ntire **H**istory **o**f **Y**ou) — Agent-first navigation of everything in Minh's life.

ehoy is a personal knowledge corpus designed to be operated on by AI agents. Every file, folder, and convention exists to make it easy for agents to find, update, and reason about Minh's life context — daily logs, personal admin, projects, contacts, health, finances, research, and reflections. The human reads it too (via Obsidian, GitHub, or grep), but the primary interface is agents. The repo *is* the Obsidian vault.

**Migration note (March 2026, #492):** `Obsidian Vault/` was flattened to repo root. Historical references to `Obsidian Vault/...` paths in daily notes are artifacts.

**Migration note (March 2026, #186):** `Personal/` + `Projects/` → `hive/`; `Daily Notes/` + `diary/` → `log/`; `sources/` + scattered CSVs → `lists/`. Historical path references in `log/daily/` are left as-is.

## For Agents

Start with `.claude/claude.md` for operating instructions, navigation, and skills.
See `SOUL.md` for who you are. See `USER.md` for who Minh is.

## Structure

```
ehoy/
├── .claude/              # Claude Code config (auto-loaded)
│   ├── CLAUDE.md         # Agent operating instructions + navigation
│   ├── settings*.json    # Permissions
│   └── skills/           # On-demand playbooks
│
├── AGENTS.md             # Agent entry point
├── SOUL.md               # Agent identity + philosophy
├── USER.md               # Who Minh is
│
├── hive/                 # Knowledge (was Personal/ + Projects/)
│   ├── health/           # Supplements, creatine
│   ├── finance/          # EV framework, banks, investing, subscriptions, pay
│   ├── fashion/          # Style reference
│   ├── people/asuka/     # Per-person notes
│   ├── about-me/         # Bio, identity
│   ├── travel/           # Travel docs, schedules
│   ├── relationships/    # Contacts, DM tracking
│   ├── irl/              # IRL context
│   ├── research/         # Academic research
│   ├── ai-research/      # interp, min-p, moondream, ragen
│   ├── ehoy/             # ehoy project docs + self-improving-agents
│   ├── effective-altruism/ # EA hackathon work
│   ├── hud/              # HUD work: liveweb, moneybench
│   └── smu/              # SMU education
│
├── log/                  # Temporal (was Daily Notes/ + diary/)
│   ├── daily/            # Ground truth daily logs (YYYY-MM-DD.md)
│   └── diary/            # Claude's reflections + questions
│
├── lists/                # Accumulation (was sources/ + scattered CSVs)
│   ├── external-sources.csv
│   ├── shopping.csv
│   ├── contacts-eaglobal-sf-2026.csv
│   └── travel-leads-2026-02.csv
│
├── architecture/         # Platform + tool reference docs
├── tasks/                # Task management
│   ├── todo.csv          # Active tasks
│   ├── task-files/       # Detailed task specs (active)
│   └── done/             # Completed tasks
│       ├── todo-done.csv       # Completed/cancelled task rows
│       └── task-files-done/    # Task files for completed tasks
├── scripts/              # Python tools
└── archive/              # Retired files
```
