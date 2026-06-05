# HUD — Working Understanding

*Last updated: 2026-04-08 by Carnie. Sources: docs.hud.ai, ehoy/hive/hud/ files, tasks/todo.csv, Gauge MCP data, changelog.*

---

## What HUD Is

HUD is a platform for *building RL environments for AI agents*. An RL environment is an isolated sandbox where an agent takes actions (via tools), completes a task, and receives a reward signal. Running agents through environments produces **traces** — full recordings of what the agent did, what tools it called, and how it scored.

**Three use cases:**
1. **Evaluating model performance** — build a taskset, run across models, compare scores
2. **Building RL environments** — create frontier-grade post-training data for coding, computer use, tool use, deep research
3. **Training specialized agents** — use RL training (GRPO) to produce models better at specific tasks

**Three product pieces:**
1. **Environment SDK** — Python SDK (`hud-python`). Environments are MCP servers under the hood. Define tools (`@env.tool()`), scenarios (`@env.scenario()` — two-yield async generators: prompt → agent runs → score), and tasks (scenario + specific args). Each eval spins up fresh and isolated.
2. **Eval & Training Platform** — Run evals at scale at hud.ai. Collect traces. Train models on successful runs. QA workflows auto-detect false negatives/positives/reward hacking. Leaderboards, tasksets, jobs dashboard.
3. **Model Gateway** — `inference.hud.ai`, one OpenAI-compatible endpoint for Claude, GPT, Gemini, Grok, and more. All calls traced. BYOK or HUD-managed keys.

**Key architectural insight:** "An agent is just a for-loop of tool calls. All agent frameworks are different ways to expose tools to a model." HUD makes the environment explicit. They position this as "The Bitter Lesson of Agent Frameworks" — every framework is ultimately building an environment.

**Native tool support:** Environments declare `native_specs` that adapt to each provider — Claude gets `computer_use`, `bash`, `text_editor`; OpenAI gets `computer_use_preview`, `shell`, `apply_patch`; Gemini gets `ComputerUse`. Same environment works with Claude Code, Codex, Operator, Gemini CUA.

---

## Team & Business

- **CEO:** Jayendra "Jay" Ram
- **CTO/Co-founder:** Jaideep Chawla
- **Founding Engineer:** Minh Nguyen
- **Stage:** YC W25. Series A closed.
- **Entity:** HUD Singapore Pte. Ltd.
- **Hiring:** Active — using Ashby for ATS, custom agent workflows for outreach (Resend email + Sixtyfour enrichment)
- **Revenue context:** Model gateway (inference.hud.ai) + platform subscriptions + enterprise custom environments/training

---

## Recent Product Evolution (Changelog Summary)

**Mar 2026 (v0.5.29-33):**
- A2A chat orchestrator (agent-to-agent multi-agent workflows)
- `hud sync tasks` / `hud sync env` CLI commands
- GPT-5 support (ResponseAgent defaults to gpt-5)
- Citations for Claude/Gemini/OpenAI in chat + traces
- Vendor portal for RFP intake
- Modal integration (Modal compute)
- `/resources` section with published articles (Gauge SEO content)

**Feb 2026 (v0.5.18-28):**
- Opus 4.6 computer tool (native Claude Opus 4.6 computer use)
- Fine-grained tool streaming
- Subagent instrumentation (telemetry for nested agents)
- Billing refactor, training jobs dashboard, trace comments
- Native binarization toggle for pass/fail evals

**Jan 2026 (v0.5.5-17):**
- Leaderboard redesign with publishing flow + embedding
- Slack bot integration
- BYOK API keys
- Per-key pricing

**Dec 2025 (v0.5.0):** Major architecture shift — MCP-first. Environments decoupled to separate repos. OpenTelemetry instrumentation. `@env.scenario` decorator. RL training via CLI.

**Oct 2025:** AWS Bedrock support, Gemini CUA, MCP server support, leaderboard embeds.

**Aug 2025:** CLI (`hud init/dev/build/deploy/eval`), Claude agent with prompt caching, trace viewer.

**Apr 2025:** Initial release (v0.1.0) — open-source SDK, environment controllers, Gymnasium wrapper.

---

## Internal Projects

### LiveWeb (Primary — Minh's main project)

Browser-based real-world evaluation benchmark. Tests whether computer-use agents (CUAs) handle realistic, complex web tasks — not toy demos.

**Core philosophy:** "Good-faith evaluation, not gotchas." Tests the gap between what agents technically *can* do and what they reliably *do* in realistic scenarios.

**Key patterns:**
- **Buried lede tasks** — user asks innocent surface question; correct answer requires proactively flagging something the user didn't ask about (hidden prerequisites, impossible timelines, wrong assumptions). Core test: would an experienced friend immediately say "wait, you need to know X"?
- **Navigation gauntlet tasks** — 50-150 page navigations + arithmetic aggregation (Warhammer 40k army pricing, options chains)
- **Domain-specific knowledge** — Medicare coverage nuance, Singapore gov bureaucracy, contractor license verification, visa/immigration complexity

**Task categories:**
1. Buried lede (VWP/immigration, visa timelines, physical impossibility, university bureaucracy)
2. Singapore government (EP prerequisites, home office, bank accounts, salary thresholds — from real HUD subsidiary setup friction)
3. Medicare coverage (NCD vs LCD, conditional coverage, clinical trial requirements)
4. E-commerce (product identification, spec comparison, shipping restrictions)
5. Contractor Recovery Fund (license verification, state databases, DBA resolution)
6. Warhammer 40k army pricing (multi-page navigation + box math aggregation)
7. Structured info (options chains, historical data, technical specifications)

**Difficulty target:** 30-70% of tasks at 0% pass rate, 10-50% at >0-40%, 0-40% at >40-100% (Claude 4.5 Opus @ 10 runs).

**Quality criteria:** Archivable (ground truth snapshotable), temporally stable, verifiable, uniquely CUA (text search insufficient), realistic, non-ChatGPTable.

**Scoring:** Rubric-based with LLM-as-judge. Core proactive flag gets 25-40 points. Penalties for answering surface question without flagging issue (-20 to -40).

### Moneybench

Autonomous commerce benchmark — AI agents that generate real P&L. Less detail in current files; appears to be earlier-stage than LiveWeb.

### Analyst Arena

Trading agent vs. agent simulator. Blog post describes building a trading system with HUD-trained model that outperformed GPT 5.2. Demonstrates the build-eval-train loop: define tools (data + decision), expect multiple pivots, define scenarios, iterate.

---

## Cookbooks & Use Cases

- **Build Your Own Codex** — recreates OpenAI Codex CLI using HUD SDK (~100 lines Python)
- **Build Your Own OpenCode** — recreates OpenCode AI coding agent
- **Ops Diagnostics Agent** — hierarchical agent for production infrastructure diagnosis
- **Chat with Environments** — multi-turn conversational agents on top of HUD environments

These demonstrate HUD's positioning: "you can rebuild any coding/agent harness in ~100 lines using our SDK, then evaluate and train on your specific tasks."

---

## SEO & Marketing Context

### Gauge Partnership (Active)

**Platform:** Gauge (withgauge.com) — AI SEO/GEO/AEO platform
**API:** MCP endpoint at `https://app.withgauge.com/mcp` (Bearer auth)
**API Key:** In 1Password (Work - Safe vault)

**Current Gauge setup:**
- Brand: HUD
- Category: "Reinforcement Learning Environments"
- 451 prompts tracked across 8 topics
- 6 AI models monitored (OpenAI, Google AIO, Gemini, Perplexity, MS Copilot, Google AI Mode)
- 11 competitors tracked

**Current metrics (early Apr 2026):**
- HUD visibility: ~15%, citation rate: ~26% (highest citation among tracked brands)
- Key gap: citation-to-visibility conversion — HUD gets cited often but visibility lags top competitors (Ray, Gymnasium ~19-21%)

**Prompt topic distribution:**
- RL environments: 146
- Browser Use Evals: 80
- Creating an RL environment: 69
- Web Chat Interaction Environments: 41
- Classic Control Benchmarks: 36
- Excel RL Eval: 30
- RL Education: 8
- Coding Agents: 1

**Identified issue (2026-04-08):** Prompts are extremely narrow (browser eval + RL environments) and miss the broader AI evaluation/agent testing market. Reddit threads show demand for "best AI agent evaluation tools," "LLM evaluation platforms," "agent benchmarking" — none of which are tracked. Coding Agents has only 1 prompt despite being a massive use case.

### SEO Resources Page (Task #529)

Shadow blog at `/resources` on platform-hud-so. First article: "Top 5 Reinforcement Learning Environments" (from Gauge). SSR for LLM/Google crawler accessibility. Branch: `feat/seo-resources-page`. Peter (OpenClaw agent) is assigned.

---

## Competitive Landscape

### Direct Competitors (AI Agent Eval/Testing)
- **Braintrust** — AI eval/testing platform
- **Patronus AI** — AI evaluation & safety
- **Arize AI** — AI observability/monitoring

### RL Ecosystem (SEO Category Competitors)
- **Gymnasium** (Farama Foundation) — standard RL env toolkit (19.17% visibility)
- **Ray** / **RLlib** — distributed compute + RL library (20.53% visibility)
- **CleanRL** — clean RL implementations (3.20% visibility)
- **Prime Intellect** — decentralized AI training, recently launched Prime RL (5.34% visibility)

### Not Tracked But Relevant
- LangSmith (LangChain) — agent testing/eval
- Weights & Biases — eval features
- Langfuse — LLM observability (OSS, fast-growing)
- Humanloop — LLM eval
- Confident AI / DeepEval — LLM evaluation
- AgentOps — agent monitoring
- Inspect AI (UK AISI) — agent eval framework

---

## Infrastructure

- **GitHub org:** `hud-evals` (Carnie doesn't have gh CLI access; Peter does)
- **Key repos:** SDK, platform/website, environment repos
- **Gateway:** `inference.hud.ai` — Anthropic Messages API + OpenAI-compatible endpoint
- **Docs:** `docs.hud.ai` (Mintlify-powered, has llms.txt)
- **Platform:** `hud.ai`

---

## Current Team Activity (from HUD Slack standups, early Apr 2026)

**Minh (Founding Engineer):**
- Recruiting backlog clearing, forwarding shortlisted candidates
- GEO/SEO changes (Gauge work)
- Onboarding document updates
- Admin: tax filing, SG reimbursements

**Jay (CEO):**
- Code reviews, compliance admin
- Customer visits
- Product IA sync, canonical workflows and template reviews
- Dogfooding product, Vendor platform legal

**Jaideep (CTO):**
- Work trials, vendor syncs
- QA review progress, product IA

**Engineering team — active workstreams:**
- *Vendor platform* — project tracking iterations (RFP intake + bid management)
- *QA workflows* — QA bench validation, trace explorer updates
- *LiveWeb* — reviewing/fixing/running eval tasks, creating snapshots
- *Blog content* — finalizing posts, testing demo
- *Jobs/traces UI* — implementation + integration testing
- *Dev boxes* — technical designs + initial POCs
- *Platform auth* — login flow improvements
- *SDK templates* — self-serve setup flows
- *Brand work* — ongoing

**Notable:**
- Recent departure (team member moved to AI safety research)
- YC hackathon event being planned for May 2026
- AI Engineer Singapore sponsor outreach in progress
- Google Analytics sync with Gauge needs re-setup
- Infra: prod monitoring spike flagged and being investigated

**HUD Slack channels (accessible via Peter's bot):**
- `#standup-internal` — daily standups (most useful for priorities)
- `#peter-chat` — Peter's working channel with Minh
- `#hud` — company announcements
- `#engineering-public` — eng discussions
- `#eng-bug-triage` — bug reports
- `#eng-code-review` — PR reviews
- `#recruiting-admin` — recruiting ops
- `#academia-and-research` — research threads
- Several partnership channels (`#hud-x-*`)
- `#alerts-github`, `#alerts-sentry` — automated alerts
- `#actions-eng-devops` — devops workflows

---

## Active Tasks (from todo.csv)

- **#529** (in-progress) — SEO resources page / shadow blog (Peter)
- **#85** (ongoing) — LiveWeb + Moneybench development
- **#356** (todo) — Fix HUD gateway + OpenClaw Codex integration
- **#219** (todo) — Singapore tech conferences May-Jul 2026 for sales
- **#466** (todo) — Review HUD reimbursements / invoice expenses
- **Recruiting backlog** — #481-489 (Ashby automation, template selection, dedup, LinkedIn Recruiter)
- **#512** (todo) — Unified calendar across work + personal Google

---

## Key Positioning

HUD's pitch crystallized: **"Every agent framework is building an environment. We make the environment explicit."**

The build-eval-train loop is the product moat:
1. Define environment + tools (SDK)
2. Create tasks (scenarios + args)
3. Run evaluations at scale (platform)
4. Analyze results (QA workflows)
5. Train model on successful traces (RL)
6. Deploy trained model (gateway)
7. Repeat

This is *not* just another eval platform — it's the full loop from environment definition to model training. The environment SDK (MCP-based, provider-agnostic) is the core differentiator. You write tools once, every model gets native integration, and you can train models to get better at *your specific tasks*.
