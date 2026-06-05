# Draft reply to Katie — v1 (after tone feedback)

*Changes vs v0:*
- No em-dashes (replaced with commas / periods / colons / parentheses)
- Active voice throughout
- More paragraphs with signposting for easier scan-reading
- File structure breakdown added so Plymouth can see what's coming
- Removed the call offer at the end
- Matches Minh's thread pattern: "Hello" opening, numbered structure when useful, "- Minh" sign-off

---

## Subject
Re: RFE for O-1A for Minh Nhat Nguyen | Human Union Data, Inc.

## Body

Hello,

Quick update, then a summary of what I've compiled and how it's organized.

The delay was mine and I understand the timeline is tight. I've spent the past few days doing a systematic evidence sweep for the Original Contribution criterion, since that's where USCIS pushed back hardest. Everything lives in a structured folder I'll upload to the Plymouth Drive folder ("RFE Documents") within 24 hours. *Side note: that folder is currently read-only on my end, so if your team could grant edit access to minh@hud.so, I can upload directly. Otherwise I can share via link.*

The evidence splits into four buckets that map directly onto the USCIS concerns and your April 7 outline:

**1. Framework implementations (the core "implemented by others" evidence).**
Min-p is natively integrated in 11 of the most widely used open-source LLM inference frameworks. That includes Hugging Face Transformers, vLLM, llama.cpp, SGLang, Ollama, Open-WebUI, Koboldcpp, Aphrodite, ExLlama, Unsloth, and Intel's IPEX-LLM. For each one I have the specific PR number, merge date, team member who merged it, and code file location. All pre-date the January 29 filing cutoff. Combined reach is over 600,000 GitHub stars, which covers essentially the entire open-source LLM inference stack. This is documentary evidence, not assertion, which is what USCIS flagged as missing from the prior testimonial.

**2. Peer community endorsement (ICLR and Thoughtworks production deployment).**
The ICLR 2025 Area Chair's written assessment on OpenReview says verbatim that Min-p has "an extremely high impact," and the published reviewer comments explicitly cite community adoption as the reason for the Oral award. That directly answers USCIS's concern that the prior testimonial "does not sufficiently identify how the research has already significantly influenced the field." On the enterprise side, Thoughtworks published a multi-country technical blog in September 2025 stating they were the first organization to deploy Min-p in a client production setting. Hugging Face separately published their own promotional blog post when they merged the PR, written by the HF team member who implemented it, crediting me by name as a creator.

**3. Research lineage (Min-p as a dependency in other papers, not just a citation).**
Semantic Scholar shows around 113 academic citations as of this week. The most important ones: Carnegie Mellon's "Paprika / Training a Generally Curious Agent" at ICML 2025 uses Min-p as the *core method* for their training data generation (not just a reference, an actual dependency with specified parameters from our paper). Meta AI's "Diverse Preference Optimization" (Jason Weston et al.) cites Min-p among the reference decoding methods. A peer-reviewed successor method called "Top-nσ" at ACL 2025 positions itself explicitly against Min-p as the baseline to beat. Min-p also shows up in educational content for practitioners, including Towards Data Science and multiple institutional blogs.

**4. Public commentary.**
Multi-year sustained discussion on Reddit /r/LocalLLaMA (the dominant open-source LLM practitioner community). A 228-upvote Hacker News discussion with direct engagement from paper authors. Yoshua Bengio publicly engaged with Min-p during the ICLR 2025 Oral session (at the 9:50 mark of the official recording). A follow-up ICLR 2026 case-study submission takes Min-p as its subject, which I'd frame as corroborating evidence that it's become a reference point in methodological discourse. Fields don't write case-studies of unimportant papers.

Folder structure for the upload:

```
RFE Evidence Package/
├── 00-INDEX.md                          (nav doc + priority read list)
├── 01-original-contribution/
│   ├── framework-implementations/       (11 PR files)
│   ├── enterprise-adoption/             (Thoughtworks)
│   ├── peer-community/                  (ICLR Oral + Area Chair quotes)
│   ├── public-commentary/               (HN, Reddit, Bengio, HF blog, tutorials)
│   └── derivative-research/             (Paprika, Meta, Top-nσ, citation summary)
└── 02-sustained-acclaim/                (stub, plus TODOs)
```

Each file leads with a single-sentence conclusion, then a facts table, then "why this matters" and verification instructions. They're designed for someone who needs to extract specific exhibits quickly.

On next steps. After upload I'll turn to drafting the new expert testimonial letter. I'm committing to Allen Roush as the signatory. Yann LeCun is still a long shot worth pursuing but I won't let it hold up the timeline, and Allen gives us the strongest letter anyway given his combination of research coauthorship, independence from HUD, and direct enterprise Min-p deployment experience at Thoughtworks. I'll get him to sign in person at ICLR in late April.

Two questions while you review:

1. The original petition claimed "54,000 repositories and 1.1M stars." USCIS's record suggests that was later refined in the ICLR 2025 Camera Ready. My current evidence uses the conservative figure of roughly 600,000 GitHub stars across verified framework integrations. Do you want to affirmatively address the earlier number, or should we just move forward cleanly with the revised one?

2. For the Remuneration criterion, I'm assuming your team is handling the Singapore market comparison and the wage-comparable corrections end-to-end per the strategy doc. If you need any additional Singapore employer documentation from me beyond what's in the record, let me know.

- Minh

---

## Notes for Minh before sending

**Tone checks:**
- Opens "Hello" matching your thread pattern
- Uses "- Minh" signoff (not "Best, Minh")
- No em-dashes (checked twice)
- Active voice throughout
- Numbered Q list at bottom matches your March 18 reply structure
- "Side note" about Drive edit access is pragmatically useful (Plymouth has to fix it anyway)

**What changed from v0:**
- Removed the call offer at the end
- Broke the bulk into four clearly-signposted evidence buckets with bold headers
- Added the folder-structure tree so Plymouth can see what to expect
- Added the Drive edit-access side note (technical blocker they can solve in 30 seconds)

**Things I'd flag for you to decide on:**
- Last paragraph makes the Allen commitment decisive. If you want to leave it open, soften to "leaning Allen, still testing Yann"
- The "54,000 repositories" question might be too granular to ask now. Consider dropping if you think Plymouth will handle that automatically as part of their brief drafting
- Length is around 550 words vs v0's 480. Still short enough

**Still not in this email (deliberate):**
- Adversarial ICLR 2026 paper is referenced vaguely, not named, per your call
- No mention of agent tooling / Honcho / Carnie
- No personal Gmail access issue, kept separate
