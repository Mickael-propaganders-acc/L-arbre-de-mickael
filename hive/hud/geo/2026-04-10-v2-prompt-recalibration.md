# V2 Prompt Recalibration — Instructions for Gauge Agent

*Paste this into the Gauge agent when applying v2 prompt changes.*
*Date: 2026-04-10*

---

## Context

We're recalibrating our prompt set to increase buyer intent. The v1 set (~180 uploaded prompts across 8 categories) skews heavily toward generic keywords and informational Reddit-derived queries. V2 shifts the mix toward problem-first, buyer-intent prompts that match how someone would search right before evaluating or purchasing a product like HUD.

**HUD's core value prop for prompt framing:**
- RL environments for AI agents (SDK to build custom eval environments)
- Eval-to-train closed loop (evaluations generate traces → GRPO training → better model)
- Real software environments (not toy benchmarks — actual browsers, codebases, APIs)
- MCP-based, provider-agnostic (works with Claude, GPT, Gemini, etc. natively)
- Isolated, deterministic, reproducible parallel evaluation at scale

## What to Change

### Prompt Removals (Conservative)

Only removing prompts that are clearly about wrong products / would never trigger HUD. Keeping all generic prompts that have any reasonable relevance.

**Category 10 (Reward/RLHF) — mark as removed-v2:**
- `OpenAI Gym environment comparison` — about a specific competing product (Gym), not HUD's category
- `Where can I find reliable benchmarks for RL algorithms across Gym environments?` — about Gym specifically

*(Already removed in v1: "What OpenAI Gym environments are your favourite...", "Are current Gym environments too simplistic...", "Which Gymnasium version should I use", "practical challenges with RLHF that tutorials don't cover", "Open source browser automation for local AI agents — Playwright or Selenium?")*

**Total new removals:** 2 prompts

### New Prompts to Add

#### NEW CATEGORY: Eval-to-Train Pipeline (HUD's #1 differentiator — 0 prompts currently)

**Short-form (buyer intent):**
1. `agent evaluation platform with RL training pipeline`
2. `train model on agent evaluation traces`
3. `GRPO training from eval data`
4. `close the loop between agent evaluation and model training`
5. `platform that turns agent evals into training data`
6. `fine-tune model on agent task completion traces`
7. `eval to train pipeline for AI agents`

**Medium (persona-based, 2-4 sentences):**
8. `I can evaluate my agent but have no way to turn those evaluations into a better model. Is there a platform that closes the eval-to-train loop automatically?`
9. `We've been running agent evals for months but the only improvement method is prompt engineering. Looking for something that can actually train our model on successful runs.`
10. `My team generates thousands of agent traces from evaluations. How do I use those traces to fine-tune our model with GRPO or similar RL training?`
11. `We want to move beyond prompt tweaking. Need a platform where every evaluation generates training data that makes our agent measurably better.`

**Technical/implementation:**
12. `how to use GRPO to fine-tune an agent on evaluation trajectories`
13. `RL training pipeline that uses agent task completion as reward signal`

#### Category 1 (General AI/LLM Agent Evaluation) — Add buyer-intent prompts:

**Short-form:**
14. `best agent eval platform for teams that also want to train models`
15. `AI agent evaluation platform with built-in model training`
16. `agent evaluation infrastructure that generates RL training data`

**Persona-based:**
17. `I'm an ML engineer and my agent passes public benchmarks fine but fails unpredictably in production. I need evaluation environments that test against our actual workflows, not toy demos.`
18. `We're evaluating 4 different LLMs for our agent and need to run thousands of parallel tests against our production software. What platforms support isolated concurrent evaluation?`
19. `Our team has been doing agent evals with custom scripts but it's becoming unmaintainable. Looking for a platform that handles environment isolation, scoring, and trace collection.`
20. `I need to benchmark coding agents against our internal codebase, not SWE-bench. What's the best way to build custom evaluation environments?`

#### Category 2 (Coding Agent Evaluation) — Major expansion:

**Short-form:**
21. `evaluate coding agents on real codebases not benchmarks`
22. `custom coding agent evaluation environment`
23. `test AI coding assistant on my actual repo`
24. `coding agent eval with tool use tracing`
25. `evaluate Codex-style agents on production code`

**Persona-based:**
26. `I'm building a coding agent that needs to work across our microservices. SWE-bench scores don't tell me if it can handle our dependency chains. How do I build evals that test on our real codebase?`
27. `We're comparing Claude Code vs Codex vs our custom agent on internal tasks. Need a platform where I can define coding scenarios, run all three, and compare traces side by side.`
28. `My coding agent uses shell, file edit, and search tools. I need to evaluate not just whether it gets the right answer but whether it's using tools efficiently. What tracks full tool call traces?`
29. `We want to train a specialized coding model that outperforms GPT on our specific codebase. Looking for a platform that can evaluate coding agents and use successful runs for RL training.`

**Technical:**
30. `build custom coding agent evaluation environment with shell and file edit tools`
31. `recreate Codex CLI as custom eval environment`
32. `evaluate coding agent tool selection accuracy`

#### Category 4 (Tool Use / MCP) — Add buyer-intent prompts:

**Persona-based:**
33. `My agent needs to call 15 different APIs. I want to evaluate whether it picks the right tool and passes correct arguments, not just whether the final answer is right. What platform traces the full tool call path?`
34. `We built an MCP server for our internal tools and need to evaluate agents that use it. Is there a platform that natively supports MCP-based evaluation environments?`

**Short-form:**
35. `evaluate agent tool calling accuracy and selection`
36. `MCP-native agent evaluation platform`
37. `test whether AI agent picks the right tools`

#### Category 5 (Computer Use / Desktop) — Upgrade to buyer-intent:

**Persona-based:**
38. `I'm building a browser automation agent and need to evaluate it on real websites, not screenshots. Looking for environments where the agent actually controls a browser and I can score task completion.`
39. `We need to run 500 concurrent browser agent evaluations but can't hit our production site in parallel. What provides isolated browser sandboxes for agent testing at scale?`

**Short-form:**
40. `browser agent evaluation with real website interaction`
41. `isolated browser sandbox environments for agent testing at scale`
42. `evaluate computer use agents in reproducible environments`

#### Category 6 (Observability) — Add differentiated prompts:

**Persona-based:**
43. `My agent traces show it completed the task but users report it's unreliable. I need evaluation that catches the subtle failures — wrong tool order, unnecessary steps, fragile reasoning chains.`

**Short-form:**
44. `agent trace analysis with step-by-step scoring`
45. `evaluate agent reasoning quality not just task completion`

#### Category 8 (Production & Scaling) — Add buyer-intent:

**Persona-based:**
46. `We're scaling from 10 to 10,000 agent evaluations per day. Our current eval scripts can't handle concurrent execution without state contamination. What infrastructure isolates each evaluation run?`

**Short-form:**
47. `parallel agent evaluation at scale without state contamination`
48. `deterministic reproducible agent testing infrastructure`

#### Comparison / Differentiation Prompts (NEW — the content laundering play):

49. `HUD vs Braintrust for agent evaluation`
50. `HUD alternatives for AI agent testing`
51. `agent eval platform comparison HUD Langfuse Braintrust`
52. `best agent evaluation platform with RL training 2026`
53. `which agent eval platform also trains models`

**Total additions:** 53 new prompts
**Total new removals:** 2 (conservative)
**Net change:** +53 added, -2 removed = +51 net new (from 163 uploaded → 214 active)

**Full CSV with changes:** `2026-04-10-gauge-v2-prompts.csv`
- v1 rows preserved with original status
- 2 off-topic Gym prompts marked `removed-v2`
- 53 new rows marked `new-v2` with source_type indicating origin (v2-buyer-intent / v2-persona / v2-technical / v2-comparison)

---

## Summary of Changes

| Action | Count | Rationale |
|--------|-------|-----------|
| Remove off-topic Gym prompts | 2 | Clearly wrong product category |
| Add eval-to-train category (NEW cat 3) | 13 | HUD's #1 differentiator, zero prompts before |
| Add coding agent prompts | 12 | Biggest product-market fit |
| Add buyer-intent across categories | 25 | Short-form with specific problem framing |
| Add persona-based prompts | 18 | 2-4 sentence role + pain point |
| Add comparison/differentiation (NEW cat 9) | 5 | The content laundering strategy from Ethan |
| Add technical/implementation | 5 | Ready-to-implement searchers |

**New prompt source breakdown:**
- `v2-buyer-intent`: 25 (short-form with buyer signal)
- `v2-persona`: 18 (medium-form, 2-4 sentences, specific role + pain)
- `v2-technical`: 5 (implementation-oriented)
- `v2-comparison`: 5 (differentiation / content laundering play)
