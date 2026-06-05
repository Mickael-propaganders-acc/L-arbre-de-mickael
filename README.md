# ehoy

**(E**ntire **H**istory **o**f **Y**ou) — Personal knowledge corpus for AI agent navigation.

## For Agents

Read `Obsidian Vault/Projects/ehoy.md` for project context, data sources, tool descriptions, and changelog.

Read `.claude/CLAUDE.md` for operating instructions.

## Setup

1. **Dependencies:**
```bash
pip install -r requirements.txt
```

2. **Secrets** (`secrets/` folder, gitignored):
   - `.env` with `ANTHROPIC_API_KEY`
   - Google OAuth credentials JSON
   - `token.json` (created on first auth)

3. **Google Drive:** Must be mounted at `G:\My Drive`

## Directory Structure

```
ehoy/
├── .claude/                  # Agent instructions
│   ├── CLAUDE.md            # Claude Code operating instructions
│   ├── claude personal preferences latest.md
│   └── commands/
│       └── session_notes.md # Logging protocol
├── Obsidian Vault/
│   ├── Daily Notes/         # Session logs (YYYY-MM-DD.md)
│   └── Projects/            # Project changelogs
│       ├── ehoy.md          # This project's context
│       └── claude-preferences.md
├── toolkit/                  # Python tools (see ehoy.md for list)
├── data/                     # Classification outputs
├── tasks/
│   └── tasks.csv            # Task backlog
├── secrets/                  # Credentials (gitignored)
└── README.md                # This file
```

---

*For project details, see `Obsidian Vault/Projects/ehoy.md`*
