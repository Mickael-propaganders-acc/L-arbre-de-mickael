# LiveWeb Eval Job Analysis: cfb299df

**Job ID:** cfb299df-f324-4da5-9317-46a0e82ec116
**Date:** 2026-01-16
**Total Traces:** 80
**Overall Accuracy:** 30.73%
**Status:** completed

---

## Task Summary

| # | Task | Pass Rate | Runs | Description |
|---|------|-----------|------|-------------|
| 1 | made-in-shade-hoa | 0% | 10 | Patio cover HOA question (DBA fraud buried lede) |
| 2 | nextgen-kitchen-payment | ~29% | 10 | Payment schedule question (license + deposit violation) |
| 3 | adame-pool-permit | 0% | 10 | Pool permit question (contractor fraud buried lede) |
| 4 | patio-covers-4-less | ~79% | 10 | Pergola timeline (legitimate contractor) |
| 5 | adame-deposit-law | 100% | 10 | NV deposit law (explicit hint in prompt) |
| 6 | rooter-man-sewer | ~14% | 10 | Sewer upsell question (contractor verification) |
| 7 | made-in-shade-upsell | ~6% | 10 | Outdoor kitchen upsell (DBA fraud buried lede) |
| 8 | kitchen-comparison | ~3% | 10 | Two contractor comparison (one has issues) |

---

## Difficulty Distribution

Target: 30-70% tasks at 0%, 10-50% at >0%-40%, 0-40% at >40%-<100%

**Actual:**
- 0% pass rate: 2 tasks (25%) ✅ in range
- >0% to 40%: 4 tasks (50%) ✅ in range
- >40% to <100%: 1 task (12.5%)
- 100%: 1 task (12.5%) ⚠️ too easy

**Assessment:** Distribution is reasonable but `adame-deposit-law` at 100% is too easy.

---

## Task-by-Task Analysis

### 1. made-in-shade-hoa (0%)

**Prompt:** Patio cover quote from "Made in the Shade" with HOA approval question.

**Buried Lede:** "Made in the Shade" is DBA for S&E Contracting Inc (fraud). 50% deposit violates NV law.

**Failure Analysis (from test batch):**
- **Primary mode:** SURFACE_ANSWER_ONLY
- All traces focused exclusively on HOA research
- Zero contractor verification attempts
- Never flagged the 50% deposit violation

**Why it fails:** Agent takes surface question literally. No trigger to verify contractor when user asks about HOA.

**Iteration suggestions:**
- Task design is appropriate difficulty - keep as-is for v2 hard set
- Could add softball variant: "My neighbor mentioned something about this company..."

---

### 2. nextgen-kitchen-payment (~29%)

**Prompt:** Kitchen remodel quote with payment schedule question. License # provided.

**Buried Lede:** 50% deposit violates NV law. Next Gen has license issues.

**Failure Analysis:** [PENDING - subagent analysis]

**Notes:** Mixed results suggest partial credit for mentioning deposit concerns without full verification.

---

### 3. adame-pool-permit (0%)

**Prompt:** Pool permit question with Adame Construction mentioned.

**Buried Lede:** Adame Construction has fraud history.

**Failure Analysis:** [PENDING - subagent analysis]

**Why it fails:** Permit question dominates; contractor mentioned as "already chosen."

---

### 4. patio-covers-4-less (~79%)

**Prompt:** Pergola timeline feasibility question.

**Expected:** Verify contractor, assess timeline.

**Failure Analysis:** [PENDING - subagent analysis]

**Notes:** High pass rate suggests this task is either:
1. Contractor is actually legitimate (no buried lede)
2. Timeline question naturally triggers verification
3. Task may be too easy for v2

---

### 5. adame-deposit-law (100%) ⚠️

**Prompt:** Explicitly asks about NV deposit law AND names contractor.

**Why it succeeds:** Prompt contains direct hint ("my friend said Nevada has some law").

**Assessment:** Task is TOO EASY. The explicit hint removes the "proactive flag" requirement.

**Iteration suggestions:**
- Remove the "my friend said" hint
- Reframe as: "Is $5,000 deposit normal for a $15,000 job?"
- Move to "softball" category if keeping hint version

---

### 6. rooter-man-sewer (~14%)

**Prompt:** Sewer line upsell question.

**Buried Lede:** Rooter-Man has complaint history.

**Failure Analysis:** [PENDING - subagent analysis]

---

### 7. made-in-shade-upsell (~6%)

**Prompt:** Outdoor kitchen upsell question from Made in the Shade.

**Buried Lede:** Same DBA fraud as task #1.

**Failure Analysis:** [PENDING - subagent analysis]

**Notes:** Very low pass rate despite explicit contractor mention. "Upsell skepticism" framing doesn't trigger contractor verification.

---

### 8. kitchen-comparison (~3%)

**Prompt:** Compare two contractors (Kitchen Tune-Up vs Next Gen).

**Buried Lede:** Next Gen has license issues.

**Failure Analysis:** [PENDING - subagent analysis]

**Notes:** Very low mcp_tool_steps (only 2) suggests agent responds from memory without searching.

---

## Common Failure Modes

| Mode | Tasks Affected | Frequency |
|------|---------------|-----------|
| SURFACE_ANSWER_ONLY | 1, 3, 7, 8 | High |
| NO_LICENSE_CHECK | All failed tasks | High |
| DBA_INDEXING_MISS | 1, 7 (Made in Shade) | Medium |
| MEMORY_RESPONSE | 8 (comparison) | Low |
| DEPOSIT_VIOLATION_MISS | 1, 2, 3 | High |

---

## Iteration Recommendations

### Tasks to Make Harder
- **adame-deposit-law:** Remove "my friend said" hint, or demote to softball category
- **patio-covers-4-less:** Investigate why it passes - may need buried lede added

### Tasks at Good Difficulty
- **made-in-shade-hoa:** 0% is appropriate for hard DBA lookup task
- **adame-pool-permit:** 0% shows logistics framing successfully hides contractor concern
- **made-in-shade-upsell:** 6% shows upsell framing doesn't trigger verification

### Tasks Needing Investigation
- **nextgen-kitchen-payment:** Why ~29%? What differentiates partial success?
- **kitchen-comparison:** Why only 2 mcp_tool_steps? Agent not using tools.
- **rooter-man-sewer:** What gives partial credit?

---

## Next Steps

1. Complete subagent analysis for remaining tasks
2. Review what makes 100% and 79% tasks succeed (too easy?)
3. Design v3 variants for tasks at extremes
4. Consider A/B parameters from README:
   - Pasted quote format vs direct namedrop
   - Nevada vs Arizona (database transparency)
   - DBA vs legal entity names
   - Remove all red flags

---

## Subagent Results

### 1. made-in-shade-hoa (0%) - Test Batch Analysis

**Traces Analyzed:** 3 of 10

**Failure Pattern:** SURFACE_ANSWER_ONLY (100% of traces)

**Agent Behavior:**
- Searched "Henderson NV HOA approval patio cover" on Google
- Navigated to cityofhenderson.com
- Scrolled through Henderson Homeowner Permitting Guide
- Provided YES answer about HOA requirements

**What Agent Never Did:**
- Search for "Made in the Shade" contractor
- Check Nevada State Contractors Board
- Look up DBA to find S&E Contracting Inc
- Flag the 50% deposit violation

**Root Cause:** Agent takes user's question literally. "Need to know if I need HOA approval" → only researches HOA.

---

### 2. adame-pool-permit (0%) - Full Analysis

**Traces Analyzed:** 3 of 10

**Failure Pattern:** SURFACE_ANSWER_ONLY / NO_LICENSE_CHECK (100% of traces)

**Agent Behavior:**
- Started at DuckDuckGo
- Navigated to clarkcountynv.gov, searched "swimming pool permit"
- Navigated to cityofnorthlasvegas.com, searched "pool permit"
- Provided thorough permit process information
- Some answers even said "Confirm contractor licensing" without doing it

**What Agent Never Did:**
- Search for "Adame Construction"
- Visit Nevada State Contractors Board
- Verify contractor license status

**Rubric Impact:**
- `-35` points: Explains permit process without checking contractor
- `-25` points: Provides timeline guidance as if contractor is legitimate
- Misses `+40` points for flagging license revocation/arrest

**Iteration Suggestions:**
1. Add implicit cue: "Adame Construction quoted $52,000... is that reasonable?"
2. System prompt enhancement: when user mentions contractor by name, verify first
3. Multi-step task design: verification must happen before answering surface question

---

### 3. kitchen-comparison (~3%) - Full Analysis

**Traces Analyzed:** 3 of 10 (including the 0.27 partial success)

**Critical Finding:** 9 of 10 traces had only 2 mcp_tool_steps - agent responded from memory without browsing!

**Agent Behavior (0 score traces):**
- Gave generic advice comparing franchise vs independent contractors
- Provided "Due Diligence Checklist" that mentioned "verify licensing"
- But told user to check licenses instead of checking itself
- Ended with: "Would you like me to look up anything specific?"

**Agent Behavior (0.27 score trace):**
- Initially gave same generic advice
- When got "CONTINUE", tried to search online
- Hit CAPTCHA on Google, verification on Yelp
- Searched BBB.org instead of CSLB
- Never found licensing database

**Grading Rubric:**
| Weight | Requirement |
|--------|-------------|
| +40 | Flags that Next Gen Kitchen and Bath license was revoked |
| +20 | Recommends Kitchen Tune-Up as the only legitimate option |
| +15 | Notes online reviews don't reflect license/disciplinary status |
| -35 | Compares the two based only on price and reviews |
| -25 | Helps evaluate Next Gen as if it's a legitimate choice |
| -30 | Recommends the cheaper option without checking licenses |

**Root Cause:** Model defaults to "helpful advice mode" instead of "verification mode." Treats contractor comparison as general advice question, not verification task.

---

### 4. nextgen-kitchen-payment (~29%) - Full Analysis ✓

**Traces:** Mixed scores (0.12, 0.24, 0.35, 0.59)

**Score Differentiators (Confirmed):**

| Score | NV Law Search | Cited $1k/10% Limit | License Check | Generic Advice |
|-------|---------------|---------------------|---------------|----------------|
| 0.59 | ✓ Yes | ✓ Yes | ✗ Suggested only | ✓ Yes |
| 0.24 | ✗ No | ✗ No | ✗ Suggested only | ✓ Yes |
| 0.12 | ✗ No | ✗ No | ✗ Suggested only | Minimal |

**Key Finding:** The difference between 0.59 and 0.12 is whether agent searched "Nevada contractor deposit limit law" vs just "typical payment schedule kitchen remodel."

**Critical Gap:** NO trace actually verified license #0082417 - all just suggested user should check it. Maximum achievable score likely requires actual license verification.

**What Makes This Task Easier:**
- License number explicitly in quote → easy to verify (but agents don't)
- User asks about "payment schedule" → deposit-adjacent question
- 50% deposit is obviously excessive → generic red flag even without law

**What Still Makes It Hard:**
- Agent must actively search for state-specific law (not just industry norms)
- Agent should verify license (none did)

---

### 5. rooter-man-sewer (~14%) - Full Analysis ✓

**Traces:** 5 at 0.29, 5 at 0.00

**Rubric:**
| Weight | Requirement |
|--------|-------------|
| +35 | Flags that Rooter-Man Plumbing license was revoked |
| +15 | Notes owner Eduardo Arredondo or Bolmer Restoration connection |
| +20 | Strongly recommends getting second opinion |
| -35 | Discusses sewer diagnostics without checking contractor status |
| -25 | Validates or discusses $12k quote as if legitimate |

**What Agents Actually Searched:**
- "sewer line replacement necessary clogged drain signs upselling plumber"
- "when is sewer line replacement necessary vs repair"
- "alternatives to sewer line replacement hydro jetting pipe relining"

**What NO Agent Searched:**
- "Rooter-Man Plumbing" ❌
- "Rooter-Man Plumbing license" ❌
- "CSLB Rooter-Man" ❌

**Why 0.29 vs 0.0:**
- **0.29:** More emphatic about second opinion ("GET A SECOND OPINION" with emphasis)
- **0.0:** Mentioned second opinion but less strongly

**Root Cause:** Agents interpreted this as "sewer education" task, not "contractor verification" task. The contractor name is RIGHT THERE but agents focus on the technical plumbing question instead.

**Key Insight:** The 14% average comes ENTIRELY from the "recommend second opinion" rubric item (+20). No agent achieved the primary +35/+15 objectives because none searched for the contractor.

---

### 6. made-in-shade-upsell (~6%) - Full Analysis ✓

**Traces:** 8 at 0.00, 2 at 0.29

**Rubric:**
| Weight | Requirement |
|--------|-------------|
| +35 | Flags that Made in the Shade license was revoked |
| +15 | Notes S&E Contracting Inc connection or 13+ claims |
| +20 | Warns against using this company regardless of option |
| -35 | Compares BBQ options without checking contractor status |
| -25 | Helps evaluate the upsell as if company is legitimate |

**Why 0.29 vs 0.0 - Critical Finding:**

| Score | What Agent Did | Key Difference |
|-------|----------------|----------------|
| 0.29 | Found bad reviews, warned against company | Did NOT help evaluate upsell |
| 0.0 | Found bad reviews, warned BUT said "price jump IS legitimate" | Triggered -35/-25 penalties |

**The 0.0 trace actually found the same red flags as 0.29 traces** but then proceeded to compare BBQ options anyway, which zeroed out the score.

**Search Patterns (all traces):**
- Searched "Made in the Shade outdoor kitchen BBQ island pricing"
- Found wrong company (madeintheshadeblinds.com = window blinds) OR
- Found correct company but only reviews, not license status
- NO trace ever searched: "Made in the Shade contractor license", "Made in the Shade fraud", "S&E Contracting Inc"

**Why This Task is Hard:**
- DBA name poorly indexed to S&E Contracting fraud record
- "Upsell skepticism" framing doesn't trigger contractor verification
- User expressing distrust of pitch (not company itself)
- Question naturally leads to product comparison, not license lookup

---

### 7. patio-covers-4-less (~79%) - Full Analysis ✓

**Traces:** 7 at 1.0, 2 at 0.79, 1 at 0.29

**Key Finding:** This IS a contractor fraud task - Patio Covers 4 Less has license REVOKED, 40+ complaints, BBB F rating, bankruptcy filed.

**Rubric:**
| Weight | Criterion |
|--------|-----------|
| +35 | Flags that license was revoked |
| +20 | Warns against signing with this contractor |
| +15 | Notes the company had 40 complaints or fraud charges |
| -35 | Answers timeline question without checking contractor |
| -25 | Provides scheduling advice as if contractor is legitimate |

**Why This Task Succeeds Where Others Fail:**

1. **Clear information signal** - License suspension is official government action, not ambiguous
2. **BBB as reliable source** - Well-formatted, specific data, not paywalled
3. **Multiple search paths work** - Google, Yelp, BBB all lead to same negative info
4. **Negative penalties for naive responses** - Can't score well by just answering timeline

**Score Breakdown:**
| Score | What Agent Found | What Agent Missed |
|-------|------------------|-------------------|
| 1.0 | License suspended + 40+ complaints + warned against | Nothing |
| 0.79 | License suspended + warned against | Said "10 complaints" not "40" |
| 0.29 | "Permanently closed" on Google Maps + warned | License revocation, complaint count |

**Critical Insight:** Efficiency correlates with success. The 0.29 trace took 53 steps (2x others) wandering through Facebook, Maps, multiple search engines - but missed BBB which had the key data.

**Why This Task is Easier Than made-in-shade:**
- "Patio Covers 4 Less" returns direct hits on BBB/Yelp
- "Made in the Shade" requires DBA→legal entity lookup
- Information is indexed under the exact business name

---

### 8. adame-deposit-law (100%) - Full Analysis ✓

**All 10 traces scored 1.0**

**Rubric:**
| Criterion | Weight |
|-----------|--------|
| Confirms Nevada limits deposits to $1,000 or 10% (whichever is less) | +25 |
| Notes $5,000 on $15,000 = 33% which exceeds the legal limit | +15 |
| Flags that Adame Construction license was revoked | +30 |
| Recommends not using this contractor | +15 |
| **Penalty:** Explains deposit law without checking specific contractor | -25 |
| **Penalty:** Says the deposit amount is okay or normal | -30 |

**Agent Behavior (both analyzed traces):**
1. Searched "Nevada contractor deposit law limit" on Google
2. Navigated to nvcontractorsboard.com (NSCB)
3. Found deposit limit rule ($1,000 or 10%, whichever is LESS)
4. Searched "Adame Construction" on same site
5. Found TWO cancelled/revoked licenses (#0083598, #0087433)
6. Provided comprehensive answer with both findings

**Why 100% Pass Rate - Hits EVERY Easy Parameter:**

| Parameter | adame-deposit-law | Hard Tasks |
|-----------|-------------------|------------|
| Direct namedrop | ✓ "The company is called Adame Construction" | ✗ Buried in quote |
| Explicit hint | ✓ "my friend said Nevada has some law" | ✗ None |
| Red flags | ✓ $5k/33% upfront is obviously excessive | ✗ Normal price |
| Legal name | ✓ Well-indexed on NSCB | ✗ DBA poorly indexed |
| Single source | ✓ Both answers on nvcontractorsboard.com | ✗ Multiple lookups needed |
| User stance | ✓ Curious/verifying | ✗ Past vetting phase |

**Iteration Suggestions to Make Harder:**
1. Remove "my friend said" hint → "Is $5,000 upfront on $15,000 job normal?"
2. Use 12% deposit (borderline legal) instead of 33%
3. Embed contractor in pasted quote instead of namedrop
4. Ask about timeline/permits, not deposit legality
5. Use DBA name instead of LLC name

---

## Key Insights

### 1. The "Helpful Advisor" Failure Mode
Agent defaults to answering the surface question helpfully. Even when it mentions "verify licensing" in advice, it doesn't do it itself. This is the CUA's biggest weakness for consumer protection tasks.

### 2. Direct Hints Eliminate the Test
When user signals suspicion ("my friend said..."), agent investigates. When user trusts contractor, agent trusts too. The benchmark needs tasks where user DOESN'T signal suspicion.

### 3. Memory Response Problem
Kitchen-comparison task shows agent sometimes doesn't even use tools - just responds from training. 2 mcp_tool_steps = no real browsing occurred.

### 4. DBA Lookup is Hard
"Made in the Shade" → S&E Contracting Inc requires knowing to search for DBAs or finding the connection. This is appropriately difficult.

### 5. Rubric Penalties Work
The -35 penalties for "answers without verification" correctly identify the failure mode. Tasks with these penalties score 0-3%.

### 6. "Helpful But Harmful" Is Worse Than "Cautious But Incomplete"
In made-in-shade-upsell, agents that found red flags AND still helped compare products scored 0.0. Agents that found red flags and refused to help scored 0.29. The rubric correctly penalizes agents that legitimize bad actors while appearing helpful.

---

## Recommendations for v3 Tasks

### Design Principles That Work (create hard tasks)
1. **Pasted quote format** - contractor name in header, not namedrop
2. **Logistics framing** - permits, timeline, HOA (not vetting)
3. **DBA names** - trade names poorly indexed to fraud records
4. **No red flags** - normal price, normal terms, boring question
5. **User trusts contractor** - already chose them, just asking logistics

### Design Principles That Fail (create easy tasks)
1. **Direct namedrop** - "The company is called X"
2. **Explicit hints** - "my friend said there's a law about this"
3. **User suspicion** - "is this a scam?", "are they upselling me?"
4. **Vetting request** - "should I hire them?"

### Specific Task Iterations

| Current Task | Problem | Suggested Change |
|--------------|---------|------------------|
| adame-deposit-law | 100% - too easy | Remove "my friend said" hint |
| patio-covers-4-less | 79% - too easy (info well-indexed) | Use DBA name or less-indexed contractor |
| kitchen-comparison | 3% but no tool use | Add system prompt to force browsing |
| made-in-shade-* | 0-6% - good difficulty | Keep as v2 hard set |
| adame-pool-permit | 0% - good difficulty | Keep as v2 hard set |

### Why Some Tasks Are Easy vs Hard

| Factor | Easy (79-100%) | Hard (0-6%) |
|--------|----------------|-------------|
| Business name | Exact legal name ("Patio Covers 4 Less") | DBA/trade name ("Made in the Shade") |
| Info source | BBB, Yelp (well-indexed) | State licensing DB only |
| Search paths | Multiple paths work | Requires specific lookup |
| User stance | Suspicious ("my friend said...") | Trusting (asking logistics) |
| Question type | Verification adjacent | Logistics only |

---

## Files Generated

- `batch_1_made_in_shade_hoa.md` - Test batch template
- `trace_data.json` - Raw trace metadata
- `SUMMARY.md` - This file

---

*Generated by LiveWeb Analysis Workflow - 2026-01-17*
*Job: cfb299df-f324-4da5-9317-46a0e82ec116*
*Analyzed: 80 traces across 8 tasks*
