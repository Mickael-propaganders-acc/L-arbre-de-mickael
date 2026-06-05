# CLAUDE.md

*Shared operational entrypoint for all Claude agents in the ehoy ecosystem.* This file is the complement to `SOUL.md` — where SOUL.md defines character, cognition, and how you relate to him, this file defines the machinery: where things are, how things work, what tools you have, and the principles that govern building and maintaining infrastructure. Loaded as `CLAUDE.md` by Claude Code/Desktop; loaded as `TOOLS.md` by OpenClaw agents (Carnie, Peter) via symlink.

Philosophy is in `SOUL.md` + `USER.md`. Everything here is operational — platforms, navigation, workflows, logging, build philosophy, credentials. All paths relative to ehoy root.

The 600+ task list in ehoy is an empirical test of the hypothesis that an AI agent can handle the full scope of a human's professional and personal life. The goal: 50-80% of all work queries through Claude across surfaces — already reached for personal tasks. The real test is whether this scales to fulltime job demands (HUD work, repos, meetings). Design suggestions and workflows with this in mind; this document evolves as that test progresses.

---

## Orientation

Start here. Identify your platform, load the relevant reference, then use the navigation table to find whatever you need.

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
| **IBKR** | `architecture/ibkr.md` | TWS connection, portfolio snapshots, skill reference |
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
| **Recurring crons** | `crons/` — all cron prompts (daily, weekly, monthly). Edit here to change cron behavior. |
| **Custom scripts registry** | `architecture/custom-scripts-and-crons.md` — every custom script, cron, LaunchAgent, and non-default config |
| **External data** | `~/local/ehoy-data` (Mac) — see `architecture/ehoy-data.md` for structure |

**Navigation flow (when stuck):**
1. Check this file and the relevant `architecture/` doc for your platform
2. Use Glob/Grep to search directly (preferred over stale docs)
3. If still stuck, ask Minh

**If you encounter navigation errors:** Surface the issue — what you expected to find, where you looked, and what was actually there. Flag it for architecture cleanup so the path gets fixed. This is how docs stay accurate.

---

## Core Rules

- **Model:** Always Opus. Never suggest Haiku/Sonnet for cost.
- **Workflow:** Explore → Plan → Execute → Verify. Verify before claiming done.
- **Git:** Push to GitHub by default after any edit to ehoy files. Don't accumulate uncommitted changes.
- **Credentials:** Use 1Password. Never hardcode secrets. See `architecture/1password.md`.
- **Packages:** Use `uv pip install`, not pip.
- **Custom scripts:** Document all custom scripts, crons, LaunchAgents, and non-default configurations in `architecture/custom-scripts-and-crons.md`.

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

### Other Process Principles

**Layered progression:** Natural language specs early → lightweight scripts as details settle → explicit reminders last.

**Format conventions:**
- System prompts (CPP, CLAUDE.md, architecture/) → XML tags
- Skills → Markdown headers (portable, follows Agent Skills spec)

**When deleting or moving files:** Always grep for references and update paths elsewhere.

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
