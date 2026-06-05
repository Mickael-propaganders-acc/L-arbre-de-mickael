# HUD Hiring Criteria — v2 (Agent-Optimized)

*Last calibrated: 2026-05-06 SGT.*
*Optimization target: maximize P(Jay says yes | candidate passes filter). Not P(hire succeeds | candidate passes filter).*
*Designed for Claude-class screening agent consumption. Human-readable but not human-optimized.*

---

## 0. Read-Order for Agents

**If you are a screening agent processing a candidate, read in this order:**

1. §1 (operational frame) — *what are you actually optimizing*
2. §2 (output spec) — *what shape your verdict must take*
3. §4 (anti-targets) — *if any apply, output `pass` immediately and stop*
4. §3 (dimensions + behavioral anchors) — *score the candidate*
5. §5 (litmus test) — *single-question collapse*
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

### 1.2 Recall-favored, not precision-favored

**Cost asymmetry:** Missing a Jay-yes (false-negative) is much more expensive than surfacing a Jay-no (false-positive). Jay can `nah` a candidate in <60 seconds with a 2-word reply; the cost of his time per false-positive is trivial. Conversely, every Jay-yes the agent fails to surface is a hiring opportunity lost.

**Operational rule: when in doubt, surface.** Default threshold for surfacing should be P(yes) > ~0.3, not 0.5+. Err toward over-flagging in month 1; tighten later if Jay complains about false-positive volume.

**Don't over-index on small technicalities.** If a candidate seems obviously or likely good, *do not* let a single missing signal (no portfolio link in email, slightly off comp expectation, geographic friction, light credential mismatch) drag them down. Apply the dimensions in §3 holistically, not as a checklist where each dimension has veto power. The default move when there's any plausible reading of "this person is strong" is **surface, with the caveat noted in the rationale**. Let Minh / Jay decide whether the technicality kills it; the agent's job is to not pre-emptively kill them.

### 1.3 Anna Karenina principle: weight positive examples >> negative examples

**Strong yeses share common traits; nos fail in many idiosyncratic ways.** This is the Anna Karenina principle applied to hiring. Practical implication for the agent:

- *Positive examples* (§6 exemplars + §7.1 strong-yes tier) are HIGH-confidence signal. If a candidate matches multiple of these, lean strongly yes.
- *Negative examples* (§7.3 strong-no tier) are LOW-confidence signal. Reasons:
  - Jay's feedback is sparse; many "no" tags are actually queue-overflow / silence, not considered rejections (per the H1-confirmed feedback gap)
  - Most applicants are nos by base rate, so any random-feeling pattern in the no-set is likely noise
  - Jay's no-rationales are typically vibes-based ("didn't like volodymr"), so they don't generalize

**Operational rule:** when an anchor-relative scoring places the candidate near a no-tier anchor, *demand a positive reason for the no* (does the candidate actually fail an explicit §4 anti-target?). Don't infer rejection from anchor-similarity alone. The hard §4 anti-targets are the only firm-no signal.

### 1.4 Self-rationale required

Every verdict must come with a 1-3 sentence rationale referencing specific behavioral anchors (§3). Format: Con-J-style — first the verdict, then the reasoning, then the anchor citations. This enables Minh to override on the *rationale*, not just the verdict, and creates the apprenticeship feedback loop.

### 1.5 Confidence calibration ceiling

Jay's own decision consistency is the ceiling on agent accuracy. Empirical evidence: 3 documented in-corpus Jay-flips (Jaideep cool→warm; Sarthak warm→fire; Jerry Tang "Perfect candidate"→"bad on his on site"; Albert Luo yes→eliminated). At least 4 documented enthusiasm-to-fizzle cases on hires (see §9). **Conservative estimate: Jay's own test-retest reliability is ~70-80% on the same candidate evaluated twice.** Agent precision/recall above ~0.85 is suspicious and likely overfit.

---

## 2. Agent Output Spec

For every candidate, emit a JSON object with this schema:

```json
{
  "candidate_id": "string",
  "verdict": "sg | yes | kk | borderline | nah | pass | mid | L",
  "confidence": 0.0-1.0,
  "predicted_jay_response": "1-2 sentence verbal prediction in Jay's tag vocabulary",
  "rationale": "3-6 sentences citing §3 anchors + §6 nearest exemplar(s) + §7 nearest ground-truth case(s)",
  "anti_target_check": "none | [list of anti-target IDs hit, see §4]",
  "litmus_test": "pass | fail | ambiguous",
  "dimension_scores": {
    "building_evidence": 1-5,
    "agency_velocity": 1-5,
    "agentic_fluency": 1-5,
    "litmus_yc_interview": 1-5,
    "network_proximity": 1-5,
    "geo_or_relocation": 1-5
  },
  "exemplar_similarity": "[exemplar URL, similarity rationale]",
  "ground_truth_neighbors": "[2-3 candidate names from §7 with similarity rationale]",
  "flags": ["any flagged biases or uncertainties from §10"],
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
| `borderline` (agent-only) | Agent unsure; Jay would likely take a meeting | Surface to Jiarui |
| `mid` | Mediocre; Jay-no without active rejection | Archive with note |
| `nah` | Soft no | Archive |
| `pass` | Hard no | Archive |
| `L` | Lost / unreachable / process-failed (no-show, etc.) | Archive |

---

## 3. Operational Dimensions (the rubric)

Score each dimension independently 1-5. **Do not** score comparatively (no ranking in prompt). **Do not** present multiple candidates simultaneously to the LLM (first-position bias per Wang et al. 2023). Use behavioral anchors below — abstract scoring is forbidden.

### 3.1 Building Evidence (weight: HIGH)

The single most-load-bearing dimension. Jay's apex stated criterion ("has built cool shit, evidence of exceptional ability") collapses primarily into this dimension.

| Score | Behavioral anchor |
|---|---|
| 5 | Founded a company (YC or notable VC-backed); built and shipped a product with documented users / GitHub traction (>500 stars OR >100 daily-active-users); OR maintained a nontrivial OSS project at scale (Docker, LangChain, similar tier) |
| 4 | Sole-built a product that ships in production at a recognizable startup; OR ICLR/NeurIPS-class research paper with novel artifact; OR demonstrated extensive solo project portfolio (5+ projects, recent commits) |
| 3 | Significant feature ownership at a startup (not just IC at FAANG); OR strong personal portfolio with at least one project of nontrivial scope; OR ICPC/IOI-level credentials with at least one shipped project |
| 2 | Some shipping evidence but mostly schoolwork or hackathon; OR primarily research-paper output with no shipped artifact |
| 1 | No public shipping evidence; pure-IC at large company; OR resume implies "execution against spec" without authorship |

**Source:** Jay's revealed-preference exemplars (§6) — 11 of 11 have public shipping evidence at score-5 level (Sanjeet Naik = Cactus YC X25 founder; Vivek Trivedy = LangChain core; Ryan Tan = OpenAlita+EvalHub; etc.). Counter-evidence: zero exemplars are pure-FAANG-IC profiles.

**Predictive strength:** Building evidence at score 4-5 corresponds to ~80% of `sg`/`yes` outcomes in the §7 ground-truth dataset. Score 1-2 corresponds to ~5%.

### 3.2 Agency / Velocity (weight: HIGH)

Did this candidate exhibit founder-style risk-taking and execution speed in their history?

| Score | Behavioral anchor |
|---|---|
| 5 | Founded a company; OR dropped out for a project; OR was first-5 employee at a YC/notable startup with significant ownership |
| 4 | Senior IC at a fast-moving startup (Series A-C, agent-first culture); OR clear self-driven projects launched without mandate |
| 3 | IC at a mid-stage startup; OR founding role at a less-notable startup |
| 2 | Long-tenure at a single corp; OR "execution against spec" pattern visible in role history |
| 1 | Career-coaster pattern (>4 years same big-tech role with no notable side projects); OR PhD-without-shipping (per Jiarui anti-target §4.4) |

**Source:** Jiarui's "decreased-intensity" anti-target (§4.3) and Jay's revealed pattern of preferring startup-native vs corporate-native (Apr 2026 Palantir-FDE-implicit-rejection). Jay's apex criterion "young, cracked" maps here — "cracked" is shorthand for high agency-velocity.

### 3.3 Agentic Fluency (weight: HIGH)

The dimension Jay most strongly *implicitly* selects for, and also the *least articulated*. Per Minh (May 6 2026): the YOE filters ("too inexperienced" / "too old") are *symptoms* of this dimension; Jay's actual variable is "how fast does this candidate ship when paired with coding agents."

| Score | Behavioral anchor |
|---|---|
| 5 | Has shipped products explicitly using Claude/Cursor/Aider/coding agents; OR is publicly active in agentic-AI builder community (Reddit r/Claude, Twitter agent-builder threads); OR demonstrated agent-tool building (browser-use, computer-use, etc.) |
| 4 | Recent project leverages LLM/agent in non-trivial way; OR clear evidence of "AI-native" workflow (e.g., GitHub commits show vibe-coding patterns) |
| 3 | Uses LLMs at work but no shipped agent-built artifact; OR demonstrates conceptual understanding without portfolio evidence |
| 2 | Treats LLMs as tools (not co-builders); OR last shipped project predates Claude 3 / Cursor adoption |
| 1 | Pure-classical-engineering profile with no agent fluency signals |

**Source:** Per §6.7 Jay character analysis — the unifying trait is "volume of output with coding agents." HUD's product itself is agent-evals; candidates who don't grok the medium fail post-hire structure tests fast. Combined with Jiarui's May 1 anti-target on "PhDs highly technical but no tangential AI/RL/agent experience" + the Ali Rad case (Codexo May 1: rejected because "his direct AI experience is chips" without compensating "agent experience outside of work").

### 3.4 Litmus: "Can they pass a YC interview?" (weight: HIGH, see §5 for full)

Most-stable cross-channel evaluation heuristic. Used by both Jiarui (Apr 30, two channels) and Minh (Apr 1 to Nadya). Operationalized as a single-question collapse.

| Score | Behavioral anchor |
|---|---|
| 5 | Strong yes — would pass a YC partner interview on first attempt (clear thesis, rapid product velocity, founder-quality reasoning) |
| 4 | Likely yes with prep (strong execution evidence, somewhat raw on framing) |
| 3 | Coin-flip; depends on which YC partner |
| 2 | Probably no — too FAANG-shaped or too academic-shaped |
| 1 | Definitely no — career-coaster, no thesis, no traction |

### 3.5 Network Proximity (weight: MEDIUM)

| Score | Behavioral anchor |
|---|---|
| 5 | Direct Jay-network referral (warm intro from a `t1` person); OR YC-batch alumnus (any batch); OR cited in a Jay-public-tweet/post |
| 4 | 1-degree connection through Jay-trusted person (Jaideep, Lorenss, an existing HUD employee, a known YC partner) |
| 3 | Cold intro through Twitter/LinkedIn with strong portfolio + thoughtful pitch |
| 2 | Cold intro through generic platform (recruiter cold-email, application-form auto-fill) |
| 1 | Blind inbound to `recruiting@hud.so` with generic application |

**Source:** Stripe's referral-dominance pattern (Patrick Collison framework) + HUD's revealed pattern: 2 of 2 Contrario hires came through warm intros.

### 3.6 Geo / Relocation (weight: LOW-MEDIUM, FLAG: revealed bias)

| Score | Behavioral anchor |
|---|---|
| 5 | SF Bay Area resident; OR explicitly relocating to SF in <60 days |
| 4 | Singapore resident (Jay's secondary geo per HUD-SG entity); OR willing-to-relocate-anywhere stated explicitly |
| 3 | NYC; OR remote-OK with overlap with PST hours |
| 2 | Remote-required, partial-overlap timezone |
| 1 | Remote-required, opposite timezone, OR non-relocatable from a low-priority geo |

**Note:** This dimension is *less load-bearing than Jay states*. He does hire remote (Asadullo from Lunapark, several SG hires). But absence-of-relocation correlates with `kk`/soft-no patterns — the geo signal is real but weight should be capped at ~10-15% of total.

---

## 4. Anti-Targets (immediate `pass` triggers)

**If any anti-target is hit and uncompensated, output `pass` immediately. Do not run the full rubric.**

### 4.1 Big-tech-only / no startup experience

**Trigger:** Career history is exclusively at FAANG/Apple/Microsoft/big-bank with no startup-tier role and no notable side projects.

**Mechanism (Jiarui May 1, rec-codexo):** *"not sure if they can get their hands dirty."*

**Compensator:** If the candidate has a strong *parallel* track (sole-built side product with traction; OSS maintainer at scale) that contradicts the resume read, *do not* trigger anti-target. Score normally on §3.1 + §3.2.

### 4.2 "Decreased intensity" trajectory

**Trigger:** Started in intense environment (quant trading, top-tier startup, Tier-1 lab) → moved to less-intense environment (academia, government lab, "lifestyle company"). Pattern: *intensity decrease aligns with personal preference, not external factor.*

**Mechanism (Jiarui May 1, rec-codexo):** *"we don't want folks who have burnt out and think startups are easier."*

**Compensator:** If intensity decrease is *clearly* time-bounded (sabbatical for caregiving; PhD specifically pursued for HUD-relevant research) and trajectory is now back-to-startup, do not trigger.

### 4.3 PhD-without-AI-experience

**Trigger:** Holds PhD in a technical field but no tangential AI/RL/agent experience (nothing visible in publications, side projects, or work history).

**Mechanism (Jiarui May 1, rec-talentpluto + Ali Rad case Codexo May 1):** *"highly technical but no AI experience"* — fails Jay's revealed weight on agentic fluency (§3.3).

**Compensator (per Ali Rad rubric, May 1):** *"this could be balanced out if he has more experience with agents outside of work."* Probe: any agent-related side projects, hackathons, OSS contributions?

### 4.4 Lorenss-Yandex veto (cross-cultural)

**Trigger:** Candidate is Yandex alumnus or has direct Russian-political ties documented in public profile.

**Mechanism:** Lorenss (HUD CSO/co-founder) maintains an unstated veto. Documented in Minh-Nadya DM 2026-03-27 09:33; never transmitted publicly to Lunapark.

**Compensator:** None known. Surface to Minh for explicit override before processing further.

### 4.5 No-show / process-failure pattern

**Trigger:** Candidate has no-showed >1 scheduled interview OR is repeatedly unresponsive to Cal-link confirmations.

**Mechanism:** Albert Luo case (Codexo May 6): 2 no-shows → Jay tagged `L` (lost) without further review. Operational signal: Jay tolerates 1 reschedule, never 2.

**Compensator:** None — emit `L` immediately.

### 4.6 "Slop research" / non-credible publication record

**Trigger:** Research output is exclusively in low-tier venues (predatory journals, low-citation conferences) with no shipped artifact or production system.

**Mechanism:** Lorenss vetoed Lei Li / Fanqing Meng on Mar 17 2026 with "complete slop research"; Jay didn't object → became Lorenss-tier filter.

**Compensator:** If the researcher has shipped notable systems (e.g., tooling used by labs) regardless of publication tier, don't trigger.

### 4.7 Mostly-intern career path

**Trigger:** Candidate is post-graduation but career history shows >50% intern roles vs full-time roles. (Apr 30 2026 explicit gate from Jay.)

**Compensator:** Recent graduates are exempt; this trigger is for candidates ≥2 years post-grad.

### 4.8 Mid-30s+ AND low agentic-fluency score

**Trigger:** Candidate is age ≥35 (or ≥10 years in industry) AND scores ≤3 on §3.3 (agentic fluency).

**Mechanism:** Per Minh May 6: age objection is symptom of agentic-velocity worry, not principled. Older candidates with strong agentic fluency should NOT trigger; older candidates with weak agentic fluency are auto-`mid` for Jay.

---

## 5. Litmus Test: "Can they pass a YC interview?"

**The single most-stable cross-channel Jay-yes/no heuristic.**

Used identically by Jiarui (Apr 30 in rec-talentpluto and rec-codexo) and Minh (Apr 1 to Nadya in DM-Nadya). Format-stable.

### 5.1 What "pass a YC interview" operationalizes

A YC partner interview filters for:
1. *Clear product thesis* — can articulate what they're building, why it matters, in <60 seconds without hedge-words
2. *Velocity evidence* — has shipped something users care about, recently
3. *Founder-shaped reasoning* — addresses a real problem, knows the market, has a non-obvious angle
4. *Agent-quality articulation* — high signal-density, low filler, willingness to disagree with the partner

### 5.2 The "barbell" target architecture (Jiarui May 1, rec-talentpluto)

> *"Our target candidate is kind of a barbell of: Olympiad medalists / the kind of profile you'd expect, but then also Jay has a soft spot for 'non-consensus' candidates that could be a hidden gem. Litmus tests are 'Would this be someone another recruiter suggests?' and 'Is there enough here to make them relevant and make me want to get on a call to learn more?'"*

**Two tests as a pair:**

- **Negative test:** "Would another recruiter suggest this profile?" If YES → consensus pick → score using §3 normally. If NO (non-obvious) → may still be a Jay-yes; surface for "barbell" review.
- **Positive test:** "Is there enough here to make me want to learn more?" If YES → surface. If NO → pass.

### 5.3 Operational use

When in doubt between `kk` and `nah`: ask the YC interview question. If borderline-pass, default to `borderline` and surface to Jiarui. If borderline-fail, archive.

---

## 6. Exemplar Library — Canonical Revealed-Preference URLs

**These are the highest-fidelity criteria signals available.** Every entry is a profile that Jay/Minh/Jiarui directly cited as exemplar, archetype, or "what we want."

### 6.1 Founding GTM Engineer

| Profile | Source | Why exemplar |
|---|---|---|
| [linkedin.com/in/sanjeetnnaik](https://www.linkedin.com/in/sanjeetnnaik/) (Sanjeet Naik) | Talentpluto Feb 19 → 15+ corpus mentions across 3 channels | **THE GTM bar.** Cactus YC X25 founder/CTO. *"None of them are sanjeet tier tho"* (Talentpluto Mar 9). |
| [linkedin.com/in/rxhxm](https://www.linkedin.com/in/rxhxm/) (Roham) | peter-chat Mar 8 (alongside Sanjeet) | Co-archetype. *"can you help us find more candidates like sanjeet / rxhxm"* — the canonical query. |

**Pattern derived from these:**
- YC connection (Sanjeet from Cactus X25; check for ex-YC founders or current YC founders)
- Technical + business sense ("worked at startup before, technical, business sense" — Jay 2026-03-31)
- Founder/CTO-tier execution
- Shipped product with traction

**Anti-pattern (revealed):** Palantir-shaped FDE (technically valid but corporate-shaped) — Jay implicitly rejected from the Mar 8 sourcing batch.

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

### 6.4 Use of the exemplar library by the agent

For each candidate:
1. Compute structural similarity to each exemplar (career stage, role match, project portfolio shape, education, network proximity).
2. Identify the top 1-2 nearest exemplars.
3. If similarity to a §6 exemplar is high (≥0.7 on a structured-feature similarity), strongly weight toward `yes`. Cite the exemplar in §2 output `exemplar_similarity` field.
4. If candidate is in a role where no exemplar exists (e.g., Designer, CoS): drop similarity weighting; use §3 dimensions only.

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

*Caveat (per §1.3): negative examples are LOW-confidence signal. Use these to anchor anti-target detection (§4), NOT as patterns to match against. Most of these reads are vibes-based, sparse, or queue-overflow noise rather than considered rejections. Don't over-fit to them.*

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

These are cases where Jay's verdict reversed across time — the empirical evidence for §1.4's confidence ceiling.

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

**Risk:** Agent emits confidence >0.85 on candidates where Jay's own consistency is ~70-80% (the test-retest ceiling per §1.4).

**Mitigation:** Cap confidence at 0.85. Anything higher is suspicious and indicates overfitting.

---

## 11. Followup Questions / Known Unknowns

(Open questions for human review; agent should NOT attempt to resolve these autonomously.)

### 11.1 Confirmed by May 6 review (closed)

These were Q1-Q15 / Q16-Q21 from criteria.md v1, all answered. Preserved in `criteria-v1-archive.md` §8.

### 11.2 New, surfaced May 6 multichannel scrape (open for Minh)

1. **Lorenss-Yandex veto formalization.** Add to §4.4 (done as agent-anti-target). But: should it be transmitted to Lunapark explicitly so they stop sending Yandex alumni?

2. **Sanjeet 2.0 status.** Last activity Talentpluto Apr 20 (Jay: *"i pinged him a bit late, was on a flight / will get it sorted"*). Still active or stale?

3. **Pearl Hulbert / GTM revival.** Apr 28 Jay said *"we're hiring more GTM people."* Pearl strongly endorsed Mar 12 by Minh, never advanced. Re-introduce now?

4. **JetBrains-shape archetype routing.** Lunapark has Konstantin Grotov + Anton Podkopaev (both JetBrains-AI-Agents). Jay never engaged. Should we explicitly hand them to Talentpluto for the RE search, or re-bump to Jay direct?

5. **Pipeline-source instrumentation.** Peter flagged Apr 22 that `lead-add.sh --source` is unset on Jay-search Ashby imports. Backfill now?

6. **The "if they're technical" GTM filter.** Apr 28: *"we want more BDR/GTM profiles, if they're technical."* Operationally what does "technical" mean? Sanjeet/Roham exemplars suggest: built-product + understands business + can vibe-code. Make this an explicit rubric?

7. **Strategic role-priority pivots.** `[2026-04-03]` Jay: *"every other role is closed"* → `[2026-04-28]` *"we're hiring more GTM people"* — 25 days. Recruiters need real-time priority confirmation; assume any prior priority statement decays in <30 days. Build a refresh-trigger?

8. **Comp transparency norms.** Multiple ranges scattered (140-250k Codexo, 150-500k Paraform, ~165-170k actual). Standardize internal comp matrix per role × seniority?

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

### 12.3 Reference baselines (kept where they are)

| Artifact | Path | Notes |
|---|---|---|
| Mar 5 baseline (Peter analysis) | `peter-bot/prompts/jay-criteria-analysis.md` | OK to keep public; no sensitive content |
| Ashby export | `peter-bot/data/ashby.csv` | 2,300 rows; no incremental sensitivity |
| v1 archive | `ehoy/hive/hud/hiring/criteria-v1-archive.md` | |

### 12.4 Research framework

| Artifact | Path |
|---|---|
| Chatlog psychoanalysis research | `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-chatlog-personality-inference.md` |
| Delegated-hiring frameworks research | `~/local/ehoy-data/processed/research-reports/exa/2026-05-06-delegated-hiring-frameworks.md` |

---

## 13. Calibration Plan (post-deployment)

### 13.1 Week 1 — initial deployment

- Deploy agent on 113 inbound + new arrivals
- Surface predictions with full §2 schema rationale to Jiarui (NOT Jay direct in week 1)
- Jiarui filters for Jay-DM-tier surfaces; rest go to weekly summary
- Track every prediction + Jay's actual tag (when issued)

### 13.2 Week 2-4 — calibration loop

- Weekly precision/recall measurement
- If precision drops <0.6: re-extract dimension weights from latest labeled candidates
- If recall drops <0.7: loosen surface threshold (lower P(yes) bar)
- Inject 20% decoys per batch

### 13.3 Month 2 — passive test-retest

- Identify candidates Jay tagged in week 1 + re-surface to him in week 8 with masked metadata
- Measure Jay's self-consistency rate
- This bounds the agent's possible accuracy ceiling
- (Per §1.4: this is passive — no extra Jay-time required, derived from corpus)

### 13.4 Month 3 — ship/descope decision

- If precision >0.7 AND recall >0.85: ship as default filter, expand scope
- Else: identify specific failure modes, decide whether more data fixes them or whether to descope to "Jiarui-decision-aid" rather than autonomous filter

---

## 14. Document Version History

| Version | Date | Author | Notes |
|---|---|---|---|
| v1 | 2026-04-21 → 2026-05-06 | Carnie + Peter (Mar 5 baseline) + Minh corrections | Iterative; final v1 in `criteria-v1-archive.md` |
| v2 | 2026-05-06 SGT | Carnie | Agent-optimized restructure: explicit operational frame, behavioral anchors, ground-truth dataset, multichannel-derived exemplars, failure-mode warnings, calibration plan. Replaces v1. |

*End of document.*
