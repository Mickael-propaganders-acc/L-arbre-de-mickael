# 00000683 — Meta-Prompt Recursion: Deep Research Scaffold via Deep Research

**Started:** 2026-05-21
**Owner:** carnie
**Source:** Slack #automations thread 1779350732.924789
**Parent task:** #626 (Optimise deep research query patterns)
**Related:** Exa Agent beta access via Ishan

## Intent

Minh's idea: use deep research itself to recursively improve the deep research prompt/scaffold. Run → review → re-run with improvements → repeat. Pairs nicely with testing the newly-available Exa Agent beta endpoint.

**Scope (per Minh 2026-05-21 17:30 SGT):**
- 1A: Provider-agnostic scaffold (Exa Agent hasn't been out long, sensible rules generalise). Surface Exa-specific findings if interesting.
- Co-evolve scaffold + evaluation rubric in same query — open-ended research verification is hard, so eval design matters as much as scaffold design.
- xhigh effort each round (company Exa budget is large, ROI on great deep research is high).
- Serial rounds, not parallel (try simpler/less wasteful fixes first).

## Round Structure

Each round:
1. Carnie kicks off xhigh Exa Agent run with current scaffold spec + eval-method ask
2. Subagent polls until completion, writes raw JSON + markdown to research-reports/
3. Carnie summarizes + flags open questions in Slack thread
4. Minh reviews, picks/merges/redirects
5. Round N+1 query incorporates merge + previous round's open questions

Termination: when marginal improvement plateaus, or Minh calls it.

## Run Log

### Round 1 — 2026-05-21
- Endpoint: `POST https://api.exa.ai/agent/runs` with `Exa-Beta: agent-2026-05-07`
- Effort: `xhigh`
- Schema: enforces scaffold sections + eval methods catalog + source quality ratings + open questions
- Output: `ehoy-data/processed/research-reports/exa/2026-05-21-meta-prompt-recursion/round-1.{json,md}`
- Query: see `/tmp/exa-round-1-query.txt` (and saved alongside output)
- Run ID: `agent_run_37a1a038b5d448deb40d97786df20a2e`
- Status: completed 2026-05-21 17:44 SGT — $2.00, 15 searches, 3.4 min
- Stop reason: schema_satisfied

### Round 2 — 2026-05-21
- Endpoint: `POST https://api.exa.ai/agent/runs` with `Exa-Beta: agent-2026-05-07`
- Effort: `xhigh`
- Reframing: principles-not-sections; Anthropic-anchored primary reading; ACH as worked example; eval demoted to brief mention
- Input: round 1's full structured output piped in via `input.data` so it reacts against it
- Schema: principles array (8-15) with primary-source quotes + falsifiable form + task-class applicability; anti_patterns; round_1_critique (load_bearing vs decorative); worked_example (full ACH-native prompt + principle→prompt mapping); eval_heuristics (short); open_questions_for_round_3
- Query: `/tmp/exa-round-2-query.txt`
- Output: `ehoy-data/processed/research-reports/exa/2026-05-21-meta-prompt-recursion/round-2.{json,md}`
- Run ID: `agent_run_caf5821f64ff47de988c61d6d0fa5fa4`
- Status: completed 2026-05-21 19:56 SGT — $2.00, 9 searches, 2.7 min
- Stop reason: schema_satisfied

### Round 3 — 2026-05-21
- Endpoint: `POST https://api.exa.ai/agent/runs` with `Exa-Beta: agent-2026-05-07`
- Effort: `xhigh`
- Reframing: orchestration playbook (orchestrator + dynamically-spawned undifferentiated subagents + one citation-audit pass), no hardcoded roles, anchored in Anthropic multi-agent post + human research-team practice (Hamming, Cochrane, adversarial collaboration)
- Input: round 1 + round 2 full structured output via `input.data`
- Schema: orchestration_heuristics array + subagent_task_template + effort_scaling tiers + handoff_memory_protocol + citation_audit_pass + loop_termination_heuristics + worked_example_ach_orchestration + runtime_translation (manual vs harness) + convergence_divergence_audit + recommendation_on_round_4
- Query: `/tmp/exa-round-3-query.txt`
- Output: `ehoy-data/processed/research-reports/exa/2026-05-21-meta-prompt-recursion/round-3.{json,md}`
- Run ID: `agent_run_12cee36f2813429faab11e0936de1353`
- Status: completed 2026-05-21 20:31 SGT — $2.00, 19 searches, 3.1 min
- Stop reason: schema_satisfied

## Outcome

**Status: done 2026-05-21.**

Deliverables:
1. New workspace skill: `~/.openclaw/workspace/skills/deep-research-orchestration/SKILL.md` (~400 lines, provider-agnostic, anchored on Anthropic multi-agent post + Cochrane + Heuer ACH + Kahneman/Klein + GIJN). Contains pre-launch clarification protocol with defaults, 9 orchestration heuristics, 4-tier effort scaling, 7-field subagent task contract, handoff format, citation/audit pass, disagreement resolution protocol, source-tier policy, anti-patterns, runtime translation table.
2. `MEMORY.md` updated: Exa Agent beta endpoint documented (POST /agent/runs with Exa-Beta header), pricing observation logged, instruction to load `deep-research-orchestration` skill before any deep research run.
3. Full research transcripts preserved at `~/local/ehoy-data/processed/research-reports/exa/2026-05-21-meta-prompt-recursion/`.

Total recursion spend: $6.00 across 3 xhigh runs.

Follow-up tracked under #626 (deep research query patterns optimization) with 6-day review cron set in #automations for 2026-05-27 09:00 SGT to assess after organic test usage on diverse research queries.
