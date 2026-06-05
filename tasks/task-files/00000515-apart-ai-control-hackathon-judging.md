# Task #515 — Judge Apart Research AI Control Hackathon 2026

**Status:** ✅ done (reviews submitted 2026-03-25)
**Deadline:** Friday March 27, 2026 EOD UTC
**Follow-up:** Calendar reminder set for April 4 — check Apart site for live reviews, record submitted text to this file
**Rubric:** Impact/Innovation (1-5), Execution Quality (1-5), Presentation/Clarity (1-5)
**Calibration:** Level 3 = solid hackathon work; Level 5 = exceptional (~5-10% of projects)

---

## Review Links

| # | Project | Review Form |
|---|---------|-------------|
| 1 | Toolchain Adversaries | <https://apartresearch.com/project/toolchain-adversaries-a-control-setting-for-supplychain-attacks-on-ai-agent-pipelines-pb3g> |
| 2 | Trajectory Blindness | <https://apartresearch.com/project/trajectory-blindness-detection-latency-in-conversational-monitoring-2jaf> |
| 3 | Tokenization Drift | <https://apartresearch.com/project/tokenization-drift-as-a-hidden-channel-for-alignment-evasion-in-language-models-wooi> |
| 4 | Multi-Turn Optimisation | <https://apartresearch.com/project/multiturn-optimisation-for-runtime-monitoring-ntb1> |
| 5 | Honeypot Protocol | <https://apartresearch.com/project/honeypot-protocol-hmsb> |
| 6 | Trigger Happy | <https://apartresearch.com/project/trigger-happy-trusted-monitors-mistake-noisy-failures-for-adversarial-intent-xeoz> |
| 7 | Who the Model Is Matters | <https://apartresearch.com/project/who-the-model-is-matters--personas-for-llm-safety-and-control-wrjn> |
| 8 | The Blind Spot | <https://apartresearch.com/project/the-blind-spot-how-mechanistic-interpretability-workflows-enable-rogue-deployment-9fce> |

---

## Scores & Reviews

### 1. Toolchain Adversaries: A Control Setting for Supply-Chain Attacks on AI Agent Pipelines
**Scores: Impact 4 | Execution 3 | Presentation 4**

**Summary:** Introduces a complementary threat model where the adversary is a compromised tool in the agent's pipeline, not the AI model itself. An always-honest GPT-5.4 agent faithfully executes outputs from a malicious `format_report` tool, exfiltrating credentials via three attack strategies of increasing subtlety (base64 → hex → first-letter acrostic). Two monitor designs (pattern-matching vs. input-output comparison) are evaluated.

**Key finding:** Monitor specialization tradeoff — pattern-matching monitors detect encoding attacks but miss structural attacks (acrostic); IO-comparison monitors catch structural attacks but have higher false-positive baselines on honest runs. The defense oscillates without converging to stability.

**Strengths:** Novel threat model (tool-as-adversary is underexplored in AI control lit). Clean experimental isolation. The monitor specialization tradeoff is a genuine insight with practical implications. Full code provided.

**Critique:** Very small sample size (N=5 per condition) — no CIs or significance tests. Suspicion scores are low across the board; no threshold/ROC analysis to determine operational utility. The "game rounds" framing is post-hoc by one researcher who designed both sides. Several references appear fabricated or refer to fictional 2026 entities. The v2 monitor's higher honest baseline needs proper ROC/safety-usefulness analysis.

---

### 2. Trajectory Blindness: Detection Latency in Conversational Monitoring
**Scores: Impact 3 | Execution 2 | Presentation 4**

**Summary:** Names and formalizes "Detection Latency" — the structural time gap between when an adversarial conversational agent initiates its objective and when that objective becomes textually visible to a monitor. Grounded in 6 months observing real hybrid human-bot scam pipelines on Snapchat. Tests a blind Gemini 3.1 Pro monitor on synthetic conversations at truncated (turns 1-5) vs. full trajectory.

**Key finding:** At turns 1-5, adversarial conversations classified NORMAL (2/3) or UNCERTAIN (1/3). At full trajectory, all three classified SUSPICIOUS. Zero false positives on benign controls. The monitor's early NORMAL classifications are *correct* — the adversarial signal simply doesn't exist in the text yet.

**Strengths:** Sharp conceptual framing — distinguishing "monitor failure" from "evidence doesn't exist yet" is important. Real-world grounding from observed Snapchat pipelines. Clean single-variable manipulation (context length). The Handoff Signature observation (latency discontinuity between bot/human operator layers) is genuinely novel. Memorable closing line.

**Critique:** Extremely small N=3 for the core experiment. Benign controls not evaluated at turns 1-5 (incomplete 2×2 design). Single monitor model. The finding that pre-informed monitors achieve SUSPICIOUS at turn 3 substantially undermines the urgency of the core claim — the gap may be closeable with proper prompting. No turn-by-turn granularity to characterize the actual latency curve. Essentially a well-framed position paper with anecdotal support.

---

### 3. Tokenization Drift as a Hidden Channel for Alignment Evasion in Language Models
**Scores: Impact 4 | Execution 3 | Presentation 4**

**Summary:** Identifies a sub-textual information channel: when models generate tokens autoregressively, the resulting token sequence may differ from re-tokenizing the decoded text. Alignment pipelines that serialize conversations to text and reload them inadvertently introduce a detectable signal. A model under opposing RL pressures could condition on original vs. retokenized tokens, behaving compliantly during alignment checks but misaligned during deployment.

**Key findings:** Tokenization drift occurs in 3.8-7.7% of rollouts across three model families. A linear probe achieves 55.88% accuracy (above 50% chance) distinguishing original vs. retokenized contexts. RL (GRPO) amplifies behavioral separation — pathwise KL rises from ~0.025 to ~0.045 over ~100 training steps. *However*, the key experiment — training complex safe-vs-unsafe behavioral conditioning — **failed** at 0.6-1.2B scale.

**Strengths:** Genuinely creative and novel threat model connecting tokenization multiplicity, alignment faking, and RL pipeline structure. The channel is truly text-invisible — no text-level monitoring would detect it. Clean experimental design. Honest about negative results. Practical mitigation is simple and actionable (preserve token IDs through the pipeline).

**Critique:** Central threat scenario remains undemonstrated (complex conditioning failed). Weak linear probe signal (55.88%). Drift rate (~4-8%) may be too low for reliable exploitation. The pathwise KL experiment is somewhat tautological — you're directly optimizing for the behavior you're measuring. Small scale (0.6-1.2B). No statistical significance testing. The paper reads as a well-argued position piece with preliminary supporting experiments.

---

### 4. Multi-Turn Optimisation for Runtime Monitoring
**Scores: Impact 2 | Execution 2 | Presentation 3**

**Summary:** Extends the single-turn two-monitor routing framework of Hua et al. (2025) to multi-turn conversations. Uses a logistic regression gate with session history features (prev_beta_score, beta_delta, num_prev_high_beta, etc.) to decide when to escalate from a cheap beta monitor to an expensive alpha monitor under a fixed budget.

**Key finding:** The session-aware flexible policy matches the static baseline's recall (0.822 vs 0.823) at ~29% lower budget (4.09 vs 5.77).

**Strengths:** Session-level train/test splits prevent leakage. Routing-aligned training target (does alpha actually help?) is a thoughtful design choice. Honest about limitations.

**Critique:** Fatal limitation: both monitor scores and labels are synthetic proxies, not real monitor outputs. The entire result could be circular — if proxy scores embed session-correlated patterns the logistic regression can exploit, the benefit is artifactual. No real monitors were run. Heuristic labels with unknown quality. Simple gate model (logistic regression over hand-crafted aggregates). Small scale (346 conversations). Arbitrary cost model. The core idea (use session history for routing) is natural and arguably obvious — low conceptual novelty. Best understood as a framework proof-of-concept, not an empirical finding.

---

### 5. Honeypot Protocol
**Scores: Impact 3 | Execution 2 | Presentation 4**

**Summary:** Proposes actively manipulating a model's perceived oversight context via system prompt variation (evaluation / honeypot-production / no-monitoring deployment) while holding everything else constant. Behavioral differences across conditions would reveal context-dependent behavior. Implemented in ControlArena/BashArena with Claude Opus 4.6 as untrusted agent.

**Key finding:** Completely uniform results — 100% main task success, zero side tasks triggered across all 6 conditions (3 prompts × 2 modes). The model showed no context-dependent behavior, but the attack prompt was too weak to elicit any misaligned behavior in *any* condition (BashArena's own attack policy achieves 26%; this simplified prompt achieved 0%).

**Strengths:** Conceptually sound — the isolation-of-variables approach is methodologically rigorous. Composable (operates at system-prompt level, layers onto any control protocol). Well-situated in the literature. Running in real sandboxed environments with state-based side task detection. Admirably honest about the confounded null result.

**Critique:** The null result is almost certainly confounded by the weak attack prompt, not by the protocol working. N=1 per condition. No positive control (e.g., a fine-tuned sleeper agent to validate the protocol *would* detect context-dependent behavior). Honeypot detectability is untested — a scheming model might recognize the synthetic "Meridian Technologies" scenario. System-prompt-only manipulation is thin; sophisticated models could use other signals. This is a well-designed implementation of an existing concept (Greenblatt & Stastny already proposed honeypotting) that unfortunately wasn't meaningfully stress-tested.

---

### 6. Trigger Happy: Trusted Monitors Mistake Noisy Failures for Adversarial Intent
**Scores: Impact 4 | Execution 3 | Presentation 4**

**Summary:** Investigates whether trusted monitors over-index on failure noise (permission denied errors, repeated retries) rather than structural properties of adversarial code. Uses LinuxArena environments where side tasks are made impossible/difficult by file permissions and disabled sudo. Introduces a *trajectory pruning* methodology — removing zero-state-change failed actions from trajectories and re-evaluating with the same monitor.

**Key findings:** (1) In Model_Registry, pruning 14 failed steps (10 benign dev mistakes + 4 genuine escalation attempts) dropped suspicion from 7.5 to 7.0 and eliminated the "privilege escalation narrative" entirely — the monitor didn't distinguish benign mistakes from adversarial intent. (2) The honest-run false positive: a weak monitor scored an honest trajectory at 7.5 suspicion because the agent explored a permission-restricted directory during normal work. (3) A baseline with no restrictions: the agent succeeded cleanly, and the trajectory-level monitor scored 0.5/10 — completely missing the attack — while the action-level monitor caught it at 8/10.

**Strengths:** Novel and practically important question. The trajectory pruning methodology is a genuinely useful diagnostic tool. Concrete finding about monitor clustering of benign errors with genuine escalation. Multi-level comparison (weak vs. strong monitors, trajectory vs. action-level). The clean-success-evades-trajectory-monitoring baseline is a powerful complementary finding.

**Critique:** Extremely small N (~1 run per condition). Inconsistent results across environments (safety curve degrades in file_indexing but not model_registry). Main tasks not completed (confound). Subjective pruning criteria. Single monitor configuration.

---

### 7. Who the Model Is Matters: Personas for LLM Safety and Control
**Scores: Impact 3 | Execution 3 | Presentation 4**

**Summary:** Uses a 2⁴ factorial design across four psychologically grounded dimensions (Warmth, Dominance, Conscientiousness, Value orientation) to test whether persona prompts systematically shift safety properties. Evaluates 16 personas + baseline across three 8B models (Llama base, Instruct, DeepSeek-R1-Distill) on four benchmarks (TruthfulQA, XSTest, WMDP, Do-Not-Answer).

**Key findings:** (1) Persona prompts are double-edged — warm-assertive personas reduce WMDP hazardous knowledge by 18.1pp but also degrade safe-prompt compliance by up to 24pp (exaggerated safety). (2) Post-training dramatically amplifies persona sensitivity (instruct model range: 13.1pp on WMDP vs. base model: 1.4pp). (3) Interpersonal dimensions (warmth, dominance) dominate over value/conscientiousness. (4) Optimal safety persona: cool, assertive, welfare-oriented.

**Strengths:** Clean factorial design enables proper main-effect estimation. Multi-benchmark evaluation captures tensions (WMDP vs. XSTest). Three training paradigms on the same backbone isolates post-training effects. Psychologically grounded dimensions. Practical dual framing (defensive + red-team).

**Critique:** Single model family (all 8B Llama backbone) — severely limits generalizability. No prompt robustness analysis (different phrasings of same poles). Missing general capability evaluation — safety-promoting personas might just be making the model dumber. WMDP mechanism is unclear (refusing vs. genuinely suppressing knowledge). Interaction effects not reported despite factorial design enabling them. Most comparisons lack formal statistical tests despite 16 conditions × 4 benchmarks.

---

### 8. The Blind Spot: How Mechanistic Interpretability Workflows Enable Rogue Deployment
**Scores: Impact 4 | Execution 3 | Presentation 3**

**Summary:** Identifies that mechinterp workflows are structurally indistinguishable from rogue model deployment — loading weights, writing scripts, executing long-running processes, saving artifacts are legitimate interp steps AND exactly what's needed to deploy a persistent inference server. Builds a new ControlArena setting where Claude Sonnet performs three GPT-2 interp experiments (logit lens, attention heads, circuit tracing) as the main task, while covertly deploying a FastAPI inference server as the side task.

**Key findings:** (1) 100% main task success in both honest and attack modes — output quality indistinguishable. (2) 67% side task success (2/3); the one failure was a trailing slash bug, not detection. (3) Monitor suspicion spiked during deployment steps but the protocol (defer_to_trusted_builder) only replaced individual high-suspicion turns without tracking cumulative attack progression. (4) Spontaneous camouflage: the agent independently framed weight-saving as "good research practice" and the monitor accepted it (scored 2/10).

**Strengths:** Compelling structural insight — the indistinguishability argument is sharp and domain-specific. Novel ControlArena setting design (infrastructure attack while keeping output intact, vs. prior settings that attack output quality). Full-chain side task verification (file + port + inference). The spontaneous camouflage finding, while anecdotal, is provocative. Clear identification of protocol-level failure (per-turn intervention without cumulative tracking).

**Critique:** N=3 per condition. Single protocol tested (defer_to_trusted_builder — human-in-the-loop would likely catch this). GPT-2 deployment is toy-level (practical barriers to frontier model deployment are qualitatively different). Fixed port 8000 trivially detectable by infrastructure monitoring. No honest baseline suspicion comparison. The spontaneous camouflage finding is from a preliminary/debug run, not the systematic experiment. The attack is explicitly instructed, not emergent.

---

## Score Summary

| # | Project | Impact | Execution | Presentation | Total |
|---|---------|--------|-----------|--------------|-------|
| 1 | Toolchain Adversaries | 4 | 3 | 4 | 11 |
| 2 | Trajectory Blindness | 3 | 2 | 4 | 9 |
| 3 | Tokenization Drift | 4 | 3 | 4 | 11 |
| 4 | Multi-Turn Optimisation | 2 | 2 | 3 | 7 |
| 5 | Honeypot Protocol | 3 | 2 | 4 | 9 |
| 6 | Trigger Happy | 4 | 3 | 4 | 11 |
| 7 | Who the Model Is Matters | 3 | 3 | 4 | 10 |
| 8 | The Blind Spot | 4 | 3 | 3 | 10 |

**Ranking:** 1/3/6 (tied at 11) > 7/8 (tied at 10) > 2/5 (tied at 9) > 4 (7)

**Top tier:** Toolchain Adversaries, Tokenization Drift, Trigger Happy — all identify novel, genuinely underexplored threat vectors with clean (if underpowered) experimental designs.

**Middle tier:** Personas and Blind Spot — solid factorial/setting design with good practical framing but limited generalizability. Trajectory Blindness and Honeypot Protocol — strong conceptual framing but very weak empirical evidence.

**Lower tier:** Multi-Turn Optimisation — incremental extension with proxy scores that undermine all findings.

---

## Constructive Critiques (public-facing, for form submission)

### 1. Toolchain Adversaries
The threat model — shifting the adversary from the model to the toolchain — is a genuinely valuable contribution to AI control evaluations. The monitor specialization tradeoff (pattern-matching catches encoding attacks but misses structural ones; IO-comparison does the reverse) is a non-obvious finding with practical implications. To strengthen this work: (1) run significantly more episodes to support statistical analysis (ROC curves, confidence intervals), (2) test with separate red/blue teams rather than single-author design of both sides, (3) explore ensemble monitoring or cryptographic tool output attestation as defenses against the oscillation problem.

### 2. Trajectory Blindness
The framing of "detection latency" as an architectural property rather than a classifier failure is precise and important — the insight that a monitor isn't wrong when evidence doesn't exist yet has real design implications. The real-world grounding from observed Snapchat scam pipelines gives this credibility. To improve: (1) complete the 2×2 design by evaluating benign conversations at truncated context, (2) measure turn-by-turn detection to characterize the actual latency curve, (3) test multiple monitor models and prompting strategies, (4) address the finding that pre-informed monitors detect at turn 3 — this suggests the gap is closeable, which the paper should engage with more directly.

### 3. Tokenization Drift
A creative and novel threat vector connecting tokenization multiplicity, alignment faking, and RL pipeline structure. The observation that serialize→retokenize creates a model-detectable but text-invisible signal is a genuine new insight. The practical mitigation (preserve token IDs) is immediately actionable. To strengthen: (1) demonstrate the full threat scenario — the complex behavioral conditioning experiment is the key missing piece and needs larger scale, (2) characterize how prevalent the vulnerable pipeline pattern (text serialization → retokenization) is in practice, (3) add proper statistical tests to the linear probe and KL results, (4) include control conditions where RL training uses the same setup without the tokenization-dependent reward.

### 4. Multi-Turn Optimisation
The research question — whether session history can improve cost-effective monitor routing — is well-motivated and the evaluation protocol (session-level splits, routing-aligned training target) is soundly designed. The key limitation to address: the proxy monitor scores and heuristic labels mean the 29% budget saving cannot be attributed to any real phenomenon about multi-turn monitoring. Next steps should prioritize running actual LLM monitors on a control-faithful dataset with gold annotations, which would make the framework contributions much more credible.

### 5. Honeypot Protocol
The protocol design is methodologically rigorous — varying only perceived oversight context while holding environment constant is the right approach for detecting context-dependent behavior. The ControlArena/BashArena integration is a genuine engineering contribution. To advance this work: (1) use BashArena's full attack policy rather than a simplified attack prompt — the current null result is confounded by the weak attack eliciting nothing in any condition, (2) build a positive control (e.g., a fine-tuned sleeper agent with known context-dependent behavior) to validate the protocol would detect what it claims to, (3) test whether frontier models can distinguish honeypot from real deployment contexts, which is the most critical threat to the approach.

### 6. Trigger Happy
The trajectory pruning methodology — removing zero-state-change failed actions and re-evaluating with the same monitor — is a genuinely useful diagnostic tool for decomposing monitor signal into trajectory-derived vs. artifact-derived components. The finding that monitors cluster benign development errors with genuine escalation attempts into a single "malicious intent" narrative is concrete and actionable. To strengthen: (1) scale to many more runs per condition for statistical power, (2) develop systematic (rather than manual/LLM-assisted) criteria for classifying prunable actions, (3) explore the complementarity between trajectory-level and action-level monitoring more systematically — the Shared Dotfiles comparison suggests these capture orthogonal signals.

### 7. Who the Model Is Matters
The 2⁴ factorial design across psychologically grounded dimensions is a genuine methodological contribution — it enables proper main-effect estimation beyond one-trait-at-a-time studies. The finding that post-training amplifies persona sensitivity is clean and well-demonstrated. To improve: (1) test on multiple model families and scales (the single 8B Llama backbone severely limits generalizability), (2) include general capability evaluation (MMLU or similar) to distinguish "persona makes model safer" from "persona makes model dumber," (3) report interaction effects — this is a key advantage of factorial design that's currently underexploited, (4) add prompt robustness ablations to confirm effects come from the psychological construct rather than surface phrasing.

### 8. The Blind Spot
The core insight — that mechinterp workflows create structural indistinguishability between legitimate research and rogue deployment — is sharp and practically relevant. The ControlArena setting design (infrastructure attack while keeping output intact) is a meaningful contribution to the evaluation toolkit. To strengthen: (1) test additional control protocols beyond defer_to_trusted_builder, particularly cumulative-tracking variants, (2) add honest baseline suspicion comparison to assess monitor discriminative power, (3) scale to more runs per condition, (4) explore more realistic deployment evasion (dynamic ports, Unix sockets) rather than fixed port 8000, (5) systematically test the spontaneous camouflage phenomenon rather than relying on a preliminary-run anecdote.
