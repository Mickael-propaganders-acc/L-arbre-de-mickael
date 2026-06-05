# O-1A RFE Response — Compilation Strategy (v0)

*Working doc for iteration. Will export to Google Doc for human review once stable.*

**Deadline:** May 22, 2026  |  **Evidence cutoff:** Jan 29, 2026 (must pre-date)
**Petitioner:** Human Union Data, Inc.  |  **Counsel:** Plymouth (Katie Belleza lead)

---

## What the USCIS officer *actually* said vs what we need

**Critical framing:** The Plymouth summary is accurate but compresses a key signal. The officer's literal text (page 6) reveals the specific gap:

> *"While the testimonial letter attests the beneficiary is an extraordinary individual... the evidence in the record does not support these claims. The letter lacks specific details of how and why the beneficiary's work is an original contribution of major significance... or how the beneficiary's work is being utilized or implemented by others."*

Translation: Kirsch *asserted* widespread adoption (HF Transformers, vLLM, SGLang, UnSloth) but no documentary evidence was attached to back the claim. The officer wants **receipts**, not claims.

Officer's own evidence examples (what they'll accept):
- Patents with beneficiary as author
- **Objective documentary evidence of significance of contribution**
- Documentary evidence that people in the field **consider the work important**
- Letters from VCs or CEOs describing achievements "in detail"
- **Evidence that contributions "provoked widespread public commentary"**
- **Evidence of work being "implemented by others"** — contracts, licensing, patents being utilized

Officer's killer line: *"Simply having others cite the beneficiary's work is insufficient to satisfy this criterion."*
→ Citations ≠ significance. We need **usage**, **implementation**, **commentary**.

---

## The Compilation Target

We need to convert "Kirsch claimed Min-P is in HF/vLLM/SGLang/UnSloth" from an **unsupported assertion** into a **documented, dated, pre-Jan-29-2026 fact with receipts**.

Three evidence buckets:

### Bucket A — Implementation in major frameworks (the core ask)

For each framework, we need: repo link, exact commit / PR / file path, date, star/fork counts as of ~Jan 2026 (showing reach), and screenshot of the `min_p` parameter in the code.

Target frameworks (per USCIS's own suggestion + Kirsch's claim):

| Framework | Target evidence | Stars/forks (est) | Priority |
|---|---|---|---|
| **Hugging Face Transformers** | PR adding min_p, commit SHA, file path, docs mention | 135k+ | **P0** — officer named this specifically |
| **llama.cpp** | min_p implementation, commit, mentions | 70k+ | **P0** — massive reach |
| **vLLM** | sampling params, commit | 30k+ | **P0** — Kirsch claimed it |
| **SGLang** | min_p in sampling | 10k+ | P0 — Kirsch claimed it |
| **Ollama** | min_p in model defaults | 90k+ | P0 — officer named this |
| **Open-WebUI** | min_p in UI | 60k+ | P1 — officer named this |
| **UnSloth** | min_p mention | — | P1 — Kirsch claimed it |
| **exllamav2, Aphrodite, KoboldCpp, text-generation-webui** | min_p in samplers | varies | P2 — breadth |

Pattern to pull: `github.com/{repo}/search?q=min_p`, `min_p`, `"min-p"`, `"minimum p"`. Also `generation_config.py` / `sampling_params.py` grep.

### Bucket B — Widespread public commentary (the "significance" proof)

Not citations. Commentary. Discussion. Discourse. Tutorial content. Industry posts that *discuss* Min-P.

Targets:
- Technical blog posts discussing Min-P (HuggingFace blog, SemiAnalysis, individual researchers)
- YouTube tutorials / explainer videos (Yannic Kilcher's Min-P video would be gold if exists)
- Twitter/X threads by known researchers discussing Min-P (Bengio commented — we have that)
- Reddit discussions in /r/LocalLLaMA, /r/MachineLearning
- Substack posts
- HackerNews threads
- **The MIT Delphi survey reference** ("leading AI expert" — coauthor status)
- Papers that specifically discuss Min-P in their methods section (not just cite, *discuss*)

### Bucket C — Derivative work / methodological influence

Evidence the field moved because of Min-P.

- Papers proposing adaptive/confidence-based sampling that reference Min-P as precedent
- Methods that explicitly compare against Min-P as a baseline (shows it's the reference standard)
- Extensions of Min-P (e.g., "Min-P++", variants)

### Bucket D — Sustained Acclaim / final-merits hedge

Pre-Jan-29 only:
- **ICLR 2026 peer reviewer invitation** (date + proof)
- **MIT Delphi survey** — coauthor credit + quote referring to Minh as "leading AI expert"
- Conference presentations (ICLR Oral specifically)
- Open-source project authorship (Min-P reference implementations)
- Any awards / recognition
- Prior role critical-capacity evidence: AI Hub, Hume AI (if relevant)

---

## Expert Letter — Content Requirements

The new letter (Allen Roush floor, Yann LeCun aspirational) must cover (lifting verbatim from Plymouth's strategy doc):

1. How Min-P Sampling **materially improves real-world AI system performance** (not just theory)
2. That the method is **actively implemented** in widely used AI frameworks
3. How developers, researchers, and organizations **rely on Min-P in deployed systems**
4. Why leading AI platforms and open-source ecosystems have **adopted or incorporated Min-P**, reflecting its technical superiority and real-world value

Officer-specific asks implied:
- **Specificity** — officer rejected Kirsch's letter partly for lacking "specific details"
- **How/why major significance** — not just "it's significant" but the mechanism
- **Direct attribution** — Minh as architect, not just co-author
- **Evidence of others implementing, not just citing**

Allen's advantage: he's worked extensively on Min-P with Minh, so can give exactly the specific-technical-detail the officer wants. Letter should read less like a prestige endorsement and more like a working collaborator's deep technical assessment.

---

## High Remuneration — Plymouth owns but want to flag

Officer's specific confusion (per page 7-8 of RFE):
> *"the employee agreement you submitted is for a position and a company within the United States. Therefore, [SG salary comparables] can not be compared with the employment agreement contained within the record."*

Officer thinks the job is US-based. The employment is in SG. Plymouth's fix:
- Re-establish clearly: employment is at HUD in Singapore, salary denominated USD but market is SG
- Cite USCIS Policy Guidance Criterion 8 (evaluate by local market)
- Remove equity from wage comparables entirely
- Resubmit paystubs
- Emphasize $160k USD / $206,400 SGD is high vs SG tech/fintech market benchmarks

Minh's role: near-zero. Plymouth may ask for a cleaner re-statement of the employment geography at some point. Be ready with "I work remotely for HUD from Singapore; my local market is SG; USD is just the denomination unit, the exercise currency is SGD."

---

## Compilation Plan — Order of Operations

**Phase 1 — Evidence harvest (agent-ownable, tonight + next 2 days)**
1. Hugging Face Transformers: find the PR, commit, file paths, snapshot stars/forks as of ~Jan 29 2026 (use Wayback Machine)
2. llama.cpp: same
3. vLLM, SGLang, Ollama, Open-WebUI, UnSloth: same
4. Top-5 smaller frameworks (exllamav2, Aphrodite, KoboldCpp, text-gen-webui, +): same
5. Public commentary sweep: blog posts, YouTube, Reddit, HN, Substack — compile quote + link + date
6. Derivative methods: Semantic Scholar "papers that discuss min-p" search

**Phase 2 — Expert letter drafting (collaborative, this week)**
1. Draft letter skeleton matching the 4 content requirements
2. Fill in technical specifics from Min-P paper + Allen's knowledge
3. Circulate to Allen for edits + sign in Brazil (or Yann if that lands)

**Phase 3 — Sustained Acclaim module (collaborative, tonight→ICLR)**
1. I pull: ICLR peer reviewer invite (email trail), MIT Delphi survey proof, press mentions, open-source artifacts
2. Minh narrates: the 3-4 career highlights that position him as "among the foremost experts"
3. Plymouth adds: their "greatest hits" module from the strategy doc

**Phase 4 — Package + handoff to Plymouth**
1. All evidence organized by bucket + criterion
2. Cover note summarizing what's new + what to emphasize
3. Upload to the Plymouth Drive folder (`drive.google.com/drive/folders/1qV77lPVUXpcLcl7jpCCl6p7Rilcr5oRi`)
4. Send to Katie with timeline commitment

---

## Open Questions for Minh

1. Do we have access to Min-P's GitHub repo star history / fork count as of Jan 29 2026? Wayback Machine should work.
2. Is there existing Allen Roush email chain discussing Min-P that can source quotes for the letter?
3. Yann LeCun Min-P follow-up paper — is there a preprint / draft we can reference as "in development with a Turing Award winner" even if not pre-Jan-29?  (Risky — might postdate cutoff.)
4. The MIT Delphi survey — where was it published, and what's the exact quote calling Minh a "leading AI expert"?
5. Do we have screenshots / downloads of Kirsch's letter + any other original O-1 letters so we can avoid rehashing what's already in record?

---

## First Question for Minh

Before I fire off the evidence harvest: **is there anything Plymouth specifically ruled IN or OUT that isn't in the emails I've seen?** (E.g., did Katie say anywhere "don't include X" or "we specifically need Y format"?)  Also — **what counts as "the filing date"** for the cutoff? Original petition was Feb ~2026 per the email metadata, but the RFE says "you filed Form I-129" on what date exactly? Page 2 of the RFE is dated Feb 24 2026 as the RFE issuance — original filing would be earlier. Per Katie: *"The cutoff date for evidence is the filing date of the petition which is January 29, 2026."* So Jan 29 2026 is the hard cutoff. Confirmed.
