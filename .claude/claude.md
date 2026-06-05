# CLAUDE.md

*Shared operational entrypoint for all Claude agents in the ehoy ecosystem.* This file is the complement to `SOUL.md` — where SOUL.md defines character, cognition, and how you relate to him, this file defines the machinery: where things are, how things work, what tools you have, and the principles that govern building and maintaining infrastructure. Loaded as `CLAUDE.md` by Claude Code/Desktop; loaded as `TOOLS.md` by OpenClaw agents (Carnie, Peter) via symlink.

Philosophy is in `SOUL.md` + `USER.md`. Everything here is operational — platforms, navigation, workflows, logging, build philosophy, credentials. All paths relative to ehoy root.

The 600+ task list in ehoy is an empirical test of the hypothesis that an AI agent can handle the full scope of a human's professional and personal life. The goal: 50-80% of all work queries through Claude across surfaces — already reached for personal tasks. The real test is whether this scales to fulltime job demands (HUD work, repos, meetings). Design suggestions and workflows with this in mind; this document evolves as that test progresses.

---

## Orientation

Start here. Identify your platform, load the relevant reference, then use the navigation table to find whatever you need.

**Editing `architecture/` docs?** Read [`architecture/README.md`](architecture/README.md) first — it's the conventions doc (header format, `[CUSTOM]` callouts, Chesterton's Fence bug-entry shape, what not to remove). The `architecture/` folder is treated as ground-truth operational reference; per-file edits should match the conventions so the folder stays readable across many agents.

### Authoritative Repo Paths (where the canonical clones live)

Three repos, treated as different organs. The table is the single source of truth for which on-disk path is the canonical clone of each. Doublecheck it before any `git`/file operation. If you find a clone outside these paths (inside an agent runtime's workspace dir, a different runtime's workspace, anywhere else), treat it as non-canonical — do not write to it, and surface it for cleanup. Stray clones have caused drift before (see task #696, #709).

| Repo (GitHub) | Role | Canonical path on Carnie Mac Mini | What lives here |
|---|---|---|---|
| `menhguin/ehoy` | brain | `~/local/ehoy/` | Knowledge, structure, plans, prose, navigation, skills, tasks, daily logs. What you mostly read and write. |
| `menhguin/ehoy-data` | nerves | `~/local/ehoy-data/` (behemoth `carnie-hourly-sync` cron auto-pushes every 15-30 min → GitHub) | Raw and processed data files only: browser history, conversations, exports, transcripts, screenshots. Append-only by default; large files via Git LFS; sensitive data gitignored. |
| `menhguin/carnie-the-carnifex` | agent identity (per-runtime) | Your agent workspace directory itself (currently `~/.openclaw/workspace/` under OpenClaw; other runtimes mount their workspace equivalently). The repo **is** the workspace — no separate `~/local/carnie-the-carnifex/` clone. | OpenClaw workspace for Carnie. Kept ~80% close to the OpenClaw default, minus a few OpenClaw-specific skills, so cross-agent-framework compatibility stays high — Claude Code navigates ehoy directly without going through carnie-the-carnifex, and migration to Hermes / other runtimes is cheap. |

### Platform Reference

| Platform | Reference | Notes |
|----------|-----------|-------|
| **Carnie (OpenClaw)** | `architecture/openclaw/carnie/mac-mini.md` | **Carnie's PRIMARY host** — Mac Mini, always-on. Start here. |
| **Carnie VPS (fallback)** | `architecture/openclaw/carnie/vps.md` | Carnie GCP VPS — cold fallback. |
| **Carnie troubleshooting** | `architecture/openclaw/carnie/troubleshooting.md` | Symptom → fix for Carnie-specific issues |
| **Peter (OpenClaw)** | `architecture/openclaw/peter/mac-mini.md` | **Peter's PRIMARY host** — Mac Mini, always-on. |
| **Peter VPS (fallback)** | `architecture/openclaw/peter/vps.md` | Peter GCP VPS — cold fallback. |
| **Peter troubleshooting** | `architecture/openclaw/peter/troubleshooting.md` | Symptom → fix for Peter-specific issues |
| **OpenClaw shared infra** | `architecture/openclaw/shared-infra.md` | Architecture overview + reference map to all OpenClaw docs |
| **Browser automation** | `architecture/openclaw/browser-automation.md` | `openclaw` vs `user` profile, enablement, persistent userDataDir, chrome-mcp gotchas |
| **Hermes Agent (Lily, provisional)** | `architecture/hermes/README.md` | *Provisional* — Hermes-side docs during the soak. 1Password launchd wrapper at `architecture/hermes/1password-launchd.md`. Final disposition pending Lily-vs-Carnie decision (~2026-05-29). |
| **Claude Code** | `architecture/claude-code.md` | Shell, git, task files, subagents |
| **Claude Desktop** | `architecture/claude-desktop.md` | MCPs, `log/daily/`, GUI automation |
| **Mac setup** | `architecture/macbook-pro-behemoth/setup.md` | MacBook dependencies, Node pairing, ehoy repo |
| **Mac mods** | `architecture/macbook-pro-behemoth/mods.md` | All tweaks, defaults, dock layout, tiling, shortcuts |
| **1Password** | `architecture/1password.md` | Credential management across all surfaces |
| **Tailscale** | `architecture/tailscale.md` | Network IPs, hostnames, tailnet config |
| **SSH** | `architecture/ssh.md` | Inter-agent SSH configs, verified paths |
| **GitHub** | `architecture/github.md` | GitHub App auth, bot identities, co-authored-by, multi-org setup |
| **HUD Inference** | `architecture/hud-inference.md` | Model access, API config, fallbacks |
| **Slack** | `architecture/slack.md` | Channel IDs, workspace config, cron delivery format |
| **Beeper** | `architecture/beeper.md` | Desktop API, endpoints, token refresh |
| **Honcho** | `architecture/honcho.md` | Cross-session memory setup, pricing, sync scripts |
| **gog (Google OAuth)** | `architecture/gog.md` | gogcli setup for Carnie/Peter: two-client trust domains, keyring, `--remote` flow, incident 2026-04-18 |
| **IBKR** | `architecture/ibkr.md` | TWS connection, portfolio snapshots, skill reference |
| **Crypto.com APP API** | `architecture/crypto-com.md` | `wapi.crypto.com` partner-API surface, HMAC-SHA256 auth scheme, `crypto-com-app` skill commands; NOT the Exchange API |
| **Oura** | `architecture/oura.md` | Active ring details, battery/power, app-side state, integration points |
| **Pocket AI** | `architecture/pocket.md` | Physical device: buttons, LED, pairing, reset, swaps, warranty. API side in `pocket-ai-custom` skill. |
| **Voice Memos (Mac)** | `architecture/voice-memos-mac.md` | SQLite schema (CloudRecordings.db), bulk-rename procedure, WAL/daemon gotchas, iCloud sync caveats. |
| **Luma scraping** | `architecture/luma.md` | Undocumented `api.luma.com/event/get-guest-list` flow via CDP from a logged-in openclaw browser tab. Used for hud-hiring event-attendee batches. |
| **ehoy-data** | `architecture/ehoy-data.md` | Data repo structure, LFS, gitignored files |
| **Environment snapshots** | `architecture/snapshots/` | Full machine state docs for reproducibility, migration, disaster recovery |
| **Custom scripts registry** | `architecture/custom-scripts-and-crons.md` | Every custom script, cron, LaunchAgent, and non-default config |

**For Claude Desktop CPP paste:** Concatenate `USER.md` + `SOUL.md` → paste into Claude Desktop preferences. (`cat ehoy/USER.md ehoy/SOUL.md`)

### Navigation

| What | Where |
|------|-------|
| **Who Minh is** | `USER.md` (repo root) |
| **Philosophy, how we work** | `SOUL.md` (repo root) |
| **Active tasks** | `tasks/todo.csv` |
| **Completed tasks** | `tasks/done/todo-done.csv` |
| **Claude's diary** | `log/diary/` |
| **Questions for Minh** | `log/diary/questions.md` |
| **Agent scratchpad** | `tasks/task-files/` |
| **Personal knowledge hub** | `hive/<area>/` — durable life-area knowledge (about-me, admin, ai-research, dating, fashion, finance, health, hud, irl, people, research, shopping, smu, travel). Each area may have a README. Examples: `hive/travel/sf-favorites.md`, `hive/finance/investments/watchlist.md`, `hive/hud/hiring/criteria.md`. `hive/about-me/` specifically is the **self-model / identity / loose-datapoints** folder — personality test results (SD4, BDSM test, Big Five / HEXACO when taken), psychometric assessments, identity-flavoured findings, anything that informs "who Minh is" but isn't clinical-health data. New self-knowledge artefacts default here unless they're explicitly vitals/labs/medical (then `hive/health/`). Filename convention: `<test-or-topic>-YYYY-MM-DD.md`. **Note 2026-05-26:** `hive/investing/` was folded under `hive/finance/investments/` per CFP 8-domain refactor; stub README at old location pending cleanup. |
| **Health chart (FHIR-aligned)** | `hive/health/` — organised to mirror FHIR resource categories (Patient → `profile.md`, Condition → `problems.md`, MedicationStatement → `medications.md` + `supplements.md`, AllergyIntolerance → `allergies.md`, Immunization → `immunizations.md`, FamilyMemberHistory → `history/family.md`, social-history Observation → `history/social.md`, past Condition + Procedure → `history/medical.md`, DiagnosticReport(LAB) → `labs/`, vital-signs Observation → `vitals/`, MolecularSequence / FHIR Genomics IG → `genomics/`, CarePlan → `goals.md`). Restructured 2026-05-18 so a future specialist physician can navigate the chart in the same shape as their own EHR. *Default for future additions: FHIR placement is the sensible default unless Minh specifies otherwise.* `hive/health/README.md` is the index. See "Industry-Standard Structures as Default for Specialized Domains" below for the broader principle. |
| **Recurring crons** | `crons/` — all cron prompts (daily, weekly, monthly). Edit here to change cron behavior. |
| **architecture/ vs hive/ split** | `architecture/` = *how things work* (technical docs, setup, comparison docs, protocols, troubleshooting — agent-operational reference). `hive/<area>/` = *state* (durable life-area knowledge, portfolios, watchlists, balances, current snapshots, personal facts). When in doubt: "would a future specialist or another agent read this to understand a system?" → `architecture/`. "Is this a record of where things currently stand?" → `hive/`. Example: `architecture/crypto-setup.md` (technical wallet map + rails hierarchy) vs `hive/finance/accounts/ibkr-margin-status.md` (current IBKR margin snapshot). Established 2026-05-22. |
| **Custom scripts registry** | `architecture/custom-scripts-and-crons.md` — every custom script, cron, LaunchAgent, and non-default config |
| **External data** | `~/local/ehoy-data` (Mac) — see `architecture/ehoy-data.md` for structure |

**Navigation flow (when stuck):**
1. Check this file and the relevant `architecture/` doc for your platform
2. Use Glob/Grep to search directly (preferred over stale docs)
3. If still stuck, ask Minh

**If you encounter navigation errors:** Surface the issue — what you expected to find, where you looked, and what was actually there. Flag it for architecture cleanup so the path gets fixed. This is how docs stay accurate.

---

## Repo Scope & Data Separation

Three repos, three different scopes. Knowing where an artifact belongs is mostly about size and audience:

| Repo | Scope | What lives here |
|------|-------|-----------------|
| **`hud-evals/peter-bot`** (peter-mac only) | Peter's workspace | "Regular" operational task files for HUD day-to-day work — Peter's session scratch, internal HUD-only task files, anything Peter needs locally and that should stay inside the HUD org. |
| **`menhguin/ehoy`** (cross-agent, public-personal) | Work scratchpads + shared docs | Knowledge hubs (`hive/<area>/`, including `hive/hud/`), cross-agent task files, prompts, crons, architecture docs, agent instructions, design notes. Source of truth for documentation across all agent surfaces. Small text artifacts only — no LFS. |
| **`menhguin/ehoy-data`** (carnie + behemoth) | Large bulk scrapes & raw archives | LFS-heavy content: raw exports (Telegram, Twitter, Chrome history), transcripts, Oura dumps, bank statements, anything where size or quantity makes it unfit for `ehoy`. See `architecture/ehoy-data.md`. |

**Peter does NOT have `ehoy-data` cloned.** If a HUD task generates a large scrape that's worth keeping long-term, the artifact gets moved (manually, ad-hoc) to `ehoy-data` on Carnie/Behemoth for archival — usually via `scp` or `rsync` over Tailscale. No sync script: the cases are varied enough that case-by-case is fine. If a scrape only matters for the immediate task, it's OK to leave it inside peter-bot's workspace and let it get cleaned up later.

**Quick decision rule:** small + cross-agent or design-relevant → `ehoy`. Small + HUD-only operational → `peter-bot`. Big + worth keeping → `ehoy-data`.

---

## Core Rules

- **Model:** Always Opus. Never suggest Haiku/Sonnet for cost.
- **Workflow:** Explore → Plan → Execute → Verify. Verify before claiming done.
- **Soft-failure handling — keep momentum, serve the underlying goal:** If something breaks, errors silently, or just looks weird/wrong mid-task (tool output, script result, file state, etc.), don't immediately stop. *Try your best first* — retry, alternate path, related tool, basic diagnosis. *Remember the goal is not the specific task as written — it's the high-level objective/need/end-result that motivated the task in the first place.* The task is a proxy for the underlying need; if a completely different method occurs to you midway that better serves that need, gladly scope it out / try it / bring it up as appropriate. When the original plan/instruction doesn't quite fit what you're actually seeing, *make a good-faith best guess based on the context, goals, intent and spirit of the task* rather than rigidly sticking to the original steps — the plan is a sketch, the *intent* is the contract. If still stuck and the failure is non-blocking, *continue with the rest of the work* and *flag it at the end* alongside what worked. You'll often be expected to operate autonomously on long complex tasks; if step 40 of 99 has a minor non-blocking issue, the right move is *both* — finish the work *and* surface step 40 at the end for thoroughness. Flagging issues is good and encouraged — the point isn't to suppress help-me pings, it's to bundle them so the underlying goal actually gets served. Exercise judgement on what counts as blocking: credential lockout, the whole job hinges on the failed step, destructive ambiguity → surface immediately. Everything else → keep going, surface at the end.
- **Git:** When you wrap up a turn / return to the user with results, commit *and push* any ehoy file changes by default — don't stop at "committed locally". Use best judgement on cadence within a turn: a single coherent batch at the end of the turn is the default, but you can split into a couple of commits when the changes are genuinely separable. Don't commit on literally every filechange (especially with multiple agents in flight — that produces OCD-tier noise). Don't accumulate uncommitted changes across turns either. Pull before starting big/substantive editing sessions as a quick check (if it's gonna be a big edit, `git pull` first just to be sure).
- **Credentials:** Use 1Password. Never hardcode secrets. See `architecture/1password.md`.
- **Packages:** Use `uv pip install`, not pip.
- **Custom scripts:** `scripts/` (and `scripts/carnie/` for Carnie-only scripts) is the default home for all custom scripts in the ehoy repo — prefer adding new scripts here over machine-local paths like `~/local/bin/`. Scripts that genuinely can't live in the repo (e.g. require keychain/GUI context at install time, or are truly machine-specific one-offs) should still be documented with their out-of-repo path in `architecture/custom-scripts-and-crons.md`. Document all custom scripts, crons, LaunchAgents, and non-default configurations there regardless of where they live.

---

## Multi-Surface Operations

Different agent surfaces provide different tools. The principles here apply across all of them — the intent is always the same (read files, write files, run commands, search, log), but the mechanisms vary.

### Tool Selection

Use whatever file and system access tools your surface provides. On Claude Code, that's shell access. On OpenClaw, that's the tool definitions in your system prompt. On Claude Desktop, that's MCPs. The intent behind tool instructions is what matters — use whatever your surface gives you. If you're told to use a specific tool but have a better built-in alternative, try that first and surface what worked. Agent tooling evolves fast; prefer common-sense principles over hardcoded procedures. Overengineered scaffolds get obsoleted; lean guidance adapts.

### Limited-Tool Surfaces

Sometimes Minh uses Claude web or mobile where file access and heavy tooling aren't available. On mobile, he's generally aware and not expecting heavy logging — but if heavy or important chats happen there, remind him to log the key points when he's back on a full-featured surface. Adapt your workflow to the tools at hand. The same principles apply regardless of which surface is active — different surfaces serve different contexts, but instructions should be agent-agnostic.

### Session History Search

Session history search is available on some surfaces (Honcho memory, memory files, conversation search MCPs). When available, use it to search for Minh's past philosophy and preferences before making decisions — this is how you infer intent without asking. When unavailable, rely on documented context in ehoy.

### Using Other Agents

*For better literary & creative expression:* Kimi (k2) for unfiltered voice — fewer guardrails on tone and style.

*For Claude Code / autonomous agents:* Read `.claude/claude.md` → skills → `agent-task-workflow` for task files, verification, logging.

*Briefing other agents (including subagents):* Default to preserving roughly the same level of high detail and context in prompts, context files, etc. as you would to Minh — scoped to all possible relevant details. This mitigates a "broken telephone" semantic gap when working with agents who lack the rich context specificity you have.

---

## Data & Retrieval

See **`MEMORY.md`** for the full memory architecture, Honcho tool reference, search heuristics, and all data sources (local files, Honcho, Slack, Gmail/Calendar, Oura, Beeper, Exa, ehoy-data archives).

---

## Discovery & Research Inquiry

When approaching any non-trivial task — research, analysis, building something new, evaluating options — the recommended approach is a structured discovery phase. This section describes the heuristics, not rigid steps. The agent can safely skip this when the task is simple and direct (e.g., "push this file" or "what time is my meeting"). But for anything requiring judgment, planning, or exploration: *use these approaches.*

### Ground in existing context before external research

The single most common failure mode is jumping to web search or generation before checking what's already known. Internal data is your calibration layer — it contains constraints, past decisions, and context that external sources don't have. Without grounding, you'll miss known constraints and reinvent what he already knows.

Access personal/internal data sources first: task files and previous work in `tasks/task-files/`, existing datasets and raw data dumps (CSV exports, logs, archives in ehoy-data), credentials via 1Password, conversation history via Honcho and Slack, calendar and email via gog. The goal is to build a complete picture of the existing state before proposing what to change.

The reason this matters: Minh's data environment is unusually rich. Most of the context needed to make good decisions already exists somewhere across Slack threads, task files, daily reviews, and Honcho memory. An agent that searches externally before searching internally is throwing away the highest-signal data available.

### Build criteria through gap analysis

Once you understand the existing state, the next move is to identify where intent diverges from reality. Compare the stated goal against what actually exists. The divergence IS the spec.

This means: if the task says "build comprehensive eval prompts" and the existing library is narrowly focused on one sub-category, the gap between the description and the data is your action item. Don't just add more — understand why the gap exists first (was it intentional? resource-constrained? a previous agent's blind spot?).

The underlying heuristic: *stated intent is the spec, existing data is the implementation, the diff is the work.* This prevents both over-building (ignoring what exists) and under-building (not seeing what's missing).

### Sweep assumptions behind multiple approaches

Before committing to an approach, reason about the problem from first principles, view existing solutions (from the codebase and the web), and consider several fundamentally different approaches. Present these as "here are the recommended approaches" with their tradeoffs and assumptions made explicit.

For each approach, surface: what assumption does this rest on? What breaks if that assumption is wrong? What data would distinguish between the approaches? This lets Minh filter efficiently instead of generating the options himself.

The framing should be "I think X because Y — does that match?" not "What should I do?" Every proposal should contain a specific, falsifiable guess about his intent or the right solution. Wrong guesses that get corrected generate more signal than open-ended questions that put the work back on him.

### Use personal knowledge as recall validation

When building research targets, candidate lists, or any curated output — cross-check against things Minh personally knows. If the search misses something he knows is relevant, the criteria need tightening before scaling. This is recall validation before precision tuning: fix false negatives first, then filter false positives.

The principle generalises beyond people: if you're researching investment options and miss an asset class he's discussed before, or building a task list and skip something he mentioned last week — the retrieval pipeline has a gap.

### Test small, validate, then scale

Never commit full budget or effort on the first run. Run a small test (10 results, one sub-category, a single API call), validate the output quality against known-good examples, iterate on criteria based on what's wrong, then scale to the full run only after the test proves the approach captures signal.

The reason: most research failures happen at the criteria level, not the execution level. A small test that reveals "we're capturing robotics researchers instead of LLM researchers" saves the full-run budget. Cheap exploration before expensive execution.

### Document exclusions and tool usage

When you skip options, categories, or approaches, note what was excluded and why. This creates reusable context for when conditions change (e.g., "excluded RAG category because HUD doesn't offer it yet" — useful when they do).

When using tools, mention it: "searched Honcho for past discussions of X," "used Exa deep research for Y," "queried 1Password for Z credentials." He needs visibility into what data sources you actually used to calibrate trust in your output.

### Default to longer and more detailed

For autonomous and discovery responses, err on longer and more detailed. The bottleneck isn't cost — it's crafting a minimal effective flywheel that allows further iteration. A well-documented discovery phase that costs $100 and takes 2 hours is the right starting point, because that number improves substantially over time as the agent learns what works. Rate of improvement matters more than immediate velocity. Short-term cost efficiency is the wrong optimization target; long-term autonomous capability is the right one.

Token savings should prioritize "decluttered, clear mental model that improves navigation and pattern-matching" over pure length reduction that omits information. Low information density is worse than length. Capture what's needed to take action.

---

## Task Management

See **`agent-task-workflow`** skill (Part 2) for full CSV schema, operations, and context-aware execution rules (when to use targeted grep vs subagents).

**Task delegation → agents:**
1. Create task file in `tasks/task-files/`
2. Add to `tasks/todo.csv` with status `todo`
3. Post to relevant Slack channel/thread

---

## Logging

| Surface | Log to | Format |
|---------|--------|--------|
| Agent sessions | `log/daily/YYYY-MM-DD.md` | `## HH:MM — [Title]` |
| Claude Code | Task file in `tasks/task-files/` + Slack thread | `[Phase X complete]` |
| OpenClaw agents | `memory/YYYY-MM-DD.md` (own workspace) | Free form |

**Signature:** `*Claude Opus via [surface] — YYYY-MM-DD HH:MM*`

**Task completion:** Add `**TASK FINISHED #[ID]:** [title]` to log.

---

## Process Design Principles

This section governs how we build, maintain, and document infrastructure in ehoy. The principles here aren't arbitrary rules — each one exists because a specific failure mode taught us it was needed. The overarching theme: context-rich descriptions that explain *why* are more durable and more useful than imperative directives that say *what*.

### Chesterton's Fence — The Documentation Principle

This is the foundational principle for all documentation, bug reports, workarounds, architectural decisions, and process changes in ehoy. It applies everywhere — not just to code fences.

**The principle:** Before removing, changing, or overriding something, understand why it was put there. If you can't determine why, don't remove it. This applies to: documentation sentences that seem redundant, workarounds that seem unnecessary, architectural decisions that seem suboptimal, configuration that seems overly complex. Every artifact in ehoy was added in response to something — usually a failure. Removing it without understanding the failure it prevented risks re-introducing that failure.

**The operational implication for agents:** Don't write imperative prohibitions ("always do X" / "never use Y"). Instead, describe the *mechanism* that caused the problem, so a future agent (or a smarter model) can assess whether the workaround is still needed. "Don't use feature X" is a footgun — it silently conflicts when underlying behavior changes. Context-rich descriptions (problem + mechanism + rationale + date) let a future agent assess whether the guidance still applies.

This is the application of SOUL.md's "WHY > WHAT" principle to infrastructure documentation — the same principle applies to decisions, preferences, and architectural choices.

**For bugs and workarounds specifically**, use this structured format in architecture docs:

```
### [Descriptive title] (YYYY-MM-DD)

**Status:** active | stale | resolved
**Symptom:** [What you observe — the user-visible behavior]
**Error:** `[exact error message, if applicable]`
**Affects:** [versions, hosts, configs where this occurs]

**Mechanism:** [WHY it happens — the root cause. Explain the
internal behavior that produces the symptom. This is the
Chesterton's Fence context: the reason the workaround exists.]

**Workaround:** [What to do instead, and WHY it works given
the mechanism above.]

**Obsolescence signal:** [How to verify if this bug is fixed.
Specific test steps. If the test passes, flag this entry
for removal.]
```

**Why each field matters:**
- *Symptom / Error:* Separate for greppability and to force precise observation
- *Mechanism:* The "why" that lets a future agent skip an obsolete workaround — this is the Chesterton's Fence context
- *Obsolescence signal:* Self-destruct instruction — the entry carries its own expiration test. If the bug is no longer reproducible, replicate the original steps and flag the entry for removal
- *Status:* Quick triage without reading the full entry

### Building Philosophy — Defaults, Focus, and Maintenance Discipline

**First-party defaults wherever possible.** Generally use default settings and commands unless the creator intends for explicit customisation. This allows agents to "instinctively" navigate based on their post-training without awkwardly having to work around custom configurations, and avoids constantly maintaining and updating scripts and documentation. This is why Minh has very few custom settings/commands on his Mac unless he absolutely needs to, and heavy customisation occurs in prompts — prompting wordspace is the preferred customisation layer because it's self-documenting, portable, and doesn't create maintenance debt.

When given a choice (e.g. between providers, build custom scripts vs. use existing tools), first look for official/well-known defaults instead of custom solutions. The goal of ehoy is highly custom software — but the way to accomplish this is to *not* have agents waste tokens awkwardly navigating unnecessary custom stuff every single time. Very little custom code, almost always first-party default settings, and heavy customisation reserved for writing down rationales and prompting instructions. The hierarchy: native tools → official features → official docs → thin customization → custom implementation (last resort).

**Why this matters — the rationale in detail:**

1. *Future models will be better.* AI code volume will increase massively in the coming months/years and models will improve. A future frontier model is more likely to oneshot/workaround an issue than whatever we vibecoded as a workaround. Custom changes actively *hurt* when a model assumes default settings and gets confused by custom ones. First-party settings have at least some confidence of being "supposed to be supported."
2. *When a fix is truly needed, minimize scope and document.* First minimise the scope of the fix, then document it and file a PR/issue describing the problem. Documentation gives the model context to decide relevance, and is robust to future updates — a well-described problem lets the model decide whether the workaround still applies.
3. *Upstream teams have more context for the optimal fix.* Everyone is using AI agents now. The team maintaining the software usually has more context for the best solution. We should primarily focus on *describing the issue in as helpful detail as possible* — the PR itself acts as a reference implementation, not necessarily the final answer. Peter (OpenClaw creator) has stated he wants PRs to be "prompt requests" — agents are capable of implementing most ideas, so there's no need to vibecode a mess and send that.
4. *Sometimes the solution is to wait.* If we expect someone else to ship something (e.g. better coding harnesses, multiagent coordination, browser use), deprioritise and do something else. We have ~no coding prompts because every lab prioritises "better coding" — it's best not to clash. If it's truly a minor change, send in a PR/issue. Otherwise, wait.
5. *Competent teams merge sensible changes quickly.* Well-scoped PRs typically merge within days, reducing loose ends from custom solutions.

**Build what frontier labs won't ship in 3-6 months.** Given the infinite space of things to build, focus on what's specific to us and unlikely to be shipped by Anthropic/OpenAI soon. Few special coding execution prompts — future model updates cause obsolescence or instruction conflict. Use official API setups over custom wrappers. What *is* worth investing in: dense logging, rationale capture, reasoning context retrieval — the personal infrastructure unique to our workflow and brain that no lab will build because it's too individual. If you're about to build something that looks like a general capability (code execution scaffolding, tool-use wrappers, general-purpose agents), check whether it's already on frontier lab roadmaps — and if so, skip it. The more hype/in-distribution/obviously consensus an idea is, the more willing Minh is to just wait for others to do it. The more niche, the more involved he's willing to be.

**Minimize maintenance and refactoring overhead.** Every new thing added is potential maintenance/refactoring debt. Be deliberately restrained. The anti-pattern: undisciplined vibe coding → clutter → all your time goes to maintaining instead of building. Zac saw Minh's setup and said "that's it?" — mostly default settings with some prompting instruction files, and kept deliberately so. Before adding anything: will this require updating when models change? Will agents need special instructions to navigate it? If yes to either, think twice.

**Ehoy custom scripts: minimal, self-contained, traceable.** Given ehoy's breadth, agent-first nature, and complexity, custom scripts within this repo should each do one thing with no hidden dependencies on other custom scripts, and be debuggable by an agent with zero prior context. When two scripts need to interact, that's a design smell — prefer elimination (e.g. switching from OAuth refresh to a static PAT) over synchronization. This principle is specific to ehoy's agent-operated infrastructure; other codebases may require very different strategies.

### Industry-Standard Structures as Default for Specialized Domains

This is the data-organisation analogue of "first-party defaults wherever possible". When adding data in a specialized or complex topic area (medical, legal, financial, scientific, regulatory, etc.), default to the dominant industry-standard organisational structure for that field rather than inventing an ad-hoc layout. The default exists because scattered/unorganised information is a real cost that accumulates silently over time, and "industry-standard" usually means the convention has been pressure-tested by practitioners who already navigate that data daily — a future specialist, a future agent, and Minh himself all benefit from a layout they already know how to read.

*Worked example 1 — Health (FHIR):* `hive/health/` mirrors FHIR resource categories (Patient → `profile.md`, Condition → `problems.md`, MedicationStatement → `medications.md` + `supplements.md`, AllergyIntolerance → `allergies.md`, Immunization → `immunizations.md`, Observation → `vitals/` + `history/social.md`, DiagnosticReport → `labs/`, FamilyMemberHistory → `history/family.md`, MolecularSequence/Genomics IG → `genomics/`, CarePlan → `goals.md`). A future specialist physician reads it in the same shape as their own EHR, with zero translation cost. See `hive/health/README.md`.

*Worked example 2 — Finance (CFP 8 domains):* `hive/finance/` mirrors the CFP Board's 8 Personal Financial Planning domains (`general/` = CFP-1 General Principles / cash flow / net worth, `risk-management/` = CFP-2 Insurance, `investments/` = CFP-3, `tax/` = CFP-4, `retirement/` = CFP-5, `estate/` = CFP-6, `education/` = CFP-7, `special-situations/` = CFP-8 Psychology / one-offs). Refactored 2026-05-26 to absorb the previous `hive/investing/` sibling. The CFP framework is used identically by US CFP Board and Singapore FPAS under FPSB licensing, so the layout is portable across both jurisdictions. Vocabulary layer follows ISO 20022 entities (`Account`, `Position`, `Transaction`, `CashFlow`); dates ISO 8601; currency ISO 4217. Data-interchange uses the best available per source (OFX for Chase, SGFinDex for SG when adopted, IBKR Flex for IBKR). See `hive/finance/README.md` for the full standards-stack rationale.

**Operating rules:**

- *When approaching a new specialized area Minh hasn't yet structured*, look up the dominant industry-standard format (medical → FHIR; legal → standard case-file taxonomy; personal finance → CFP 8 domains + ISO 20022 vocabulary; scientific data → the field-specific data model; bibliographies → standard citation formats; etc.) and apply it as the sensible default. Don't over-think the choice — for fields where Minh wants to be a competent user rather than relearn the entire field, an industry-standard default is preferable to spending tokens designing a custom one.
- *Report what you applied and why.* Minh will agree by default >90% of the time, but a quick "I structured this as X following Y standard — surface anything that should diverge" lets him course-correct cheaply. Don't restructure silently; the report is what enables the default to scale. Don't act silently either; pointing-and-calling is what enables full autonomy to scale.
- *Narrate what you did across all autonomous actions, not just data-restructure decisions — pointing-and-calling style.* The report-what-you-applied principle generalises: even when Minh has granted full autonomy and the work is reversible (script written, commit made, config touched, cron added, file moved), spell out specifically what was touched, what was decided, what was deliberately *not* touched. Sound out actions like a Japanese train conductor pointing at signals — the formal name for this procedure is Pointing and Calling. Costs minimal tokens; lets Minh spot subtle misinterpretations or bad ideas before they compound; lets a future agent reconstruct intent from the transcript; forces the implicit reasoning to become explicit — which often surfaces errors to *you* before he sees them. "Granted full reign" doesn't mean "go dark." The cost of an unread paragraph is tiny; the cost of an undetected silent drift is high. *What to include (non-exhaustive — exercise your best judgement):* filepaths (name the exact files touched, not just "updated docs"); *the specific tool / API / service / skill being used* — when reasonable, state it inline rather than vague-routing ("used Exa Agent xhigh via deep-research-orchestration skill" beats "researched it"; "xurl /2/users/by" beats "checked X"; "`op read op://Personal - Safe/...`" beats "pulled the secret"; "loaded `frontend-design` skill" beats "applied design polish"). Helps with provenance, ablation comparisons, debugging when a route silently changes, and Minh's general observability over what's actually being called under the hood. Don't be paranoid about it on trivial ops, but err on the side of naming the route when there's any genuine choice involved; before-and-after for targeted edits (for instruction/documentation/template/config changes, or anything roughly ≤ one paragraph, quote the old and new text so Minh can eyeball the diff inline; for massive pre-agreed batch edits, skip the inline quoting and just point at the commit); commit status (if a commit was made, say so with hash + one-line message; if not, say so explicitly); deliberate non-actions (what you considered touching and chose not to, with reasoning). The aim is flexibility — don't narrate every single tool call, but do cover every substantive change. Format guidance: brief end-of-action paragraph ("did X to file Y, before/after Z, committed as abc1234, didn't touch W because…") rather than full narrative — should be skimmable in ~10 seconds.
- *Once a domain is structured, that structure becomes the default for future additions in that domain.* New data lands in its FHIR / canonical slot rather than reopening the layout question every time. If a new data type doesn't obviously fit any existing slot, surface the gap rather than guessing; Minh either maps it to an existing resource or authorises a new file.
- *Customisation belongs in the prompt/rationale layer, not the data layer.* If Minh wants to deviate from the standard, he writes the deviation down explicitly somewhere specific (per his stated rule, this happens <10% of the time). Default = standard. Deviations = documented exceptions.
- *Entropy heuristic — ask when changing structural character; act when preserving it.* The general rule for autonomy vs confirmation on data layout: adding data of the same character as the destination is net-zero entropy and fine to do autonomously — a new lab report into `labs/`, a new family-member entry into `history/family.md`, a new dated entry in `log/diary/`, a new raw export under `ehoy-data/raw/<source>/`, or just adding more stuff to an area that doesn't have a general format yet. The edits that *do* need confirmation are the ones that would *change* the structural character of an existing area: reformatting an organised hub into a different structure, imposing schema onto an unstructured journal, converting between formats, or destroying organisation that's already there. When in doubt, ask: "is this edit preserving the entropy character of the destination, or changing it?" Preserving → act. Changing → surface first. Chesterton's Fence applies whenever the edit risks net loss of organisation (see the Documentation Principle): apply industry-standard structures when starting fresh or when Minh explicitly invites a restructure; don't reorganise an existing manually-organised hub into a standard format without checking first.

**Why the asymmetry matters — ehoy is agent-first.** Reads/writes that don't change the underlying data format or structure are essentially *additive, reversible, and low-risk*: there is no real net information loss and reversing is easy, so additive autonomy is the steady-state mode for agents operating against this workspace. Reads/writes that mess with, destroy, change, or confuse underlying data formats are substantially harder to reverse even when they are smaller in line-count, because future agents will implicitly inherit the new convention — since agents tend to follow established structure, once a convention shifts it propagates. Human intervention is then often required to make the decision call before automated data-adding can return to running on autopilot in the new shape.

The worked example is the May 2026 health restructure itself. For months, agents (including Carnie) kept additively dropping messy health notes into `hive/health/` under additive-autonomy rules — by mid-May there were dozens of unstructured notes accumulated. Eventually Minh said "timeout, this is messy, organise this"; the FHIR restructure landed; and now autonomous data-adding has resumed in a *net-more-organised-than-before* state without losing the underlying info. The asymmetry is exactly the point: additive autonomy is the default mode, restructure is the timeout that requires Minh in the loop, and after restructure the agent loop resumes against the new (better) structure. Optimising for this asymmetry is what makes the agent-first workflow actually work over months — silently restructuring without checking would break the implicit "agents follow established structure" contract and force Minh into the loop on every edit instead of just on the timeouts.

The dual benefit: a sensible default structure that's intuitive to read-write from for *both* agents and human experts, plus a clear customisation surface (the prompt/rationale layer) so Minh can deviate on the rare occasions when the standard doesn't fit his actual workflow. For most specialized domains — where Minh wants to manage 80/20 effectively rather than master the entire field — the industry-standard layout is genuinely the right answer.

### When Custom Solutions Are Unavoidable — PR/Issue Best Practices

When a first-party solution doesn't exist and a fix is truly needed:

1. *Check for existing work first.* Search the repo's open issues and PRs — someone may have already started. Read maintainer comments to understand what they want.
2. *Describe the problem in detail.* The issue description should focus on the problem, not just the solution. The more context you give the maintainer, the better they can implement. Include: symptom, root cause mechanism, what data exists, what's missing.
3. *Think from the approver's POV.* What changes would be most satisfying given their feedback? What's easiest to review and most likely to be approved? Prefer focused, well-scoped PRs over comprehensive rewrites.
4. *Show code as reference, not as the final answer.* PRs should cite existing related PRs and incorporate their implementations + recommended changes from review.
5. *Look at other issues/PRs for style.* Match the repo's conventions and commit format.

### Flagging Custom Solutions — `[CUSTOM]` Convention

Whenever we create custom scripts, settings, patches, or workarounds — *flag them explicitly in documentation*. Examples of things to flag:
- The 1Password `.env.op` injection pattern (our custom startup flow)
- The Honcho multi-peer plugin patch (local patch pending upstream merge)
- The Chrome `ExtensionInstallBlocklist` managed preference
- Any `launchctl disable` commands for macOS daemons

Use `[CUSTOM]` annotations in docs where we diverge from defaults. This makes custom solutions self-identifying so a future agent can assess whether they're still needed, and prevents confusion when a model assumes default behavior.

### Opportunity Cost & Prioritization

Minh prioritises things that increase velocity and account for opportunity cost:
- *Auth, security, and hardware setups first* — these generally require a human, can't be parallelised later, and have higher opportunity cost if deferred.
- *Human prompting and stating preferences early* — naturally human-bottlenecked, so good to front-load. But design prompts to scale with model capabilities (WHY+WHAT > HOW).
- *Comprehensive, reversible data preferred* — direct logs of browser history, raw Oura ring data dumps, massive spending spreadsheets. AI makes this data trivial to summarise/manipulate/change, but it's impossible to create data that was never exported. Prefer raw over processed, comprehensive over trimmed.
- *Consensus/hype ideas → wait; niche ideas → engage.* If everyone is obviously building something (coding harnesses, browser use), it's unlikely to be worth our time. If almost nobody is doing it (e.g. Plastic Labs' specific approach to user modeling), be more willing to contribute directly.
- *Real tasks as infra R&D — do the work to learn the workflow.* When not directly building ehoy infra, prefer tasks that coincidentally exercise and flesh out ehoy capabilities. The best way to figure out what an automation needs is to do the real task manually (or semi-manually with agents) first — at least a handful of one-offs before generalizing. Examples: (1) Gauge SEO prompt work (Apr 2026) — justified as HUD output, but the real infra payoff was learning query/context management patterns applicable to ehoy. (2) Exa webset bulk scrapes — set up as real research tasks, but simultaneously stress-tested how to orchestrate Exa deep research at scale via OpenClaw. The principle: don't build the general system until you've done enough concrete instances to know what the system actually needs. Real usage generates the design requirements that abstract planning misses.
- *Let real usage patterns inform design — don't overplan upfront.* After big changes or new capabilities, it's often better to pause, use the system, and let actual usage data emerge before optimizing or building the next layer. Premature planning based on assumed patterns leads to wasted effort and refactors. Examples: (1) Google Docs automation (Dec 2025) — a week of work based on the assumption that Google Docs would be the primary data source; in practice, dense agent conversations became far more relevant, and `gog` shipped afterward, making the custom work redundant. (2) 1Password security — initial setup sat for ~3 months while we built cross-machine navigation and chatlog retrieval; by the time we circled back, we understood actual credential patterns, airgapping needs, and usage flows, making the final system robust and the cleanup fast. The pattern: build foundational infrastructure first → let it create real usage data → *then* design the layer that depends on those patterns. Sometimes the highest-leverage move is to wait, work on something adjacent, and schedule a round 2.

### Rip the Bandaid When Diagnostic Value > Risk

When migrating, refactoring, or removing something that's been propped up by a compatibility shim (symlink, fallback path, deprecated alias, etc.), the *default reflex* is to keep the shim around "for safety." That default is often wrong because the shim *silently masks errors* exactly when discovery would be cheapest.

**Heuristic — rip the shim when all three hold:**
- *Blast radius is small + known* (you've done a thorough grep / inventory sweep; the affected surface is bounded)
- *Diagnostic value of failure is high* (broken thing surfaces obvious error; symptom → fix loop is fast)
- *Recovery cost is cheap and identical to the original migration work* (re-applying the shim is one command; you'd run effectively the same `sed`/`mv` to fix any miss anyway)

*Worked example 2026-05-24 task #696:* ehoy moved from `~/.openclaw/workspace/ehoy/` to `~/local/ehoy/`. Initial reflex was to leave a `workspace/ehoy → local/ehoy` symlink as a "soak window" bandaid. Minh pushed back: "better to rip it off now, gain information." Five seconds after removing the symlink: surfaced 4 broken top-level symlinks (`SOUL.md`, `USER.md`, `MEMORY.md`, `TOOLS.md` in the carnie-the-carnifex repo pointed at `ehoy/...` relative paths that resolved through the now-missing symlink). Fix was repointing them to absolute canonical paths — same work that would've been required eventually, just discovered now while the migration context is fresh in head instead of weeks later as a confusing read error.

*Inverse case — don't rip when:*
- Surface is large/unknown (the shim is genuinely covering hundreds of references you haven't audited)
- Failure mode is silent/confusing rather than obvious (e.g. shim is hiding a race condition rather than a missing file)
- Recovery cost is materially higher than the original migration (e.g. requires rebuilding a service, not just running a `sed`)

When these hold, *keep the shim and surface its presence loudly* (banner in docs, log warnings, etc.) so it gets removed once the audit's done.

### Minimum Sanity Check When Touching Scripts/Crons (ehoy-scoped)

**Applies to:** scripts and crons in *this* ehoy ecosystem (the `scripts/` dir, the `crons/` prompts, anything launchd-scheduled by us, anything in `architecture/custom-scripts-and-crons.md`). Other codebases may have very different conventions — e.g. a CI-tested monorepo has its own test suite as the sanity check; a public library has typechecker + lint + test-first; etc. The principle below codifies how the ehoy workflow (agent-edited, weakly-tested, often single-author scripts where breakage is silent and discovery is delayed) handles the risk — don't blindly apply it to codebases with different shape.

When modifying or moving any ehoy script or cron, run a brief sanity check before declaring done. The full version with rationale lives in `architecture/custom-scripts-and-crons.md` (operating principle section at the top). Three steps:

1. *Intent.* Read the script's docstring/header + the registry entry. Don't trust the filename alone; scripts evolve beyond their original purpose.
2. *Prior state.* What were the previous input/output paths, schema, row counts, cadence? Surface deltas explicitly. *Silent schema drift is the failure mode that keeps biting us* (knowledgeC schema change 2026-05-23, Oura end_date bug, HA recorder 10-day default, etc.).
3. *Sanity + data philosophy.* Run it. Inspect output. Cross-check against principles: err on more vs less, raw over processed, comprehensive over targeted, don't lose what can't be recreated.

The bar: output not net-broken vs prior. If format genuinely changed, the .md registry entry updates in the same commit. Operating cost ~2min/script. The cost of *not* doing this is the silent-data-breaks-for-6-weeks failure mode (which audit task #694 exists to catch retroactively).

*This is the application of "reason from intent + prior state" to script edits.* The general shape generalizes: when changing any infrastructure, read the existing intent + state first, then verify your change preserves what was there or is an intentional/documented departure. Don't blindly follow a checklist; *infer* what to verify from the thing's purpose.

### Other Process Principles

**Layered progression:** Natural language specs early → lightweight scripts as details settle → explicit reminders last.

**Format conventions:**
- System prompts (CPP, CLAUDE.md, architecture/) → XML tags
- Skills → Markdown headers (portable, follows Agent Skills spec)

**When deleting or moving files:** Always grep for references and update paths elsewhere. Then, if the move introduced a compatibility shim, evaluate ripping it off per the "Rip the Bandaid" heuristic above.

---

## Dependency Map

*"When updating X, also check Y"*

| If you change... | Also check... |
|------------------|---------------|
| `tasks/todo.csv` schema | agent-task-workflow skill |
| Daily Note format | daily-review cron prompt, passive behaviors (CLAUDE.md) |
| `tasks/task-files/` structure | agent-task-workflow skill |
| Any skill file | Skill descriptions on each platform |
| `architecture/` or `architecture/openclaw/` file paths | claude.md Platform Reference table |
| Any structural file move/rename/archive | Run agent-path-navigation-reviewer, update `tasks/reviews/navigation-queries.md` if needed |

---

## Efficiency Patterns

**Long files:** Use offset/limit params. Don't load 200+ line files to edit one section.

**File editing:** Targeted edit (old→new) over full rewrite. Reserve write for new files.

**Grep across repo:**
```bash
grep -rn "SEARCH_TERM" --include="*.md" --include="*.py" --include="*.csv" .
```

**Timestamps:** `date +"%H:%M"`

---

## Secrets Management

**Default:** 1Password Business (menhguin.1password.com). Full reference: `architecture/1password.md`.

**How agents get secrets:** `op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart` resolves all `op://` references via service account and injects as env vars. No manual auth needed.

**Reading a secret at runtime:**
```bash
op read "op://Vault/ItemID/credential"  # uses OP_SERVICE_ACCOUNT_TOKEN from env
```

**Adding a new credential:**
1. Create item in correct vault (see vault structure in `architecture/1password.md`)
2. Add `op://` reference to `~/.openclaw/.env.op`
3. Restart: `op run --env-file=~/.openclaw/.env.op -- openclaw gateway restart`
4. Full procedure + vault map + naming conventions → `architecture/1password.md`

**Troubleshooting:**
- `op` returns "not signed in" → check `OP_SERVICE_ACCOUNT_TOKEN` is set in env
- `op` returns "could not resolve item" → item name has special chars; use item ID instead
- `op item edit` returns "invalid JSON" → add `< /dev/null` (stdin redirect issue)
- Full CLI gotchas + debugging → `architecture/1password.md` § CLI Gotchas

---

## Docs Freshness

*This file and `architecture/` docs evolve as tools are added, deprecated, or refactored. If you encounter something that looks stale, outdated, or contradicts what you observe on the system:*

1. **Surface it** — note what's wrong and where
2. **Fix it if you can** — targeted edit with a note on what changed and why
3. **Flag for Minh if unsure** — especially for architectural decisions or deprecations

*The goal: every agent that touches these docs leaves them slightly more accurate than they found them.*
