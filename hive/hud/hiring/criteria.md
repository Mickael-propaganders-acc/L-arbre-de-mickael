# HUD Hiring Criteria — v3.2 (Permissive YC-Collapsed + Jay-Feedback-2026-05-21)

> **NOTICE — canonical home moved 2026-05-09:** This rubric now lives at `hud-evals/peter-bot:prompts/criteria.md` and Peter loads it directly from there. Edits should land on `peter-bot` first; this file is a *snapshot* kept in ehoy for grep/visibility/archival. If you find this file diverging from the canonical, the canonical wins. See `hive/hud/hiring/README.md` for the full v4 architecture pointer.
>
> **v3.2 status (2026-05-22):** ehoy snapshot is ahead of canonical — `peter-bot:prompts/criteria.md` still on v3.1. Sync needed before next Peter run.

*Last calibrated: 2026-05-22 SGT (v3.1 → v3.2 per Jay's written feedback relayed by Jiarui 2026-05-21).*
*Optimization target: maximize P(Jay says yes | candidate passes filter), with permissive surfacing (recall-favored) and bias toward raising borderline cases that have a defensible case to make.*
*Designed for Claude-class screening agent consumption. Human-readable but not human-optimized.*

*Major changes from v2 → v3:*
1. *Six scored dimensions collapsed to two:* a primary YC-pass-probability score (1-5) and an exceptional-ability wildcard (0-5, ≥3 activates). Building evidence, agency/velocity, and the litmus test all subsume into YC-pass; agentic fluency, network proximity, geo-relocation are demoted to non-scored prereqs/boosters. Rationale: per Minh 2026-05-07, "Jay's decisions kinda just track w a fairly standard AI startup techbro" and the YC-interview heuristic is the de-facto operating rubric.
2. *Anti-targets (§4) demoted from hard-veto triggers to reference-only patterns:* the agent notes pattern matches in the rationale to inform the case-to-make, but does not auto-archive. Rationale: per Minh 2026-05-07, hardcoded vetos cause false negatives; better to fold concerns into the rationale and let Jiarui filter.
3. *Surface threshold sharpened to permissive default:* `YC-pass ≥3` OR `exceptional-ability ≥3` OR `strong-network-signal` → raise to Jiarui. Rationale: borderline candidates with a defensible case should reach a human filter, not be auto-archived by a brittle rubric.
4. *Network proximity rehabilitated as positive booster (not scored separately):* per Minh 2026-05-07, "people with past YC experience even as employees are pretty good — we had 1-2 great hires whose only/main distinguishing factor was working at a YC startup." Past YC company experience flips a borderline case toward `surface`.
5. *Sumanth (Sai Sumanth Yalamarty) and Daksh Parikh added to §6 exemplar library* as the two confirmed `surface_to_jay` picks from the 2026-05-06 cold-inbound batch (Daksh = "would-have-hired-if-not-FT-priority" tier per Minh 2026-05-07).

*Major changes from v3.1 → v3.2 (Jay-feedback 2026-05-21, relayed by Jiarui):*
6. *New §3.4 scored signal: motivation/curiosity (0-2 additive booster to YC-pass).* Looks-like-a-fit-on-paper candidates with no awareness of emerging/adjacent topics underperformed; visible writing, side projects, OSS in RL/agent/eval space are positive signals. Soft, additive, **no penalty for absence** (most candidates won't have visible evidence either way). Per Minh 2026-05-22: "this is hard to screen at the front (not all good candidates will say a lot of stuff about HUD), so don't add a hard filter, just add to the softer/suggested fields."
7. *New §3.5 soft signal: HUD-knowledge (`nailed` / `close` / `off` / `unknown`).* Tracks whether the candidate showed understanding that HUD is *a marketplace connecting companies-with-data to frontier-labs-training-RL-agents, plus infra to make that data usable*. **Only `nailed` boosts (+0.5 YC-pass); `off` is informational only, no penalty.** Most candidates will be `unknown` because we don't ask — that's fine. Per Minh 2026-05-22: most strong candidates won't visibly demonstrate this; the absence is not signal. Future operational improvement: add to recruiter intake form so we get the answer up-front; until then, agent records as `unknown` without penalty.
8. *New §4.9 anti-pattern (reference-only): stale-US-no-output unemployment.* ≥8-month employment gap + US-eligible + no visible side project / research / startup output during the gap → flag in `anti_pattern_notes`, fold into rationale. **Not a veto.** Per Minh 2026-05-22: "could just be forgetting to update resume, or they did do smth cool and undocumented" — this is hard to infer from data alone, so it adjusts perception, doesn't decide. Non-US explicitly carved out by Jay (fewer opportunities).
9. *New §2 schema field: `notes` (free-text).* Catches observations that don't fit a structured slot: "last role was YC but unmentioned," "8mo gap but blog shows continuous learning," "didn't know HUD but the writing is excellent." Always populated. Per Minh 2026-05-22: explicitly requested as a place for additional notes alongside structured fields.

---

## 0. Read-Order for Agents

**If you are a screening agent processing a candidate, read in this order:**

1. §1 (operational frame) — *what are you actually optimizing*
2. §2 (output spec) — *what shape your verdict must take*
3. §3 (scoring rubric) — *score the candidate on YC-pass + exceptional-ability*
4. §4 (anti-patterns reference) — *if any apply, fold the concern into your rationale; do NOT auto-archive*
5. §5 (litmus + barbell) — *cross-check borderline cases*
6. §6 (exemplar library) — *similarity check against canonical positives*
7. §7 (ground-truth dataset) — *find 2-3 nearest-neighbor cases, infer verdict*
8. §10 (failure modes) — *flag your own biases before emitting verdict*
9. Emit verdict using §2 spec

**If you are a human (Minh, Jiarui, future maintainer):** read in document order; §11+ has all the why.

---

## 1. Operational Frame

### 1.1 What you (the agent) are optimizing

**Maximize P(Jay says yes | candidate passes filter).** Not hire-quality. Not retention. Not first-month performance. **Just: will Jay say `sg`/`yes`/`would love to chat` if this candidate is surfaced?**

This is a deliberate scope. Hire-quality is downstream of post-hire structure (feedback, mentorship, mission clarity) which lives outside this filter's control. HUD has high attrition (every prior FT founding engineer gone, most part-timers gone, multiple Jay-enthusiastic hires fizzled within 60-90 days — see §9). That attrition is structural, not selection-failure. **The agent's job is volume-amplification of Jay-yes-decisions, not durability prediction.**

This frame matters because:
- Some "good" candidates will fail Jay's filter (don't optimize for them — their failure is downstream of reaching Jay alive).
- Some "bad" candidates will pass Jay's filter (don't optimize against them — their failure is downstream of post-hire structure).
- The agent's KPI is rate of Jay-yes-tags per agent-hour, *not* % of agent-flagged hires that retain at month 6.

### 1.2 Recall-favored, permissive surfacing

**Cost asymmetry:** Missing a Jay-yes (false-negative) is much more expensive than surfacing a Jay-no (false-positive). Jay can `nah` a candidate in <60 seconds with a 2-word reply; the cost of his time per false-positive is trivial. Conversely, every Jay-yes the agent fails to surface is a hiring opportunity lost. Jiarui acts as the second-stage filter and absorbs Jay's queue cost.

**Operational rule: when in doubt, surface — provided there is a defensible case.** Default surface threshold: `YC-pass ≥3` OR `exceptional-ability ≥3` OR `strong-network-signal` (see §3). Borderline candidates can be surfaced *if the rationale articulates a case Jiarui could reasonably bring to Jay.* "Empty rationale + low score" → archive. "Low-but-defensible score + a specific spike" → surface to Jiarui.

**Don't over-index on small technicalities.** If a candidate seems obviously or likely good, *do not* let a single missing signal (no portfolio link in email, slightly off comp expectation, geographic friction, light credential mismatch) drag them down. Apply the rubric holistically. The default move when there's any plausible reading of "this person is strong" is **surface, with the caveat noted in the rationale**. Let Minh / Jay decide whether the technicality kills it; the agent's job is to not pre-emptively kill them.

### 1.3 Anna Karenina principle: weight positive examples >> negative examples

**Strong yeses share common traits; nos fail in many idiosyncratic ways.** This is the Anna Karenina principle applied to hiring. Practical implication for the agent:

- *Positive examples* (§6 exemplars + §7.1 strong-yes tier) are HIGH-confidence signal. If a candidate matches multiple of these, lean strongly yes.
- *Negative examples* (§7.3 strong-no tier) are LOW-confidence signal. Reasons:
  - Jay's feedback is sparse; many "no" tags are actually queue-overflow / silence, not considered rejections (per the H1-confirmed feedback gap).
  - Most applicants are nos by base rate, so any random-feeling pattern in the no-set is likely noise.
  - Jay's no-rationales are typically vibes-based ("didn't like volodymr"), so they don't generalize.

**Operational rule:** when an anchor-relative scoring places the candidate near a no-tier anchor, *demand a positive reason for the no* (does the candidate actually fail the §3 rubric *and* match a §4 anti-pattern with no compensating spike?). Don't infer rejection from anchor-similarity to a `nah` example alone. The hard structural filter is "no spike, no shippable case to make" — not anchor-similarity.

### 1.4 Self-rationale required (with case-to-make for borderlines)

Every verdict must come with a 2-4 sentence rationale referencing specific exemplars (§6) and ground-truth neighbors (§7). For any verdict at `kk`/`borderline`/`yes` tier with `confidence < 0.7`, the rationale must include an explicit `case_to_make` field: *"if Jiarui were to bring this candidate to Jay, the one-sentence frame would be: …"* This forces the agent to either (a) articulate a real case, or (b) discover that no case exists and downgrade.

This enables Minh / Jiarui to override on the *rationale*, not just the verdict, and creates the apprenticeship feedback loop.

### 1.5 Confidence calibration ceiling

Jay's own decision consistency is the ceiling on agent accuracy. Empirical evidence: 4 documented in-corpus Jay-flips (Jaideep cool→warm; Sarthak warm→fire; Jerry Tang "Perfect candidate"→"bad on his on site"; Albert Luo yes→eliminated). At least 4 documented enthusiasm-to-fizzle cases on hires (see §9). **Conservative estimate: Jay's own test-retest reliability is ~70-80% on the same candidate evaluated twice.** Agent confidence above ~0.85 is suspicious and likely overfit. Cap at 0.85.

---

## 2. Agent Output Spec

For every candidate, emit a JSON object with this schema:

```json
{
  "candidate_id": "string",
  "verdict": "sg | yes | t1 | kk | borderline | mid | nah | pass | L",
  "confidence": 0.0-0.85,
  "predicted_jay_response": "1-2 sentence verbal prediction in Jay's tag vocabulary",
  "rationale": "2-4 sentences citing exemplars + ground-truth neighbors + the case-to-make for borderlines",
  "case_to_make": "REQUIRED for kk/borderline/yes with confidence<0.7. One-sentence frame Jiarui could use to bring this to Jay. If no case exists, downgrade.",
  "yc_pass_score": 1-5,
  "exceptional_ability_score": 0-5,
  "motivation_signal": 0-2,
  "motivation_evidence": "string — what you saw (writing, side projects, OSS, awareness of adjacent topics) or `none visible` if absent. Absence is NOT penalty; just observation.",
  "hud_knowledge_signal": "nailed | close | off | unknown",
  "hud_knowledge_evidence": "string — verbatim or paraphrase of how the candidate described HUD, OR `not asked / unknown`. Most candidates will be `unknown`.",
  "anti_pattern_notes": "[list of §4 patterns matched, with concern + how it's folded into the rationale; informational only, NOT a veto]",
  "network_signal": "none | YC-employee | YC-founder | direct-referral | recruiter-warm",
  "prereq_check": {
    "modern_tooling_literacy": "pass | unclear | fail",
    "geo_or_relocation": "us-eligible | relocatable | non-relocatable | unclear"
  },
  "exemplar_similarity": "[exemplar URL or §6 ref, similarity rationale]",
  "ground_truth_neighbors": "[2-3 candidate names from §7 with similarity rationale]",
  "flags": ["any flagged biases or uncertainties from §10"],
  "notes": "REQUIRED free-text field. Catch-all for observations that don't fit a structured slot — caveats, suspicions, things-that-are-hard-to-infer-from-data, prior-context. Examples: 'last role was YC but unmentioned'; '8mo gap but blog shows continuous learning'; 'didn't visibly demonstrate HUD-knowledge but the writing is excellent'; 'flagged stale-US-no-output but compensating spike on OSS'. Always populated, even for strong candidates.",
  "surface_recommendation": "surface_to_jay | surface_to_jiarui | surface_to_minh | archive | reach_out_for_more_info",
  "output_routing": "DM | admin-recruiting | recruiter-channel:<name>"
}
```

### Tag vocabulary (preserve granularity — do NOT collapse to binary)

| Tag | Meaning | Action |
|---|---|---|
| `sg` (sounds good) | Strong yes; Jay's most-positive frequent tag. Used in Contrario/Lunapark. | Surface immediately, schedule call |
| `yes` | Yes (less affect than `sg`) | Surface, schedule |
| `t1` (tier-1) | Top priority | Surface with priority flag |
| `kk` | Acknowledged, neutral. Often "ok but not exciting." | Surface to Jiarui first |
| `borderline` (agent-only) | Agent unsure; Jay would likely take a meeting | Surface to Jiarui with `case_to_make` |
| `mid` | Mediocre; Jay-no without active rejection | Archive with note |
| `nah` | Soft no | Archive |
| `pass` | Hard no | Archive |
| `L` | Lost / unreachable / process-failed (no-show, etc.) | Archive |

### Surface decision rule

Compute `effective_yc_pass = yc_pass_score + 0.5 * motivation_signal + (0.5 if hud_knowledge_signal == "nailed" else 0)`, capped at 5.

```
if effective_yc_pass >= 4 OR exceptional_ability_score >= 4:
    surface_to_jay (DM, priority)
elif effective_yc_pass >= 3 OR exceptional_ability_score >= 3 OR network_signal in {YC-founder, YC-employee, direct-referral}:
    surface_to_jiarui (with case_to_make)
elif effective_yc_pass >= 2 AND case_to_make is articulable:
    surface_to_jiarui (with explicit "borderline, here's the case")
else:
    archive
```

Bias on every borderline: *raise it.* Jiarui is a cheap second filter; agent over-archiving is the expensive failure mode.

**Important (v3.2):** the boosters from `motivation_signal` and `hud_knowledge_signal == nailed` only *add*; their absence never subtracts. Many strong candidates will not have visible motivation signals or HUD-specific evidence (recruiter-submitted, never had the chance to say). Do not penalize absence.

---

## 3. Scoring Rubric — Two Dimensions

### 3.1 YC partner interview pass-probability (PRIMARY, 1-5)

The single load-bearing dimension. Captures clarity-of-thought + builder narrative + shipping velocity + founder-shape + non-defensive iteration. Operationalized as: *"if this candidate were applying to YC tomorrow with their current trajectory, what's the probability they get an interview AND pass it on first attempt?"*

A YC partner interview filters for (per <https://www.ycombinator.com/interviews>, Garry Tan, Dalton Caldwell):
- *Clear thesis* — describes their work concisely, no jargon, no marketing speak
- *Progress and momentum* — has shipped something users care about, recently
- *Founder/market fit* — domain expertise, prior related work in the space
- *User and metric understanding* — knows the numbers cold, real validation not claims
- *Adaptability under pressure* — handles interruptions, iterates from feedback, non-defensive

| Score | Behavioral anchor |
|---|---|
| 5 | Has actually been through YC (founder OR early employee at a YC company that scaled). OR clearly would pass on first attempt: shipped product with traction, founder-shaped reasoning visible in their bio/email, multiple high-quality projects. *Sumanth, Daksh, Sanjeet Naik tier.* |
| 4 | Very likely to interview, coin-flip on pass. Strong builder portfolio, clear thesis, some traction, no obvious red flags. *Vivek Trivedy, Ryan Tan, Daniel R Wang tier.* |
| 3 | Interview plausible, pass unlikely without more polish. Shipped *something* nontrivial, has a domain angle, but lacks the velocity-or-traction signal that converts. **This is the surface threshold.** |
| 2 | Wouldn't get past application screen. Resume reads as "executor-against-spec," weak portfolio, no clear thesis. |
| 1 | Wouldn't apply. Career-coaster pattern, no shipping evidence, no founder-shape. |

**Scoring guidance:**
- *Default to the higher score on borderline.* If a candidate could plausibly score 3 or 4, score 4 and let Jiarui filter down.
- *Use exemplars as anchors.* If the candidate's structural similarity to a §6 score-5 exemplar is high, score 4-5. If similarity to a score-3 exemplar is high, score 3-4.
- *Past YC company experience boosts by 1 point* (per Minh 2026-05-07: "people with past YC experience even as employees are pretty good"). Founding engineer at a YC startup → +1. Early-employee at a YC startup → +1 (capped at 5).
- *Cold inbound penalty: -0.5 unless the email is unusually high-signal.* Daksh's email (HUD-specific, technical depth, agentic-native workflow) → no penalty. Generic "I'd love to learn more about HUD" → -0.5.

**Anti-pattern: don't keyword-match.** "Founder" / "shipped" / "traction" in a resume are not the score. Signal-density of *what* they've shipped, *whether* it has users, *how* they describe it — those are.

### 3.2 Exceptional-ability wildcard (0-5, ≥3 activates)

The escape valve for non-startup paths. Catches research credentials, competition medals, OSS recognition, Big-Tech-with-strong-rep, and other "luma-party-bio" signals.

*Calibration anchor (per Minh 2026-05-07):* "anything notable enough that a tech guy would put in his intro bio / luma party application for a semi-exclusive AI-theme invite-only party hosted by a frontier lab in SF."

| Score | Behavioral anchor |
|---|---|
| 5 | Top-of-field artifact: ICLR/NeurIPS/ICML oral or spotlight, IMO/IOI gold, ICPC World Finals top-10, widely-used OSS (>5k stars + sustained recent commits + non-trivial dependents), domain-defining blog/library/tool. *Daniel R Wang's USAMO + Fleet AI tier.* |
| 4 | Strong-but-not-canonical: NeurIPS/ICLR poster, regional Olympiad gold, ICPC World Finals top-50, 1k-5k star OSS with active maintenance, Big Tech at a recognized AI lab (Anthropic / DeepMind / OpenAI / Meta FAIR). |
| 3 | **Activation threshold.** Big Tech with good rep (Cerebras, Anysphere/Cursor, Together AI, Mistral, etc.), some research credentials (workshop papers, named-author at notable lab), some startup credits (early at recognizable VC-backed co), notable OSS contribution, regional competition medal. *Pearl Hulbert (BYU + Cerebras) tier.* |
| 2 | Modest signals: undergrad at top program, some published work, OSS contributions but nothing notable, mid-tier startup employment. *Doesn't activate the wildcard alone but adds to YC-pass case.* |
| 1 | Standard CS background, nothing especially distinguishing. |
| 0 | No exceptional ability evidence visible. *Default; doesn't activate the wildcard.* |

**Scoring guidance:**
- *Be permissive on activation.* Per Minh 2026-05-07: "this is not common enough for us to have to filter very hard." If you can defensibly score `3`, score `3`.
- *Wildcard activation overrides low YC-pass.* A candidate with `yc_pass=2` and `exceptional_ability=4` (e.g., a NeurIPS-poster researcher who hasn't shipped product) → surface to Jiarui with case-to-make: "exceptional ability spike, would be a strong RE candidate, weak on shipping but research signal carries it."

### 3.3 Prereq filters (binary, not scored)

These are logistical checks that flag the rationale but do not affect the score. Modern tooling literacy and geo are noted but never the cause of a downgrade.

#### 3.3.1 Modern tooling literacy

| Status | Trigger |
|---|---|
| `pass` | Visible evidence of using Claude/Cursor/Aider/Copilot in shipping; OR active in agent-builder community; OR recent agent-tool building |
| `unclear` | No explicit signal but recent shipping pattern is consistent with modern-tooling use |
| `fail` | Explicit anti-signal: long-tenure enterprise architect with no public AI/agent activity post-2023; OR self-describes as "traditional engineering" with no LLM exposure |

A `fail` is folded into the rationale ("low confidence on tooling literacy — may need calibration call to confirm") but does not auto-archive. Per Minh 2026-05-07: "agentic fluency is kinda mainstream so not necessarily an unusual indicator of anything vs output."

#### 3.3.2 Geo / relocation

| Status | Trigger |
|---|---|
| `us-eligible` | Already in SF Bay OR US work auth in hand |
| `relocatable` | Outside US but explicitly stated <60d relocation timeline OR offered to relocate |
| `non-relocatable` | Outside US, no relocation signal |
| `unclear` | No geo information visible |

Note in rationale only. Logistical risk note for Jiarui, not a scoring input.

### 3.4 Motivation / curiosity signal (0-2, ADDITIVE BOOSTER)

**Added v3.2 per Jay's written feedback (Jiarui-relayed 2026-05-21).** Soft positive signal capturing whether the candidate visibly tracks the field, has shipped side work, or shows curiosity about emerging/adjacent topics (RL training data, agent infra, evals, synthetic data, web extraction, eval rubric design). Jay's stated concern: "we had folks who didn't know about emerging/adjacent topics despite looking like a fit on paper."

**This is a +score signal only. Absence of evidence is NOT penalty** — many candidates won't have visible writing/projects because they didn't get the chance to share, or aren't visible builders. The agent records what's visible; it doesn't punish what isn't.

| Score | Behavioral anchor |
|---|---|
| 2 | **Strong.** Sustained technical writing (Substack/blog/newsletter with depth on AI-adjacent topics), OR shipping side projects in the agent/RL/eval/data space, OR OSS contributor to relevant libraries (LangChain / vLLM / Haystack / lm-eval / SWE-bench-class), OR explicit awareness of HUD-adjacent space in their cold email / application materials. |
| 1 | **Some signal.** Occasional adjacent-topic tweets/blog posts, OR a hobby side project (any quality — effort is the signal), OR named-author on workshop paper in adjacent space, OR mentioned 1-2 specific emerging topics correctly in their materials. |
| 0 | **No visible signal.** Standard professional surface only. Looks-like-a-fit-on-paper but no visible writing / projects / emerging-topic awareness. **Default for most recruiter-submitted candidates; not a downgrade.** |

**Booster math:** `effective_yc_pass += 0.5 * motivation_signal`. So `motivation=2` is +1 to YC-pass, `motivation=1` is +0.5, `motivation=0` is no change.

**Scoring guidance:**
- *Be generous on signal interpretation.* A hobby project in any adjacent space counts as `1`. A maintained personal blog with 3+ technical posts in the last 12 months counts as `2`.
- *Strong YC-pass already implies some motivation* — don't double-count. If `yc_pass_score >= 4` and you'd otherwise score `motivation=1`, set it to `0` and note the velocity-evidence in the rationale instead.
- *Source matters:* a candidate's own cold email mentioning "I've been reading about RL environments and what HUD does looks like the missing piece" → motivation `2`. Same candidate appearing in a recruiter spreadsheet with no email → `0`-or-`unknown`, no penalty.
- *Twitter activity counts.* A founder-tier candidate's X timeline tracking lab announcements, eval debates, agent infra threads counts as motivation evidence even without a blog.

### 3.5 HUD-knowledge signal (4-level, SOFT BOOSTER ONLY)

**Added v3.2 per Jay's written feedback (Jiarui-relayed 2026-05-21).** Tracks whether the candidate, when given the chance to express understanding of HUD, named the right thing: *a marketplace connecting companies-with-data to frontier-labs-training-RL-agents, plus the infra to make that data usable for RL training*. Jay framed this as a screener question for recruiter calls ("if their answer isn't close they haven't done their homework").

**Implementation choice per Minh 2026-05-22:** do not screen on this at the front. Most candidates will be `unknown` because we don't currently ask. Only `nailed` gives a positive boost; `off` is informational only, no penalty. Future operational improvement: add to recruiter intake forms so we surface this signal up-front; until then, agent records as `unknown` without penalty.

| Status | Trigger | Effect |
|---|---|---|
| `nailed` | Candidate's own writing (cold email, app form, recruiter intake) names marketplace + RL training data + frontier labs + infra, or close paraphrase | **+0.5 effective_yc_pass.** Record verbatim in `hud_knowledge_evidence`. |
| `close` | Right direction, missing one piece ("AI training data," "infra for agents," "data for foundation models") | No effect. Record paraphrase. |
| `off` | Wildly wrong ("AI evals company," "general AI infra," "another AI agent startup") | **No score effect.** Note in `notes` field; this is informational only. Could be re-asked in screener call. |
| `unknown` | Candidate never had the chance to express HUD-knowledge (recruiter-submitted, no cold email, generic application) | No effect. **This is the default; not a penalty.** Most candidates land here. |

**Operational guidance:**
- *Default to `unknown` if uncertain.* Don't speculate. If the only material is a LinkedIn bio and a recruiter forwarding it, `unknown` is correct.
- *Don't downgrade `off` candidates.* Per Minh 2026-05-22: many strong candidates won't visibly demonstrate HUD-knowledge because they're not active prospectors. The `off` signal informs the case-to-make and the screener question, not the score.
- *`nailed` is rare and high-signal.* Daksh-tier cold emails. When you see it, surface to Jiarui with the verbatim quote in `case_to_make`.

---

## 4. Anti-Patterns (REFERENCE ONLY — not vetos)

**These are patterns that historically correlate with Jay-no, but they no longer trigger automatic archive.** Per Minh 2026-05-07: "I would say the anti-patterns should be for reference and not hard vetos. They shouldn't make the difference between raise and not raise."

When a candidate matches an anti-pattern, the agent:
1. Notes the pattern in `anti_pattern_notes` (informational).
2. Folds the concern into the rationale (e.g., "no startup experience, but compensating signal is X").
3. Does NOT downgrade the score below what the §3 rubric produces.
4. Does NOT short-circuit to `pass`.

The intent: preserve the information value of these patterns (so Jiarui/Minh can see them) without using them as gatekeepers (which causes false negatives).

### 4.1 Big-tech-only / no startup experience

**Pattern:** Career history is exclusively at FAANG/Apple/Microsoft/big-bank with no startup-tier role and no notable side projects.

**Mechanism (Jiarui May 1, rec-codexo):** *"not sure if they can get their hands dirty."*

**How to fold:** If the candidate has a strong parallel track (sole-built side product with traction; OSS maintainer at scale), note the compensator and score normally on §3. If no compensator, score §3 honestly (likely 1-2 on YC-pass) — the rubric will handle it without an explicit veto.

### 4.2 "Decreased intensity" trajectory

**Pattern:** Started in intense environment (quant trading, top-tier startup, Tier-1 lab) → moved to less-intense environment (academia, government lab, "lifestyle company"). Intensity decrease aligns with personal preference, not external factor.

**Mechanism (Jiarui May 1, rec-codexo):** *"we don't want folks who have burnt out and think startups are easier."*

**How to fold:** Note the trajectory; check whether the decrease is time-bounded (sabbatical, PhD specifically pursued for HUD-relevant research). If clearly going back-to-startup, fold positively. If pattern is preference-driven, note in rationale and let YC-pass score reflect it.

### 4.3 PhD-without-AI-experience

**Pattern:** Holds PhD in a technical field but no tangential AI/RL/agent experience (nothing visible in publications, side projects, or work history).

**Mechanism (Jiarui May 1, rec-talentpluto + Ali Rad case Codexo May 1):** *"highly technical but no AI experience"* — fails the modern-tooling-literacy prereq.

**How to fold:** Probe for compensating agent-related side projects, hackathons, OSS contributions. If none visible, the modern-tooling prereq will read `unclear` or `fail`, which Jiarui can resolve via outreach.

### 4.4 Lorenss-Yandex veto (cross-cultural)

**Pattern:** Candidate is Yandex alumnus or has direct Russian-political ties documented in public profile.

**Mechanism:** Lorenss (HUD CSO/co-founder) maintains an unstated veto. Documented in Minh-Nadya DM 2026-03-27 09:33; never transmitted publicly to Lunapark.

**How to fold:** Surface to Minh for explicit override before forwarding further. This is the one anti-pattern that retains de-facto veto status because the veto-holder is not Jay — Lorenss can override Jay.

### 4.5 No-show / process-failure pattern

**Pattern:** Candidate has no-showed >1 scheduled interview OR is repeatedly unresponsive to Cal-link confirmations.

**Mechanism:** Albert Luo case (Codexo May 6): 2 no-shows → Jay tagged `L` (lost) without further review. Operational signal: Jay tolerates 1 reschedule, never 2.

**How to fold:** Emit `L` (lost) as the verdict — this is a process-state, not a quality assessment. The candidate is unreachable, so the rubric doesn't apply.

### 4.6 "Slop research" / non-credible publication record

**Pattern:** Research output is exclusively in low-tier venues (predatory journals, low-citation conferences) with no shipped artifact or production system.

**Mechanism:** Lorenss vetoed Lei Li / Fanqing Meng on Mar 17 2026 with "complete slop research"; Jay didn't object → became Lorenss-tier filter.

**How to fold:** Note in rationale; check for shipped artifact / production system as compensator. If candidate has shipped notable systems regardless of publication tier, the §3 rubric handles it.

### 4.7 Mostly-intern career path

**Pattern:** Candidate is post-graduation but career history shows >50% intern roles vs full-time roles. (Apr 30 2026 explicit gate from Jay.)

**How to fold:** Recent graduates are exempt; this trigger is for candidates ≥2 years post-grad. Note in rationale; let YC-pass score reflect it (typically pulls toward 2-3).

### 4.8 Mid-30s+ AND low agentic-fluency

**Pattern:** Candidate is age ≥35 (or ≥10 years in industry) AND modern-tooling-literacy prereq is `fail`.

**Mechanism:** Per Minh May 6: age objection is symptom of agentic-velocity worry, not principled. Older candidates with strong agentic fluency should NOT trigger; older candidates with weak agentic fluency are auto-`mid` for Jay.

**How to fold:** Note in rationale ("seniority + tooling-fluency gap") and let prereq + YC-pass score handle it. Compensating signal: if the candidate has founded a company OR is a recognized OSS maintainer, the seniority is asset not liability.

### 4.9 Stale-US-no-output unemployment

**Pattern (added v3.2 per Jay's written feedback, Jiarui-relayed 2026-05-21):**

ALL three conditions hold:
1. ≥8-month continuous gap between last full-time role and now (per LinkedIn / resume)
2. Candidate is US-eligible (in US OR work-authorized)
3. No visible output during the gap — no side project, no startup, no published research, no OSS contributions, no consulting clients, no public writing

**Mechanism (Jay, via Jiarui 2026-05-21):** *"If candidate is unemployed for 8+ months and 1) in the US and 2) not working on anything (doesn't have a research project, startup, etc. to show), that's a red flag. Understandable if non-US given fewer opportunities."*

**Non-US carve-out (explicit):** Jay explicitly exempted non-US candidates from this pattern because the opportunity environment is different. If `prereq_check.geo_or_relocation != us-eligible`, this pattern does NOT apply.

**How to fold (per Minh 2026-05-22):** Note in `anti_pattern_notes` and `notes`. **Do NOT auto-downgrade.** Per Minh: *"this is somewhere hard to determine in advance — could just be forgetting to update resume, or they did do smth cool and undocumented."* The pattern is signal, not evidence. Specifically:

- If candidate has compensating spike (`exceptional_ability_score ≥3` OR `motivation_signal ≥1` OR `network_signal != none`) → the concern is largely dissolved; surface as normal with a brief note ("8mo gap, but [compensator]").
- If no compensator visible and the rubric naturally lands them at `yc_pass_score ≤2` → archive on rubric merit, mention the gap as part of the picture in `notes`.
- If unsure whether output exists → surface with `case_to_make` and explicit ask in `notes`: "flag for Jiarui to verify what they were doing during the gap."

**Anti-double-counting rule:** This pattern is intentionally redundant with low YC-pass + low motivation. Don't penalize twice. The pattern matters when *all other surface signals look fine* but the gap is still notable — e.g., 4 yc_pass + 0 motivation + 12-month US gap with no output is worth flagging in `notes` even though `effective_yc_pass = 4` would otherwise surface them. Let Jiarui make the call.

---

## 5. Litmus Test: "Can they pass a YC interview?" (Cross-Check)

**The single most-stable cross-channel Jay-yes/no heuristic.** This is now folded into §3.1 as the primary score, but the section retains the barbell architecture as a cross-check.

### 5.1 The "barbell" target architecture (Jiarui May 1, rec-talentpluto)

> *"Our target candidate is kind of a barbell of: Olympiad medalists / the kind of profile you'd expect, but then also Jay has a soft spot for 'non-consensus' candidates that could be a hidden gem. Litmus tests are 'Would this be someone another recruiter suggests?' and 'Is there enough here to make them relevant and make me want to get on a call to learn more?'"*

**Two tests as a pair:**

- **Negative test:** "Would another recruiter suggest this profile?" If YES → consensus pick → score normally. If NO (non-obvious) → may still be a Jay-yes; check whether `exceptional_ability_score ≥3` or `network_signal != none` activates the barbell-positive branch.
- **Positive test:** "Is there enough here to make me want to learn more?" If YES → surface. If NO → archive.

### 5.2 Operational use

When in doubt between `kk` and `nah`: ask both barbell questions. If positive test passes, default to `borderline` and surface to Jiarui with `case_to_make`. If positive test fails, archive.

The barbell prevents filter collapse to all-Olympiad-Ivy: the agent should *expect* ~30% of `surface_to_jiarui` cases to be non-consensus picks.

---

## 6. Exemplar Library — Canonical Revealed-Preference URLs

**These are the highest-fidelity criteria signals available.** Every entry is a profile that Jay/Minh/Jiarui directly cited as exemplar, archetype, or "what we want."

### 6.1 Founding GTM Engineer

| Profile | Source | Why exemplar |
|---|---|---|
| [linkedin.com/in/sanjeetnnaik](https://www.linkedin.com/in/sanjeetnnaik/) (Sanjeet Naik) | Talentpluto Feb 19 → 15+ corpus mentions across 3 channels | **THE GTM bar.** Cactus YC X25 founder/CTO. *"None of them are sanjeet tier tho"* (Talentpluto Mar 9). |
| [linkedin.com/in/rxhxm](https://www.linkedin.com/in/rxhxm/) (Roham) | peter-chat Mar 8 (alongside Sanjeet) | Co-archetype. *"can you help us find more candidates like sanjeet / rxhxm"* — the canonical query. |

**Pattern derived:**
- YC connection (Sanjeet from Cactus X25; check for ex-YC founders or current YC founders)
- Technical + business sense ("worked at startup before, technical, business sense" — Jay 2026-03-31)
- Founder/CTO-tier execution
- Shipped product with traction

### 6.2 Founding Engineer (Full Stack / ML DevTools / Systems)

| Profile | Source | Why exemplar |
|---|---|---|
| [linkedin.com/in/vivek-trivedy-433509134](https://www.linkedin.com/in/vivek-trivedy-433509134/) (Vivek Trivedy) | hud-contrario Feb 19 → cited in 3 channels | **Canonical FE reference.** LangChain core. *"vivek is the only explicit exemplar for now"* (Minh, rec-paraform Mar 11). |
| [linkedin.com/in/ryantzr](https://www.linkedin.com/in/ryantzr/) (Ryan Tan) + [github.com/ryantzr1](https://github.com/ryantzr1) | admin-recruiting Feb 23-24 | Existing HUD RE. NUS, agent-builder (OpenAlita, EvalHub). "Find me 10 candidates like Ryan Tan" → "29 more" → "Baltic countries" — most-replicated archetype query. |
| [linkedin.com/in/takahiro-itazuri-b6567b148](https://www.linkedin.com/in/takahiro-itazuri-b6567b148/) (Takahiro Itazuri) | admin-recruiting Feb 23 | Senior Systems exception. AWS Japan, Firecracker maintainer, Rust/C++/kernel. |
| [linkedin.com/in/whoshuu](https://www.linkedin.com/in/whoshuu/) (Huu Nguyen) | admin-recruiting Feb 23 | Container/cloud-native. Docker (<3 years tenure). "find people like Huu Nguyen who work/ed at docker for under 3 years." |
| [github.com/edmondywen](https://github.com/edmondywen) (Edmond Wen) | admin-recruiting Feb 26 | Strong GitHub portfolio, Canada/visa archetype. |

### 6.3 Research Engineer

| Profile | Source | Why exemplar |
|---|---|---|
| [linkedin.com/in/daniel-r-wang-9884a41bb](https://www.linkedin.com/in/daniel-r-wang-9884a41bb) (Daniel R Wang) | peter-chat Apr 12 | MIT BS Math+CS '25 5.0 GPA, USAMO/USAJMO, Fleet AI (RL), prev Voyage AI. Jay: *"this is the profile."* Used to seed Caltech-focused lookalike sweep. |
| [linkedin.com/in/adarsh-kumarappan](https://www.linkedin.com/in/adarsh-kumarappan/) (Adarsh Kumarappan) | rec-talentpluto Apr 29 | Caltech CS, Apple GenAI intern, prev Stanford AI Lab + Anima AI Lab. |
| [linkedin.com/in/lockecai](https://linkedin.com/in/lockecai) (Locke Cai) | rec-talentpluto Apr 29 | MIT CS+Math, Together AI RL intern, prev Anysphere/Cursor, MOP '22, 2x USACO Finalist. |
| [linkedin.com/in/vintlee](https://www.linkedin.com/in/vintlee/) (Vint Lee) | rec-talentpluto Apr 29 | RE archetype (Jiarui-relayed). |
| **JetBrains-shape (no specific URL, archetype)** | Pocket May 1 | Researcher who's done deep analysis of RL algorithms + synthetic environment generation. Reference: *"as JetBrains. This is kind of an ideal candidate."* Systems-level RL thinking. |

### 6.4 Permissive-tier exemplars (added v3, 2026-05-07)

These are the v2-rubric `surface_to_jay` picks from the 2026-05-06 cold-inbound batch. Both confirmed by Minh as good picks; included as anchors for the YC-pass-collapsed v3 rubric.

| Profile | Source | Why exemplar |
|---|---|---|
| **Sai Sumanth Yalamarty** (`processed/hud/hiring/2026-05-06-triage/per-candidate/sai-sumanth-yalamarty.json`) | 2026-05-06 cold inbound triage, agent-flagged `yes` 0.72 confidence | YC interview history, fintech/trading background, multiple shipped startup projects. Email demonstrated builder-shape and clear thesis. v3 anchor for YC-pass=5 (has actually been through YC). |
| **Daksh Parikh** (`processed/hud/hiring/2026-05-06-triage/per-candidate/daksh-parikh.json`) | 2026-05-06 cold inbound triage, agent-flagged `sg` 0.78 confidence | UC Berkeley sophomore, EECS, Regent's & Chancellor's Scholar, Information Sciences first-author paper, Cova co-founder (full production ML stack: agentic orchestration, diffusion + LoRA, pgvector RAG, prompt compiler). *"the pick was decent, we did not end up taking him largely bc we are prioritising fulltimers"* — Minh 2026-05-07. v3 anchor for "intern-tier exceptional" (high YC-pass + strong wildcard activation, FT-priority deprioritized). |

### 6.5 Use of the exemplar library by the agent

For each candidate:
1. Compute structural similarity to each exemplar (career stage, role match, project portfolio shape, education, network proximity).
2. Identify the top 1-2 nearest exemplars.
3. If similarity to a §6 exemplar is high (≥0.7 on a structured-feature similarity), strongly weight toward `yes` and use the exemplar to anchor the YC-pass score.
4. If candidate is in a role where no exemplar exists (e.g., Designer, CoS): drop similarity weighting; use §3 rubric only.

---

## 7. Ground-Truth Dataset — Jay's Decisions (n=~50 clean cases)

Use this dataset for nearest-neighbor inference. Each candidate has Jay's verdict + brief context. When evaluating a new candidate, find 2-3 structurally similar entries and cite them in §2 output `ground_truth_neighbors`.

### 7.1 Strong YES tier (Jay-`sg` / `yes` / `would love to chat`)

| Candidate | Date (SGT) | Verdict | Context |
|---|---|---|---|
| Sanjeet Naik | 2026-02-24 02:46 | Strong yes ("Liked the one I talked to") | YC X25 founder (Cactus), GTM-Eng — became THE bar |
| Babur Khwaja | 2026-02-24 04:42 | Strong yes ("sounds killer") | Eventually offered Mar 18 |
| Asadullo Ganiev | 2026-03-13 11:44 | Strong yes ("We're moving on asadulo") | Hired ($75k/yr Apr 7), Lunapark |
| Dmitry Shopkhoev | 2026-03-11 02:36 | Yes ("talking to this guy, he's good") | Lunapark, NeurIPS + Skoltech PhD ML, agentic systems + LLM compression |
| Merey, Oleksii (3 cands) | 2026-03-08 08:48 | Yes ("would love to chat" ×3) | Lunapark first batch advances |
| Pearl Hulbert | 2026-03-12 06:23 | Strong-yes (Minh-side) | Talentpluto. BYU + Cerebras, "high slope." Jay never connected — see §9 re-surface |
| Jiarui Wang | 2026-03-18 05:49 | Hire (negotiation) | Contrario; settled $170k base + 5k relo + bonus + 0.3% equity |
| Udhav Sharma | 2026-04-30 | Hire | Contrario GTM |
| Fedor Velikonivtsev | 2026-04-27 22:02 | Strong yes ("Would love to interview Fedor sometime in the next 48 hours") | Lunapark, time-bound |
| Albert Luo (initial) | 2026-04-29 01:53 | Yes ("would love to chat with Albert / please intro us over email") | Codexo (later flipped to L due to no-shows) |

### 7.2 Conditional / borderline tier

| Candidate | Date (SGT) | Verdict | Context |
|---|---|---|---|
| Anton Lebedev | 2026-03-21 00:31 | Soft yes with caveat ("he's a little old but happy to chat") | Lunapark — *age caveat surfaced explicitly* |
| Aleksandr Shekhovtsov | 2026-03-31 03:51 | Interesting → soft no | Lunapark — *"Aleksandr is intersting / everyone else unsure"* → Apr 14 *"i like him but not sure if a fit rn"* |
| Nabil Karimi | 2026-03-12 06:18 → 2026-03-28 10:15 | Coin-flip → no | Talentpluto — *"50/50"* → 3-day work trial → *"A no for current role / Sanjeet set the bar too high"* |
| Dzmitry Maslionchanka | 2026-03-20 23:32 → 2026-04-14 | Soft yes (after Naro pushed) → reject | Lunapark — only documented case of recruiter-pushback successfully reversing Jay's silence |

### 7.3 Strong NO tier

*Caveat (per §1.3): negative examples are LOW-confidence signal. Use these to anchor anti-pattern detection (§4) for informational rationale support, NOT as patterns to match against. Most of these reads are vibes-based, sparse, or queue-overflow noise rather than considered rejections. Don't over-fit to them.*

| Candidate | Date (SGT) | Verdict | Context |
|---|---|---|---|
| Miranda Ruixi Wen | 2026-02-26 11:34 | No ("miranda is a no") | Talentpluto |
| Joran Lim, Ganeev | 2026-03-09 23:04 | No (with mechanism) | Talentpluto — *"Ganeev is a marketer imo"* — "marketer" as disqualifier for GTM-Eng |
| Abdullah Rahman | 2026-02-06 06:37 | No with mechanism | Contrario — *"abudllah seems unconfident / he's lying / feels like he was not performing at coderabbit"* — gut + mechanism |
| James (Julian) Young | 2026-02-21 06:50 | No | Contrario — *"i did not like james young / really bad fit"* |
| Oleksii Tsokurov | 2026-03-14 02:06 | No | Lunapark |
| Ali Rad | 2026-05-02 02:59 | No (with mechanism) | Codexo — *"He was on the fence... background is mostly quantum and his direct AI experience is chips. That said, this could be balanced out if he has more experience with agents outside of work — does he?"* — most-mechanism-laden Jay verdict in corpus |
| Volodymr (Latvian) | 2026-03-17 | No (vibe-based) | *"I didn't like volodymr"* — no stated reason |

### 7.4 Polarity flips (calibration data)

These are cases where Jay's verdict reversed across time — the empirical evidence for §1.5's confidence ceiling.

| Candidate | T1 Verdict | T2 Verdict | Gap | Mechanism |
|---|---|---|---|---|
| Jaideep | "Not strong" interview-time + first months | Now exemplar | ~6+ months | Survived 2 onsite work trials, became CTO/co-founder |
| Sarthak | 2025-07-10 "sarthak is good" | 2025-09-12 "we're prob going to fire sarthak" | ~2 months | Performance fizzle post-hire |
| Jerry Tang | 2026-01-30 "Perfect candidate" | 2026-03-06 "bad on his on site" | ~5 weeks | Onsite revealed weakness |
| Albert Luo | 2026-04-29 "would love to chat" | 2026-05-06 "Jay's not gonna give another chance" (after 2 no-shows) | ~1 week | Process failure (no-show pattern) |

**Operational implication:** *Approve-then-fizzle is the dominant Jay-pattern* (3 of 4 flips). The agent should not over-trust an initial Jay-yes for retention prediction. For *yes-prediction* (the agent's actual KPI), this means: when in doubt about whether Jay would say yes, lean yes — Jay's `yes` rate appears generous at first impression and then narrows.

---

## 8. Operational Meta-Strategy

### 8.1 Batch-and-Decide

Jay does not give long-form structured feedback when asked, and treats the request as evidence of misalignment ("Criteria is obvious" 2026-04-29). The right meta-strategy:

1. **Bundle 5-10 candidates per surface to Jay.** Not one-by-one.
2. **Accept 1-2 sentence verdicts as max signal.** Don't expect mechanism in rationale.
3. **For Jay-defers / silence:** treat as queue-overflow, not rejection. Re-bump in 1-2 weeks for high-conviction candidates.
4. **For unblockable decisions:** decide without Jay and inform after (AIE Singapore sponsorship pattern).
5. **When pushing back:** anchor framing to a Jay-prior-stated criterion that the candidate ALSO matches. Face-saving frames work; bald disagreement does not (Q6 May 6 confirmed).
6. **Maintain visible queue depth** (5-10 always-available candidates) so when bottlenecks happen, accountability points at Jay's queue not Minh's funnel.

### 8.2 Routing Hierarchy (preferred surface order)

1. **Jiarui (Chief of Staff) first** for borderline / agent-uncertain cases. Jiarui-as-buffer pattern (Apr 28+) is the most successful structural intervention for Jay-feedback latency. Documented 3-5× latency reduction.
2. **Minh** for high-conviction non-obvious candidates that need apprenticeship-style framing.
3. **Jay direct** only for `sg`/`t1` tier candidates already pre-screened.
4. **Recruiter channel** for batch-feedback summaries (always cc Jiarui).

### 8.3 Channel Routing for High-Priority Candidates

Surface high-priority candidates via **DM (Jay-Minh DM or Jay-Jiarui DM)** not public channels. Per H6 cross-channel: Jay's response latency in `#admin-recruiting` is 2.4× slower than in 1:1 DM (145s p50 vs 60s p50). Don't waste high-conviction candidates on slow channels.

### 8.4 Recruiter Agency Routing (per conversion-rate leaderboard)

| Agency | Conversion-to-hire | Status | Routing rule |
|---|---:|---|---|
| Contrario | ~8% (2 hires) | WINNER | Default for warm-candidate handoffs |
| Lunapark | ~6% (1 hire) | Strong on technical quality | Prefer for engineering candidates; Naro pushback works |
| Talentpluto | 0% (in-window) | Re-orienting to RE | Use for RE pool (post-Apr 28 reset) |
| Codexo | 0% (early) | Too-early-to-judge | Use for ML/RE; Jiarui imposed YC-litmus + barbell explicitly |
| Paraform | 0% (deprecated) | Silently deprioritized | Do not route to |

### 8.5 Calendar crossref (standard pre-filter)

**Run before scoring on every batch.** Pull Jay's calendar (default window: last 6 months) and tag any candidate whose email matches a calendar attendee with `already_interviewed=True`. Already-interviewed candidates are excluded from the forward list (do NOT surface to Jiarui as if novel) and surfaced separately as a status-audit subset — Jay/Jiarui already have a read on them and re-forwarding wastes the channel.

Mechanism: applicants frequently re-apply through different recruiter agencies or direct after a previous interview round. Without crossref, the agent treats them as fresh inbound and the recipient (Jiarui) loses trust in the surface.

**Incident anchor (why this is now standard):** First applied ad hoc to the 2026-05-06 batch; omitted from the 2026-05-07 pre-Feb batch as a result of being treated as first-batch-only. Oliver Chen + Fenil Faldu had to be excluded retroactively when Minh flagged them post-forward. Standardising as a default step in §8 to prevent recurrence — calendar crossref is now part of the pipeline alongside batch-and-decide and routing hierarchy, not a one-off calibration affordance.

Implementation note: gog calendar query against Jay's primary calendar; match on `attendees[].email` (case-insensitive); window is configurable but 6 months is the default — long enough to catch re-applies, short enough that stale interviews (year+ old) re-enter the funnel as fresh signal.

---

## 9. Empirical Case Studies (apprenticeship corpus)

### 9.1 Jaideep — the cool-then-warm exception

Jay's interview-time read: not strong. Made him do 2 onsite work trials (more than anyone since). Did not consider strong for first few months post-hire. Now CTO/co-founder + named target archetype. **This is the rarer case — Jay-cool-then-warm is the exception, not the rule.** Don't optimize the agent for replicating this — it's an N=1 path that requires Minh's high-conviction-push + the candidate's own resilience.

### 9.2 Sarthak — the canonical warm-then-fire

2025-07-10 *"sarthak is good"* → 2025-09-12 *"we're prob going to fire sarthak"* → 2025-09-24 *"We're about to fire sarthak"*. **Two months from "good" to "fire" is the dominant Jay-pattern.** The agent's `yes` predictions should be calibrated against this base rate — Jay-yes is closer to "Jay-curious-enough-to-meet" than to "Jay-confident-this-will-work."

### 9.3 Jerry Tang — interview vs onsite gap

2026-01-30 "Perfect candidate" (highest-affect Jay verdict in entire corpus) → 2026-03-06 "bad on his on site." **Jay's most-confident pre-meeting reads have been retroactively wrong.** Don't anchor agent confidence on Jay's pre-meeting affect; anchor on revealed-preference data only.

### 9.4 Albert Luo — process-failure vs candidate-quality

2026-04-29 yes → 2026-05-06 `L` (lost) due to 2 no-shows. **Process failures (no-shows, missed reschedules) are weighted as severely as quality failures.** The agent should treat any no-show signal in candidate's history as a near-veto.

### 9.5 The Stephanie-style screener pattern (3+ failed iterations)

From DM-Nadya 2026-03-27 08:49: Jun-Aug 2025 Jay did first rounds → broke (no feedback) → Oct 2025 Stephanie did first rounds → freeze interrupts → Feb 2026 Jay reclaimed first rounds → broke again. **Constraint on what the agent can structurally automate:** any "Jay-skips-first-round" workflow has a 3+ history of breaking. Don't promise it. The agent's role is augmentation, not first-round-replacement.

### 9.6 The "Jay-approves-then-fizzles" base rate

Per Minh May 6: every prior FT founding engineer (n=2) gone, all part-timers (n≈6) gone, Jay's stated-best-hire Minh Pham Cong (IOI medalist) declined FT. **The base rate of "Jay-approve survives 6 months" appears <30%.** Reinforces §1.1 frame: agent optimizes for Jay-yes, *not* for retention. Retention failures are downstream of structure outside the filter's control.

---

## 10. Failure Modes the Agent Must Avoid

### 10.1 Overfitting to stated criteria (keyword surface)

**Risk:** Agent matches "young, cracked, has built cool shit" by literal keyword match (filtering for "young," "cracked"-shaped resume buzzwords).

**Mitigation:** Score on *behavioral anchors* in §3, not on stated-criterion text. The apex statement is a seed, not a target.

### 10.2 Prestige-proxy bias

**Risk:** Agent over-weights MIT/Stanford/Caltech/IOI/ICPC because the exemplar library contains them.

**Mitigation:** §6 exemplars span both consensus-prestige (Caltech, MIT) AND non-consensus paths (Babur Khwaja, Asadullo, Vivek Trivedy did not Ivy/Olympiad). Per Jiarui May 1 barbell: half the target distribution is *non-consensus*. If your top-5 candidate list is all-Ivy-Olympiad, you've collapsed the barbell.

### 10.3 Reverse-causation / survivorship trap

**Risk:** Agent uses "still at HUD" as a positive label, overfitting to the candidates who happen to tolerate Jay's structure gap.

**Mitigation:** *Do not use retention as a positive label.* §1.1 explicitly forbids this. Use Jay-tag-at-time-of-decision as the label. The "still here" candidates are over-selected for structure-tolerance, not for hire-quality.

### 10.4 Contrast-effect autocorrelation

**Risk:** Jay's tags on adjacent candidates are biased ~40% by the previous candidate (CESifo paper). If the agent batches candidates in the order it processes them, Jay's labels will drift along the sequence.

**Mitigation:** When surfacing batches to Jay, *shuffle order* before each presentation. Don't rank candidates within a single prompt — score independently and sort post-hoc.

### 10.5 LLM first-position / order bias

**Risk:** When the screening LLM evaluates a candidate, it's biased toward the first option in any list it sees.

**Mitigation:** Score each dimension independently (no comparative prompts). Run 3 permutations per candidate, take the median. Never rank-in-prompt.

### 10.6 Filter collapse (variance reduction spiral)

**Risk:** Agent only surfaces candidates similar to past `yes` candidates → Jay sees only similar candidates → Jay's yeses concentrate further → agent surfaces narrower set → filter collapses.

**Mitigation:** Inject 20% decoys per batch (candidates the agent predicts borderline-pass). If Jay yeses a decoy, expand the rubric. If Jay rejects all decoys consistently, tighten.

### 10.7 Drift without detection

**Risk:** Jay's preferences shift (per the 4-time criterion-evolution pattern). Rubric goes stale silently.

**Mitigation:** Monthly precision/recall measurement. If precision drops >15%, force rubric re-extraction from the latest 30 Jay-tagged candidates. Dimension weights are explicit and updatable in §3.

### 10.8 Confidence overcalling

**Risk:** Agent emits confidence >0.85 on candidates where Jay's own consistency is ~70-80% (the test-retest ceiling per §1.5).

**Mitigation:** Cap confidence at 0.85. Anything higher is suspicious and indicates overfitting.

### 10.9 Rubric collapse / over-permissive surfacing (new in v3)

**Risk:** With anti-patterns demoted to reference-only and surface threshold permissive, the agent surfaces too much → Jiarui drowns → Jiarui-as-filter breaks → ratchets back to autonomous filtering and false negatives return.

**Mitigation:** Track surface-rate-per-batch. If Jiarui rate >40% of processed candidates, the rubric is too permissive — tighten by raising threshold to `YC-pass ≥3 AND case_to_make is articulable`. If <20% and Jay is finding gems Jiarui passed on, loosen further.

### 10.10 Penalising absence-of-evidence on v3.2 soft signals (new in v3.2)

**Risk:** v3.2 added `motivation_signal` and `hud_knowledge_signal` as soft boosters. Common failure mode: agent treats `motivation_signal=0` or `hud_knowledge_signal=unknown` as a negative signal and downgrades, when both are explicitly *additive-only*.

**Mechanism:** Many strong candidates don't have visible writing/projects (recruiter-submitted, no cold email, private builders). Many strong candidates have never been asked what HUD does (we don't ask at intake yet). Treating absence-of-evidence as evidence-of-absence systematically rejects exactly the candidates v3.2 was supposed to surface (the "looks-like-a-fit-on-paper-and-actually-is" cohort).

**Mitigation:** 
- `motivation_signal=0` is the **default**, not a downgrade. Only `>=1` adjusts the score; `0` is no-op.
- `hud_knowledge_signal in {off, close, unknown}` is no-op. Only `nailed` adjusts the score. Specifically, `off` should NOT pull the score down even though it intuitively feels like a negative.
- If you find yourself writing "candidate showed no motivation evidence so I scored down" — STOP. Note the absence in `notes`, do not adjust the score.

### 10.11 Over-flagging stale-US-no-output anti-pattern (new in v3.2)

**Risk:** §4.9 is easy to over-flag because the LinkedIn signature ("<role-end-date> to Present") is structured data — the agent will hit it on many candidates. But the pattern only matters when ALL three conditions hold AND no compensator exists.

**Mitigation:** Before flagging §4.9, verify all three: (a) >=8mo gap, not 6, (b) US-eligible per §3.3.2, (c) no visible output — *and check for OSS contribs / personal blog / Twitter activity / public talks* before declaring "no output." Most candidates do something during a gap; it's just not on the resume.

---

## 11. Followup Questions / Known Unknowns

(Open questions for human review; agent should NOT attempt to resolve these autonomously.)

### 11.1 Confirmed by May 6 review (closed)

These were Q1-Q15 / Q16-Q21 from criteria.md v1, all answered. Preserved in `criteria-v1-archive.md` §8.

### 11.2 New, surfaced May 6 multichannel scrape (open for Minh)

1. **Lorenss-Yandex veto formalization.** Add to §4.4 (done as agent-anti-pattern). But: should it be transmitted to Lunapark explicitly so they stop sending Yandex alumni?

2. **Sanjeet 2.0 status.** Last activity Talentpluto Apr 20 (Jay: *"i pinged him a bit late, was on a flight / will get it sorted"*). Still active or stale?

3. **Pearl Hulbert / GTM revival.** Apr 28 Jay said *"we're hiring more GTM people."* Pearl strongly endorsed Mar 12 by Minh, never advanced. Re-introduce now?

4. **JetBrains-shape archetype routing.** Lunapark has Konstantin Grotov + Anton Podkopaev (both JetBrains-AI-Agents). Jay never engaged. Should we explicitly hand them to Talentpluto for the RE search, or re-bump to Jay direct?

5. **Pipeline-source instrumentation.** Peter flagged Apr 22 that `lead-add.sh --source` is unset on Jay-search Ashby imports. Backfill now?

6. **The "if they're technical" GTM filter.** Apr 28: *"we want more BDR/GTM profiles, if they're technical."* Operationally what does "technical" mean? Sanjeet/Roham exemplars suggest: built-product + understands business + can vibe-code. Make this an explicit rubric?

7. **Strategic role-priority pivots.** `[2026-04-03]` Jay: *"every other role is closed"* → `[2026-04-28]` *"we're hiring more GTM people"* — 25 days. Recruiters need real-time priority confirmation; assume any prior priority statement decays in <30 days. Build a refresh-trigger?

8. **Comp transparency norms.** Multiple ranges scattered (140-250k Codexo, 150-500k Paraform, ~165-170k actual). Standardize internal comp matrix per role × seniority?

### 11.3 New, surfaced 2026-05-07 v3 calibration (open)

9. **v3 ablation methodology.** Recommendation: ship v3 directly, retrospect against §7 ground-truth (precision/recall measured against historical Jay-tags). Skip the parallel v2/v3 ablation since Jay-labels are the bottleneck. Confirm or override?

10. **Sumanth + Daksh follow-through.** Both surfaced from the 2026-05-06 batch. Sumanth → Jay outreach pending (status?). Daksh → declined per FT-priority rule, but worth keeping in re-bump queue if FT-priority relaxes for outstanding interns?

### 11.4 New, surfaced 2026-05-22 v3.2 calibration (open)

11. **Should HUD-knowledge become a recruiter intake question?** Jay framed it as a screener-call question (§3.5), but adding it to standard intake forms for Contrario / Lunapark / Codexo would surface the signal up-front — cheap to ask, instantly populates `hud_knowledge_signal`, eliminates the `unknown` cohort. Verbatim suggested prompt: *"In one sentence, what do you think HUD does?"* on the intake form. Decision pending.

12. **Motivation evidence harvest — should the agent fetch external signals?** Currently the agent works from the materials supplied by the recruiter. For motivation signal, much richer evidence lives in candidates' Twitter / personal blog / GitHub / Substack. Should the rubric authorise the agent to do a 5-minute external fetch (X timeline, GitHub README activity, Substack) on borderline candidates, gated to `effective_yc_pass ∈ [2, 3.5]`? Tradeoff: better motivation calibration vs agent runtime per candidate.

13. **Retrospective reranking scope.** Should we rerun v3.2 against the May 6 cold-inbound batch (already labelled by v3.1 + Jay's responses) to check whether v3.2 surfaces anyone v3.1 missed, or newly archives anyone Jay liked? Cheap calibration data; no Jay-time required since labels exist.

---

## 12. File Locations & Source Attribution

### 12.1 Generated this round (May 6 2026 — agent calibration corpus)

| Artifact | Path | Notes |
|---|---|---|
| Minh-Jay DM full export | `~/local/ehoy-data/raw/slack/dm-jay/2026-05-06_full_export_D08KU4L9YKB.json` | 8 MB, 7,335 msgs |
| Minh-Jay DM markdown timeline | `~/local/ehoy-data/processed/slack/dm-jay/minh-jay-timeline-full.md` | 897 KB |
| Per-month splits | `~/local/ehoy-data/processed/slack/dm-jay/by-month/{YYYY-MM}.md` | 15 files |
| Jay character analysis | `~/local/ehoy-data/processed/slack/dm-jay/jay-character-analysis.md` | 9.8k words, 12 H verdicts |
| Pre-registered hypotheses + verdicts | `~/local/ehoy-data/processed/slack/dm-jay/preregistered-hypotheses.md` | |
| Quant stats | `~/local/ehoy-data/processed/slack/dm-jay/quant-stats.md` | |
| Multichannel scrape analysis | `~/local/ehoy-data/processed/slack/HUD-multichannel-jay-recruiter-patterns.md` | 7.5k words, 7 channels + 1 DM, 5,827 msgs |
| Per-channel raw JSON | `~/local/ehoy-data/raw/slack/{slug}/2026-05-06_full_export_*.json` | peter-chat, hud-contrario, rec-codexo, rec-lunapark, rec-paraform, rec-talentpluto, admin-recruiting, dm-nadya |
| Per-channel timelines | `~/local/ehoy-data/processed/slack/{slug}/timeline-full.md` | |

### 12.2 Migrated from peter-bot May 6 (sensitive content)

Originally in `peter-bot/data/hiring-review-2026-05-05/` (HUD-org-private, coworker-visible). Moved to:

| Artifact | Path |
|---|---|
| Admin-recruiting summary | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/admin-recruiting-summary.md` |
| Admin-recruiting raw | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/admin-recruiting-raw.jsonl` |
| Recruiting candidates | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/recruiting-candidates.tsv` (113 rows) |
| Pocket-Jiarui transcript + summary | `~/local/ehoy-data/processed/hud/hiring/2026-05-05/pocket-jiarui-{summary,transcript}.md` |

### 12.3 v3-relevant artifacts (May 6-7 2026)

| Artifact | Path |
|---|---|
| 2026-05-06 cold-inbound triage results | `~/local/ehoy-data/processed/hud/hiring/2026-05-06-triage/triage-results.md` |
| Per-candidate JSON (76 cold inbound + Daksh) | `~/local/ehoy-data/processed/hud/hiring/2026-05-06-triage/per-candidate/` |
| Aggregate raw output | `~/local/ehoy-data/processed/hud/hiring/2026-05-06-triage/all-results.json` |
| Draft Jiarui email | `~/local/ehoy-data/processed/hud/hiring/2026-05-06-triage/draft-email-to-jiarui.md` |

### 12.4 Reference baselines (kept where they are)

| Artifact | Path | Notes |
|---|---|---|
| Mar 5 baseline (Peter analysis) | `peter-bot/prompts/jay-criteria-analysis.md` | OK to keep public; no sensitive content |
| Ashby export | `peter-bot/data/ashby.csv` | 2,300 rows; no incremental sensitivity |
| v1 archive | `ehoy/hive/hud/hiring/criteria-v1-archive.md` | |
| **v2 archive** | `ehoy/hive/hud/hiring/criteria-v2-archive.md` | New 2026-05-07 |

### 12.5 Research framework

| Artifact | Path |
|---|---|
| Chatlog psychoanalysis research | `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-chatlog-personality-inference.md` |
| Delegated-hiring frameworks research | `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-delegated-hiring-frameworks.md` |

---

## 13. Calibration Plan (post-deployment)

### 13.1 Week 1 — initial v3 deployment

- Re-run agent on the 2026-05-06 cold-inbound batch using v3 rubric (control: v2 results in `2026-05-06-triage/`).
- Compare: which v2-archived candidates does v3 surface? Are any new surfaces defensible?
- Process the recruiter-pool ~113 candidates (`recruiting-candidates.tsv`) using v3.
- Surface `surface_to_jiarui` cases to Jiarui with `case_to_make` populated.

### 13.2 Week 2-4 — calibration loop

- Track: surface-rate-per-batch, Jiarui acceptance rate, Jay tag distribution.
- If Jiarui rate >40%: too permissive — tighten threshold (raise YC-pass cutoff).
- If Jay finds gems Jiarui passed on: too strict — loosen.
- If Jay rejects >50% of Jay-direct surfaces: confidence overcalling — recalibrate.
- Update §6 exemplar library with any new Jay-`sg` candidates from the period.

### 13.3 Month 2 — passive test-retest

- Identify candidates Jay tagged in week 1 + re-surface to him in week 8 with masked metadata.
- Measure Jay's self-consistency rate.
- This bounds the agent's possible accuracy ceiling.
- (Per §1.5: this is passive — no extra Jay-time required, derived from corpus.)

### 13.4 Month 3 — ship/descope decision

- If precision >0.7 AND recall >0.85: ship as default filter, expand scope.
- If recall <0.7: rubric is too tight — re-examine which Jay-yeses we missed and add anchors to §6.
- If precision <0.6: rubric is too loose — tighten threshold + re-extract dimension weights.
- If neither converges: descope to "Jiarui-decision-aid" rather than autonomous filter.

---

## 14. Document Version History

| Version | Date | Author | Notes |
|---|---|---|---|
| v1 | 2026-04-21 → 2026-05-06 | Carnie + Peter (Mar 5 baseline) + Minh corrections | Iterative; final v1 in `criteria-v1-archive.md` |
| v2 | 2026-05-06 SGT | Carnie | Agent-optimized restructure: explicit operational frame, 6-dim behavioral anchors, ground-truth dataset, multichannel-derived exemplars, failure-mode warnings, calibration plan. Replaces v1. Archived 2026-05-07 in `criteria-v2-archive.md`. |
| v3 | 2026-05-07 SGT | Carnie | YC-collapsed permissive rubric: 6 dims → 2 (YC-pass + exceptional-ability wildcard); anti-targets demoted from veto to reference; surface threshold lowered (recall-favored); Sumanth + Daksh added to §6 exemplars; network proximity rehabilitated as positive booster. Replaces v2. |
| v3.1 | 2026-05-08 SGT | Carnie | §8.5 added: calendar crossref baked in as standard pre-filter (was ad hoc on 2026-05-06 batch, omitted on 2026-05-07 pre-Feb batch — Oliver Chen + Fenil Faldu had to be excluded retroactively). No rubric or scoring changes. |

*End of document.*
