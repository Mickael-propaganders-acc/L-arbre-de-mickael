# 00000687 — Standardise work file locations (esp. HUD hiring + outbound)

**Created:** 2026-05-22 SGT
**Status:** todo (medium leverage, do once, never again)
**Origin:** Slack #work-internal `1779389131.283239` — Minh: "could we standardise the location? … add new task to standardise file locations esp for work etc."

---

## Goal

Write down the canonical "where does this go" taxonomy that's been *implicitly* applied across recent runs (May 6 / 7 / 8 triage, today's Luma rerank) into a single doc, then audit existing files for drift and pointer-link strays.

## The taxonomy (as agreed in this thread)

| Live in | Purpose | Example |
|---|---|---|
| `ehoy-data/raw/<source>/[<scrape-date>/]` | Untouched provider outputs. **Never edited.** | `ehoy-data/raw/luma/kill-your-saas/guest-list.json` |
| `ehoy-data/processed/hud/hiring/YYYY-MM-DD-<slug>/` | Outbound-ready / derived hiring artifacts. **One date-slug dir per run.** | `ehoy-data/processed/hud/hiring/2026-05-22-luma-attendees/` |
| `ehoy/scripts/<area>/[YYYY-MM-DD-<slug>/]` | The actual code. Date-stamp only for one-shots; reusable tools live at the area level un-dated. | `ehoy/scripts/luma/scrape-guests.sh` (tool) vs `ehoy/scripts/hud-rerank/2026-05-22-luma-attendees/` (one-shot) |
| `ehoy/tasks/task-files/<id>-<slug>.md` | "What we did." Task file with pointers to data dirs, scripts, decisions, Slack threads. | `00000686-luma-attendees-rerank.md` |
| `ehoy/hive/<area>/...` | Durable, lives-across-runs reference. Rubric, exemplars, READMEs, area-level READMEs. | `ehoy/hive/hud/hiring/criteria.md` |
| `ehoy-data/backups/<tool-or-source>/` | Local-only safety archives (gitignored). | `ehoy-data/backups/bird/` (upstream went private) |

**The naming rule:** matching slug across `scripts/` and `processed/` (e.g. both end in `2026-05-22-luma-attendees`). Makes it one grep to find both halves of a run.

**The pointer rule:** task file in `tasks/task-files/` is the load-bearing nav layer. From the task file you should be able to reach every artifact a future agent / Minh needs to reconstruct a run.

## Audit checklist

Each of these gets either confirmed-in-place, moved-with-pointer-stub, or moved-and-purged-source-if-trivial. Don't break existing references.

- [ ] **`ehoy-data/processed/hud/hiring/` existing dirs.** Currently:
  - `2026-05-06-triage/` — confirm slug, drop `README.md` if missing (✅ has one), add a pointer in `hive/hud/hiring/README.md` ⬅ this one matters
  - `2026-05-07-triage-pre-feb/` — same
  - `2026-05-08-jiarui-forwards/` — same
- [ ] **`hive/hud/hiring/README.md`** — extend with the "past runs" pointer table so future-Minh can find them without grepping.
- [ ] **`hive/hud/recruiting/`** — currently holds *offer letter* artifacts (`letter-of-offer-edits-2026-05-06`, transcripts, `singapore-office-documents`). These are not "recruiting" in the hiring-pipeline sense — they're employment-paperwork. Consider renaming → `hive/hud/employment-ops/` OR `hive/hud/offer-letters/`. Surface to Minh.
- [ ] **HUD email inbound scrape** (Minh mentioned this exists) — find it. Confirm path. If under `ehoy-data/raw/<wrong-loc>/`, surface for move.
- [ ] **OpenReview NeurIPS 2025 pull** — currently at `ehoy-data/raw/openreview/neurips2025/` (moved here from `ehoy-data/openreview/neurips2025/` earlier today, commit `5d4f9a22`). Confirmed correct.
- [ ] **Honcho snapshots** — at `ehoy-data/processed/honcho/snapshot/`. Convention check — should this be `ehoy-data/processed/<system>/<date>/` more broadly? Surface decision.
- [ ] **research reports** — `ehoy-data/processed/research-reports/{claude,exa,sixtyfour,misc}/` already follows `MEMORY.md` § "Research Output Conventions." Confirm still matches.
- [ ] **peter-bot data** (HUD-private repo on `peter-mac`) — out of scope here, but verify `ehoy/hive/hud/hiring/README.md` correctly points at it as the canonical for v4 architecture.
- [ ] **scripts that should be tools (un-dated) vs one-shots (dated)** — quick audit of `ehoy/scripts/*/` to catch any one-shots living at the area root.

## Where to write the taxonomy itself

Two candidates:
1. **`TOOLS.md` § "Repo Scope & Data Separation"** — already has a stub table for ehoy / ehoy-data / peter-bot. Extend it with the directory-level taxonomy above. ⬅ preferred (high visibility, agents read this on every session).
2. **A new `architecture/file-locations.md`** with `TOOLS.md` pointing at it.

Go with option 1 — keep the navigation surface flat. The full rationale (this task file) lives here in `tasks/task-files/`.

## Cross-doc updates needed

- `TOOLS.md` § "Repo Scope & Data Separation" → extend with directory taxonomy
- `MEMORY.md` § "Research Output Conventions" → cross-reference, since it already documents one slice
- `hive/hud/hiring/README.md` → add past-runs pointer table
- `architecture/ehoy-data.md` → already updated 2026-05-22 to include `backups/<tool>/` row. Cross-check still aligns after this task lands.

## Out of scope (for now)

- Renaming existing dirs that follow the convention. Cost > benefit; only fix outliers.
- Moving things between `ehoy` and `peter-bot`. Repo-boundary stuff is already documented in TOOLS.md § Repo Scope.
- Auto-enforcement (linter / pre-commit hook). Manual discipline + pointer files are enough for now; revisit if drift recurs.

## Done when

- [ ] `TOOLS.md` § Repo Scope has the directory-level taxonomy table.
- [ ] `hive/hud/hiring/README.md` lists every past run with paths.
- [ ] Audit checklist above all checked (confirmed-in-place or moved-with-pointer).
- [ ] `hive/hud/recruiting/` either renamed or stays (decision documented either way).

## Leverage

Every future hiring / outbound / scrape run benefits from one canonical "go here" → no more re-deciding paths in the middle of a Slack thread. Estimated 1-2hr task, pays off across all of 2026 H2's runs.
