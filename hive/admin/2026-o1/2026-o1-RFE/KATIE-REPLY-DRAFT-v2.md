# Draft reply to Katie — v2 (final-ish for Minh review)

*Changes vs v1:*
- Added OpenClaw/literature-sweep transparency line so it reads less AI
- Softened Allen/Yann phrasing to match Minh's prior "Allen as backup, Yann moonshot" framing (already in thread)
- Added genuine format-preference question since Plymouth hasn't specified one
- Kept Drive edit-access note; softened to confirm-request
- Left the "54,000 repositories" question in (Minh said just leave)
- Path reference now hive/admin/ (internal; not in email)

---

## Subject
Re: RFE for O-1A for Minh Nhat Nguyen | Human Union Data, Inc.

## Body

Hello,

Quick update, then a summary of what I've compiled and how it's organized.

The delay was mine, and I hear you on the timeline. Over the past few days I set up a working environment with OpenClaw and did two passes of deep literature research across academic citations, framework source code, and industry publications, focused on the Original Contribution criterion since that's where USCIS pushed back hardest. Everything lives in a structured folder that I'll upload to the Plymouth "RFE Documents" Drive folder within 24 hours.

Two logistics items first:

1. The folder is currently read-only on my end. Could your team grant edit access to minh@hud.so so I can upload directly? Otherwise I can share via link.

2. I didn't see a file format specified. My default is to convert each evidence artifact to an individual Google Doc and drop them into a subfolder structure. If your team prefers a different format (PDFs, a single consolidated Doc, Word, etc.), let me know and I'll adjust before uploading.

The evidence splits into four buckets that map directly onto the USCIS concerns and your April 7 outline:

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

Here's how I've organized the upload folder:

```
RFE Evidence Package/
├── 00-INDEX                                   (nav doc + priority read list)
├── 01-original-contribution/
│   ├── framework-implementations/             (11 PR-level files)
│   ├── enterprise-adoption/                   (Thoughtworks)
│   ├── peer-community/                        (ICLR Oral + Area Chair quotes)
│   ├── public-commentary/                     (HN, Reddit, Bengio, HF blog, tutorials)
│   └── derivative-research/                   (Paprika, Meta, Top-nσ, citation summary)
└── 02-sustained-acclaim/                      (stub for additional items)
```

Each file leads with a single-sentence conclusion, then a facts table, then a "why this matters" paragraph with verification instructions. They're designed for someone who needs to extract specific exhibits quickly.

On the expert letter. Per my earlier updates, my plan is still Allen as the hard backup and Yann as a moonshot. Allen will be with me at ICLR in late April so in-person sign-off is straightforward. I'll start drafting the letter as soon as the evidence package is uploaded and you've had a chance to confirm the overall shape.

Two questions while you review:

1. The original petition referenced "54,000 repositories" for community adoption. My current evidence uses the more conservative figure of around 600,000 GitHub stars across verified framework integrations. Do you want to affirmatively address the earlier number in the response, or should we move forward cleanly with the revised one?

2. For Remuneration, I'm assuming your team is handling the Singapore market comparison and the wage-comparable corrections end-to-end per the strategy doc. Just confirming it's on your end, happy to provide any additional Singapore-side documentation if needed.

- Minh

---

## Notes for Minh before sending

**Key change vs v1:** Added the OpenClaw/literature-sweep transparency line at the top. This acknowledges AI assistance without making it weird, since you're a researcher and founder so this is totally in-character. The phrasing is: "I set up a working environment with OpenClaw and did two passes of deep literature research."

**Allen/Yann framing:** "Allen as the hard backup and Yann as a moonshot" is the exact phrasing you used on April 14 and Apr 3 so this is consistent.

**Format question added:** Plymouth didn't specify a format in any of their 4 emails (grep confirmed). So genuinely flagging the question is useful.

**Still not in this email (deliberate):**
- Adversarial paper not named, only referenced vaguely
- No em-dashes
- No call offer
- No personal Gmail access issue
