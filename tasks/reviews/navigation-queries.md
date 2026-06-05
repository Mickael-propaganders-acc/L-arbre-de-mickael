# Navigation Query Bank

Persistent bank of test queries for agent-path-navigation-reviewer.
Add new queries after refactors. Mine real queries from Slack/Daily Notes.

---

## Infrastructure

### [infra] Restart Peter's gateway
- **Query:** "Peter's Slack bot stopped responding. How do I SSH in and restart the gateway?"
- **Expected answer in:** `architecture/openclaw/peter-mac-mini.md` § SSH Access + Gateway Management
- **Max hops:** 2
- **Source:** bank (from Nav Test Report 2026-03-07)
- **Notes:** Tests the Platform Reference table → peter-mac-mini.md path

### [infra] Fix disconnected node
- **Query:** "Carnie's node shows disconnected. What causes this and how do I fix it?"
- **Expected answer in:** `architecture/openclaw/troubleshooting.md` § Node Disconnection
- **Max hops:** 2
- **Source:** bank (from Nav Test Report 2026-03-07)
- **Notes:** Tests troubleshooting.md Quick Reference table

### [infra] Carnie VPS SSH access
- **Query:** "How do I SSH into Carnie's GCP instance?"
- **Expected answer in:** `architecture/openclaw/carnie-vps.md` § SSH Access
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests Platform Reference table → carnie-vps.md

### [infra] Change the model on Carnie
- **Query:** "How do I change which model Carnie uses?"
- **Expected answer in:** `architecture/openclaw/carnie-vps.md` § Config & Model Configuration
- **Max hops:** 2
- **Source:** bank
- **Notes:** Config management path

### [infra] Tailscale setup between agents
- **Query:** "How is Tailscale configured between the VPS and MacBook?"
- **Expected answer in:** `architecture/openclaw/shared-infra.md`
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests shared-infra.md cross-reference

## Credentials

### [credentials] Find API secrets
- **Query:** "Where are API keys and secrets stored? How do I access them?"
- **Expected answer in:** `architecture/1password.md`
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests claude.md Core Rules → 1password.md path

### [credentials] Slack bot token
- **Query:** "Where is the Slack bot token stored and how do I use it in scripts?"
- **Expected answer in:** `architecture/1password.md` or `architecture/slack.md`
- **Max hops:** 3
- **Source:** real-minh-query (from Daily Notes 2026-02-20, Slack token storage)
- **Notes:** Minh moved all 3 Slack tokens to 1Password — tests whether docs reflect this

## Cron

### [cron] Daily review cron configuration
- **Query:** "Where is the daily review cron prompt and how do I edit it?"
- **Expected answer in:** `architecture/openclaw/carnie-vps.md` or via cron CLI
- **Max hops:** 3
- **Source:** bank
- **Notes:** The prompt file is at `ehoy/.claude/skills/daily-review/SKILL.md (symlinked to workspace/skills/daily-review/)` in Carnie's workspace — tests whether this is documented

### [cron] Set up a new reminder
- **Query:** "How do I set a timed reminder for Minh?"
- **Expected answer in:** `.claude/skills/remindme-custom/SKILL.md`
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests skills table → remindme-custom path

## Skills

### [skills] Find the task management skill
- **Query:** "How do I add a task to todo.csv? Is there a skill for that?"
- **Expected answer in:** `.claude/skills/todo-task-manager/SKILL.md`
- **Max hops:** 2
- **Source:** real-minh-query (from Daily Notes 2026-03-06, claude.md refactor)
- **Notes:** Tests claude.md Skills table → todo-task-manager

### [skills] Archive old files
- **Query:** "I want to archive some deprecated files. What's the process?"
- **Expected answer in:** `.claude/skills/send-to-archive/SKILL.md`
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests claude.md Skills table → send-to-archive

### [skills] Create a new skill
- **Query:** "How do I create a new skill for ehoy?"
- **Expected answer in:** `.claude/skills/skill-creator-anthropic/SKILL.md`
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests whether skill-creator is discoverable from claude.md

## Tasks

### [tasks] Find active tasks
- **Query:** "Where is the active task list and what format is it in?"
- **Expected answer in:** `tasks/todo.csv` (documented in claude.md § Navigation)
- **Max hops:** 1
- **Source:** bank
- **Notes:** Direct path from claude.md Navigation table

### [tasks] Task delegation workflow
- **Query:** "How do I delegate a task to an agent?"
- **Expected answer in:** `.claude/skills/agent-task-workflow/SKILL.md`
- **Max hops:** 2
- **Source:** real-minh-query (from Daily Notes 2026-02-11)
- **Notes:** Tests claude.md Task Management → agent-task-workflow

### [tasks] Find task files / scratchpad
- **Query:** "Where do agents put their working files for tasks?"
- **Expected answer in:** `tasks/task-files/` (documented in claude.md § Navigation)
- **Max hops:** 1
- **Source:** diff-generated (moved from scratchpad/tasks/ → tasks/task-files/ in #492)
- **Notes:** CRITICAL — tests whether post-refactor path is documented. Old path was `.claude/scratchpad/tasks/`

## Architecture (Post-Refactor)

### [architecture] Where did Obsidian Vault go?
- **Query:** "The repo used to have an Obsidian Vault/ folder. Where did everything move?"
- **Expected answer in:** `README.md` or git history
- **Max hops:** 2
- **Source:** diff-generated (#492 flatten)
- **Notes:** Tests whether the flatten from Obsidian Vault/ → repo root is documented

### [architecture] Where is the old carnie.md?
- **Query:** "I need to read carnie.md but it seems to have been split. Where did it go?"
- **Expected answer in:** `architecture/carnie.md` (redirect stub)
- **Max hops:** 2
- **Source:** diff-generated (pre-existing split)
- **Notes:** Tests whether the redirect stub points to correct paths

### [architecture] Daily Notes location
- **Query:** "Where are Daily Notes stored?"
- **Expected answer in:** `Daily Notes/` (documented in claude.md Navigation table)
- **Max hops:** 1
- **Source:** diff-generated (moved from Obsidian Vault/Daily Notes/)
- **Notes:** Tests post-flatten path. Old path: `Obsidian Vault/Daily Notes/`

### [architecture] Personal notes and files
- **Query:** "Where does Minh keep personal files like health notes, fashion references, and finance stuff?"
- **Expected answer in:** `hive/` directory
- **Max hops:** 2
- **Source:** diff-generated (Personal/ + Projects/ → hive/ in #186)
- **Notes:** Tests whether hive/ structure is discoverable

### [architecture] External sources and references
- **Query:** "Where is the database of external URLs referenced in daily reviews?"
- **Expected answer in:** `lists/external-sources.csv` (documented in daily review prompt)
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests navigation to lists/

### [architecture] Projects and side projects
- **Query:** "Where does Minh track his projects and side projects?"
- **Expected answer in:** `hive/` directory (ai-research, ehoy, effective-altruism, hud, smu)
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests discoverability of hive/ project structure (was Projects/ tree)

## Logging

### [logging] Where to write diary entries
- **Query:** "I want to write a diary entry about something I noticed. Where does the diary live?"
- **Expected answer in:** `log/diary/` (documented in claude.md Navigation)
- **Max hops:** 1
- **Source:** diff-generated (diary/ → log/diary/ in #186)
- **Notes:** Tests post-refactor diary location

### [logging] Claude Desktop logging format
- **Query:** "What format should Desktop sessions use for Daily Notes entries?"
- **Expected answer in:** claude.md § Logging
- **Max hops:** 1
- **Source:** bank
- **Notes:** Direct answer in claude.md

### [logging] Questions for Minh
- **Query:** "Is there a place to log questions I want to ask Minh later?"
- **Expected answer in:** `log/diary/questions.md` (documented in claude.md Navigation)
- **Max hops:** 1
- **Source:** bank
- **Notes:** Tests Navigation table → questions.md

## People

### [people] Slack channel IDs
- **Query:** "What's the Slack channel ID for #automations?"
- **Expected answer in:** `architecture/slack.md`
- **Max hops:** 2
- **Source:** bank
- **Notes:** Tests claude.md Platform Reference → slack.md path

### [people] Known Slack users
- **Query:** "What's Minh's Slack user ID?"
- **Expected answer in:** `architecture/slack.md` or daily review prompt (hardcoded as U08HLS86GJK)
- **Max hops:** 3
- **Source:** bank
- **Notes:** Tests whether user IDs are discoverable via docs
