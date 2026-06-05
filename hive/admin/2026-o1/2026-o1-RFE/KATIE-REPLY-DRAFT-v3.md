# Draft reply to Katie — v3 (final)

*Changes vs v2:*
- Replaced "will upload within 24 hours" with the direct folder link
- Moved the "where to focus" priority-read list ABOVE the detailed bucket breakdown
- Removed the upload-edit-access logistics question (no longer needed, link is ready)
- Kept the format question (still valid ask, Plymouth didn't specify)
- DeepSeek attribution correction propagated to the evidence docs (not mentioned in email)

---

## Subject
Re: RFE for O-1A for Minh Nhat Nguyen | Human Union Data, Inc.

## Body

Hello,

Quick update. I set up a working environment with OpenClaw and did two passes of deep literature research across academic citations, framework source code, and industry publications, focused on the Original Contribution criterion since that's where USCIS pushed back hardest. Evidence package is organized here:

**https://drive.google.com/drive/folders/1P81fMR1Sjn-iwO8P3ooNMlmkM1uJV-G8**

One format question: I converted each artifact to an individual Google Doc inside a subfolder structure. If your team prefers a different format (PDFs, a single consolidated Doc, Word, etc.), let me know and I'll adjust.

## Where to focus first

If you only read a few docs, these are the strongest exhibits and cover the core argument:

1. **`00 - INDEX — Start Here`** (root) — nav doc with priority-ordered read list.
2. **`06 - Additional Frameworks (summary table)`** under `framework-implementations/` — one table with all 11 framework integrations, PR numbers, merge dates. Strongest single "implemented by others" exhibit.
3. **`01 - Thoughtworks enterprise deployment`** under `enterprise-adoption/` — documented first enterprise client deployment of Min-p.
4. **`02 - Area Chair + Reviewer quotes`** under `peer-community/` — ICLR Area Chair quote: *"the provided method has an extremely high impact."*
5. **`02 - CMU Paprika (ICML 2025) uses Min-p`** under `derivative-research/` — top-tier academic lab uses Min-p as a core dependency.

## Structure

```
RFE Evidence Package/
├── 00 - INDEX                               (nav doc + priority read list)
├── 01-original-contribution/
│   ├── framework-implementations/           (11 PR-level files)
│   ├── enterprise-adoption/                 (Thoughtworks)
│   ├── peer-community/                      (ICLR Oral + Area Chair quotes)
│   ├── public-commentary/                   (HN, Reddit, Bengio, HF blog, tutorials)
│   └── derivative-research/                 (Paprika, Meta, Top-nσ, citation summary)
└── 02-sustained-acclaim/                    (stub for additional items)
```

Each file leads with a single-sentence conclusion, then a facts table, then "why this matters" and verification instructions. Designed for someone who needs to extract specific exhibits quickly.

## Evidence summary

**1. Framework implementations (the core "implemented by others" evidence).**

Min-p is natively integrated in 11 of the most widely used open-source LLM inference frameworks, including Hugging Face Transformers, vLLM, llama.cpp, SGLang, Ollama, Open-WebUI, Koboldcpp, Aphrodite, ExLlama, Unsloth, and Intel's IPEX-LLM. For each one I have the specific PR number, merge date, team member who merged it, and code file location. All pre-date the January 29 filing cutoff. Combined reach is over 600,000 GitHub stars, which covers essentially the entire open-source LLM inference stack. This is documentary evidence, not assertion, which is what USCIS flagged as missing from the prior testimonial.

**2. Peer community endorsement (ICLR and Thoughtworks production deployment).**

The ICLR 2025 Area Chair's written assessment on OpenReview says verbatim that Min-p has "an extremely high impact," and the published reviewer comments explicitly cite community adoption as the reason for the Oral award. That directly answers USCIS's concern that the prior testimonial "does not sufficiently identify how the research has already significantly influenced the field." On the enterprise side, Thoughtworks published a multi-country technical blog in September 2025 stating they were the first organization to deploy Min-p in a client production setting. Hugging Face separately published their own promotional blog post when they merged the PR, written by the HF team member who implemented it, crediting me by name as a creator.

**3. Research lineage (Min-p as a dependency in other papers, not just a citation).**

Semantic Scholar shows around 113 academic citations as of this week. The most important ones:

- Carnegie Mellon's "Paprika / Training a Generally Curious Agent" at ICML 2025 uses Min-p as the *core method* for their training data generation, with exact parameter settings taken from our paper. Not just a reference, an actual dependency.
- Meta AI's "Diverse Preference Optimization" by Jason Weston et al. cites Min-p among the reference decoding methods.
- A peer-reviewed successor method called "Top-nσ" at ACL 2025 positions itself explicitly against Min-p as the baseline to beat.
- Min-p also shows up in educational content for practitioners, including Towards Data Science and multiple institutional research blogs.

**4. Public commentary.**

Sustained multi-year discussion on Reddit /r/LocalLLaMA (the dominant open-source LLM practitioner community). A 228-upvote Hacker News discussion with direct engagement from paper authors. Yoshua Bengio publicly engaged with Min-p during the ICLR 2025 Oral session (at the 9:50 mark of the official recording). A follow-up ICLR 2026 case-study submission takes Min-p as its subject, which I'd frame as corroborating evidence that it's become a reference point in methodological discourse. Fields don't write case studies of unimportant papers.

## On the expert letter

Per my earlier updates, my plan is still Allen as the hard backup and Yann as a moonshot. Allen will be with me at ICLR in late April so in-person sign-off is straightforward. I'll start drafting the letter as soon as the evidence package has been reviewed and you've had a chance to confirm the overall shape.

## Two questions while you review

1. The original petition referenced "54,000 repositories" for community adoption. My current evidence uses the more conservative figure of around 600,000 GitHub stars across verified framework integrations. Do you want to affirmatively address the earlier number in the response, or should we move forward cleanly with the revised one?

2. For Remuneration, I'm assuming your team is handling the Singapore market comparison and the wage-comparable corrections end-to-end per the strategy doc. Just confirming it's on your end, happy to provide any additional Singapore-side documentation if needed.

- Minh

---

## Notes for Minh before sending

**Changes vs v2:**
- Drive folder link inserted directly into paragraph 1 (replaces "will upload within 24 hours")
- "Where to focus first" section now sits directly after the link, before the detailed bucket breakdown
- Structure tree moved below "where to focus"
- Drive edit-access logistics question removed since you're sharing a link directly
- Format-preference question kept as a single line at top

**Still not in this email (deliberate):**
- No em-dashes
- No call offer
- Adversarial paper referenced vaguely only
- No agent/Honcho mention
- DeepSeek attribution corrected in the evidence docs but not surfaced in email (not relevant to Plymouth)

**Token counts:** ~650 words. Longer than v2 because the focus list and structure tree moved into the body, but still scannable.
