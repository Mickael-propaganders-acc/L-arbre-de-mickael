# Task #186 — Flatten ehoy Structure

*Evolved from "Clear out stale MDs" into full repo restructure.*
*Final architecture decided: Slack #automations thread 2026-03-21*
*Thread: https://menhguin.slack.com/archives/C0ACD2BU01X/p1773904367747749*

## Context

Read the full Slack thread above for design rationale. Key decisions:
- **Heuristic:** Organize by access pattern, not taxonomy
- **`hive/`** replaces `Personal/` and `Projects/` (scifi naming, commits to Tyranid ecosystem theme)
- **Four top-level buckets:** `log/`, `tasks/`, `lists/`, `hive/`
- Max depth target: 3 (down from 6)
- Historical path references in Daily Notes are left as-is (they're artifacts)

## Execution Order (least → most disruptive)

Execute each step as a separate `git mv` batch + commit. Verify after each.

### Pre-flight
```bash
cd ~/local/ehoy  # adjust to your ehoy root
BEFORE_COUNT=$(find . -type f ! -path "./.git/*" | wc -l)
echo "Pre-migration file count: $BEFORE_COUNT"
```

---

### Step 1: 🟢 Create target dirs (zero risk)
```bash
mkdir -p hive/{health,finance/{ev-log,banks,investing/{research,snapshots},subscriptions,pay},fashion,people/asuka,about-me,travel,relationships,irl,research,ai-research/{interp,min-p,moondream,ragen},ehoy/self-improving-agents,effective-altruism,hud/{liveweb/minh-tasks-yaml,moneybench},smu}
mkdir -p log/{daily,diary}
mkdir -p lists
```
Commit: `chore: create new structure dirs (hive/log/lists) — #186`

---

### Step 2: 🟢 `lists/` — scattered CSVs (4 files, low blast radius)
```bash
git mv sources/external-sources.csv lists/
git mv "Personal/admin/ev-calculations/personal-finance/shopping/shopping-list-latest.csv" lists/shopping.csv
git mv "Contacts/[Do not share with non-attendees] Swapcard Attendee Data _ EA Global_ SF 2026 - Attendee Data.csv" lists/contacts-eaglobal-sf-2026.csv
git mv Personal/admin/travel/2026-02-11-leads.csv lists/travel-leads-2026-02.csv
rmdir sources Contacts 2>/dev/null
rmdir "Personal/admin/ev-calculations/personal-finance/shopping" 2>/dev/null
```
Commit: `refactor: scattered CSVs → lists/ — #186`

References to fix: `sources/external-sources.csv` → `lists/external-sources.csv` in daily-review skill

---

### Step 3: 🟡 `hive/` — light Personal/* (health, fashion, people, about-me, relationships, irl, research)
```bash
git mv Personal/health/* hive/health/
git mv Personal/fashion/* hive/fashion/
git mv "Personal/People/Asuka"/* hive/people/asuka/
git mv Personal/about-me/* hive/about-me/
git mv Personal/relationships/* hive/relationships/
git mv Personal/irl/* hive/irl/
git mv Personal/research/* hive/research/

# Cleanup empties
rmdir Personal/{health,fashion,irl,relationships,research,about-me} 2>/dev/null
rmdir "Personal/People/Asuka" "Personal/People" 2>/dev/null
```
Commit: `refactor: Personal/{health,fashion,people,...} → hive/ — #186`

---

### Step 4: 🟡 `hive/` — Projects/side-projects/* (ai-research, effective-altruism, ehoy, smu)
```bash
# ai-research (has nested subdirs)
git mv Projects/side-projects/ai-research/interp/* hive/ai-research/interp/
git mv Projects/side-projects/ai-research/min-p/* hive/ai-research/min-p/
git mv Projects/side-projects/ai-research/moondream/* hive/ai-research/moondream/
git mv Projects/side-projects/ai-research/ragen/* hive/ai-research/ragen/

# effective-altruism (has nested 2026-17-01-apart-hackathon subdir with PDFs)
git mv Projects/side-projects/effective-altruism/* hive/effective-altruism/

# ehoy project docs
git mv Projects/side-projects/ehoy/* hive/ehoy/

# smu
git mv Projects/work/edu/smu/* hive/smu/

# tasks.yaml at Projects root
git mv Projects/tasks.yaml hive/hud/

# Cleanup empties
rmdir Projects/side-projects/ai-research/{interp,min-p,moondream,ragen} 2>/dev/null
rmdir Projects/side-projects/{ai-research,effective-altruism,ehoy/self-improving-agents,ehoy} 2>/dev/null
rmdir Projects/{side-projects,work/edu/smu,work/edu} 2>/dev/null
```
Commit: `refactor: Projects/side-projects/* → hive/ — #186`

---

### Step 5: 🟠 `hive/finance/` — the big flatten (depth 6 → 2)
```bash
git mv Personal/admin/ev-calculations/expected-value-framework.md hive/finance/ev-framework.md
git mv Personal/admin/ev-calculations/ev-calculations-log/* hive/finance/ev-log/
git mv Personal/admin/ev-calculations/personal-finance/README.md hive/finance/README.md
git mv Personal/admin/ev-calculations/personal-finance/banks/* hive/finance/banks/
git mv Personal/admin/ev-calculations/personal-finance/investing/* hive/finance/investing/
git mv Personal/admin/ev-calculations/personal-finance/subscriptions/* hive/finance/subscriptions/
git mv Personal/admin/ev-calculations/personal-finance/pay-and-reimbursements/* hive/finance/pay/

# Cleanup empties
rmdir Personal/admin/ev-calculations/personal-finance/{banks,investing/{research,snapshots},investing,subscriptions,pay-and-reimbursements} 2>/dev/null
rmdir Personal/admin/ev-calculations/{personal-finance,ev-calculations-log} 2>/dev/null
rmdir Personal/admin/{ev-calculations,travel} 2>/dev/null
rmdir Personal/admin Personal 2>/dev/null
```
Commit: `refactor: Personal/admin/ev-calculations/personal-finance/ → hive/finance/ — #186`

Key references to fix: EV skill paths, `ehoy-data.md` cross-refs, `todo.csv` categories

---

### Step 6: 🟠 `hive/hud/` — Projects/work/job/hud/*
```bash
git mv Projects/work/job/hud/* hive/hud/

# Cleanup empties
rmdir Projects/work/job/{hud} 2>/dev/null
rmdir Projects/work/{job} 2>/dev/null
rmdir Projects/{work} 2>/dev/null
rmdir Projects 2>/dev/null
```
Commit: `refactor: Projects/work/job/hud/ → hive/hud/ — #186`

---

### Step 7: 🟠 `log/diary/` — diary/ move
```bash
git mv diary/* log/diary/
rmdir diary 2>/dev/null
```
Commit: `refactor: diary/ → log/diary/ — #186`

References to fix: `.claude/claude.md`, `architecture/claude-code.md`

---

### Step 8: 🔴 `log/daily/` — Daily Notes/ move (most disruptive)
```bash
git mv "Daily Notes"/* log/daily/
rmdir "Daily Notes" 2>/dev/null
```
Commit: `refactor: Daily Notes/ → log/daily/ — #186`

References to fix: daily-review skill (~10 occurrences), `.claude/claude.md`, `architecture/claude-desktop.md`, `.obsidian/daily-notes.json`

---

### Step 9: 🔴 Reference updates (all path fixes)

**Files that need updating:**

| File | What to fix |
|------|------------|
| `README.md` | Project structure section — full rewrite |
| `.claude/claude.md` | Navigation table, logging table, skill triggers, ground truth hierarchy |
| `.claude/skills/daily-review/SKILL.md` | `Daily Notes/` → `log/daily/`, `sources/` → `lists/` (~15 occurrences) |
| `.claude/skills/expected-value-calculation/SKILL.md` | `Personal/admin/ev-calculations/` → `hive/finance/` |
| `.claude/skills/todo-task-manager/SKILL.md` | Category examples (`Personal/admin` → `hive/finance` etc.) |
| `architecture/claude-desktop.md` | Daily Notes reference |
| `architecture/claude-code.md` | `diary/` → `log/diary/` references |
| `architecture/ehoy-data.md` | Finance path cross-refs |
| `tasks/todo.csv` | `category` column — grep and update `Personal/`, `Projects/` values |
| `tasks/done/todo-done.csv` | Same category column update |
| `.obsidian/daily-notes.json` | `Daily Notes` → `log/daily` folder path |
| `hive/finance/README.md` | Internal links (was personal-finance README) |
| `hive/ehoy/README.md` | Any internal path references |

**Verification grep after all fixes:**
```bash
# These should return ONLY results in log/daily/ (historical Daily Notes content) and archive/
grep -rn "Personal/" --include="*.md" --include="*.csv" . | grep -v archive/ | grep -v ".git/" | grep -v "log/daily/" | grep -v ".obsidian/"
grep -rn "Projects/" --include="*.md" --include="*.csv" . | grep -v archive/ | grep -v ".git/" | grep -v "log/daily/"
grep -rn '"Daily Notes"' --include="*.md" --include="*.csv" --include="*.json" . | grep -v archive/ | grep -v ".git/" | grep -v "log/daily/"
grep -rn "sources/" --include="*.md" --include="*.csv" . | grep -v archive/ | grep -v ".git/" | grep -v "log/daily/"
grep -rn 'diary/' --include="*.md" --include="*.csv" . | grep -v archive/ | grep -v ".git/" | grep -v "log/diary"
```

Commit: `refactor: update all path references for hive/log/lists structure — #186`

---

### Step 10: Final verification
```bash
# File count matches
AFTER_COUNT=$(find . -type f ! -path "./.git/*" | wc -l)
echo "Before: $BEFORE_COUNT | After: $AFTER_COUNT"

# Max depth check (target ≤4)
find . -type f ! -path "./.git/*" ! -path "./archive/*" ! -path "./.claude/*" ! -path "./.obsidian/*" | awk -F'/' '{print NF-1}' | sort -rn | head -5

# New tree looks right
find . -maxdepth 2 ! -path "./.git/*" ! -path "./archive/*" ! -path "./.obsidian/*" -type d | sort
```

Push: `git push origin main`

Then: Carnie does `git pull` on VPS clone to sync.

---

## Post-migration

- [ ] Carnie `git pull` and verify symlinks still work
- [ ] Carnie daily-review cron: test run or wait for next nightly
- [ ] Update Carnie workspace TOOLS.md symlink if needed
- [ ] Close #186 in todo.csv

## Expected final tree
```
ehoy/
├── README.md, SOUL.md, USER.md, AGENTS.md
├── hive/                    ← knowledge (was Personal/ + Projects/)
│   ├── health/
│   ├── finance/{ev-log,banks,investing,subscriptions,pay}
│   ├── fashion/
│   ├── people/asuka/
│   ├── about-me/
│   ├── travel/
│   ├── relationships/
│   ├── irl/
│   ├── research/
│   ├── ai-research/{interp,min-p,moondream,ragen}
│   ├── ehoy/self-improving-agents/
│   ├── effective-altruism/
│   ├── hud/{liveweb,moneybench}
│   └── smu/
├── log/                     ← temporal (was Daily Notes/ + diary/)
│   ├── daily/
│   └── diary/
├── tasks/                   ← workflow (unchanged)
├── lists/                   ← accumulation (was sources/ + scattered CSVs)
│   ├── external-sources.csv
│   ├── shopping.csv
│   ├── contacts-eaglobal-sf-2026.csv
│   └── travel-leads-2026-02.csv
├── architecture/            ← infra docs (unchanged)
├── scripts/                 ← tooling (unchanged)
└── archive/                 ← graveyard (unchanged)
```

*Updated: 2026-03-21 12:09 PDT by Carnie — final version with `hive/` naming*
