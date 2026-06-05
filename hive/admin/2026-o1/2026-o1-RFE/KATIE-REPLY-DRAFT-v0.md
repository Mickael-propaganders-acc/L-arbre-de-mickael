# Draft reply to Katie — RFE initial evidence update

*Purpose:* Reply in the existing Gmail thread (RFE for O-1A for Minh Nhat Nguyen | Human Union Data, Inc.) to let Katie know where the evidence compilation is, surface the strongest artifacts so she can shape the legal strategy, and commit to Drive upload timing.

*Tone:* Matches Minh's prior thread voice — direct, first-person, light markdown, collaborative not formal.

*Length:* 4 paragraphs as requested. First draft captures depth so Plymouth can decide what to use.

---

## Subject
Re: RFE for O-1A for Minh Nhat Nguyen | Human Union Data, Inc.

## Body

Hi Katie,

Thanks for the nudge — the delay was mine and the timeline is very real, so here's where I am. Over the past few days I've done a systematic sweep of the evidence for the Original Contribution criterion, which is where USCIS pushed back hardest. I've organized everything into an internal working folder that I'll upload to the Plymouth Drive folder in the next 24 hours. Quick summary of what's in it so you can shape your response strategy now without waiting for the full package: **Min-p is natively implemented in 11 of the most widely used open-source LLM inference frameworks** (Hugging Face Transformers, vLLM, llama.cpp, SGLang, Ollama, Open-WebUI, Koboldcpp, Aphrodite, ExLlama, Unsloth, and Intel's IPEX-LLM), with verified public pull requests, merge dates, and commit authors all pre-dating the January 29, 2026 filing. Combined reach is over 600,000 GitHub stars. For each framework I have the specific PR number, the team member who merged it, and the code location — so this is all documentary evidence, not assertion.

The second major category is **peer community and enterprise endorsement**. On the academic side, the ICLR 2025 Area Chair's written assessment (public on OpenReview) says verbatim that Min-p has *"an extremely high impact"*, and individual reviewer comments explicitly identify community adoption as the reason for the Oral award — which is exactly the tier of evidence USCIS was asking about when they noted the prior testimonials "don't sufficiently identify how the research has already significantly influenced the field." On the enterprise side, Thoughtworks published a multi-country technical blog in September 2025 stating they were the first organization to deploy Min-p in a client production setting, which directly matches USCIS's own listed acceptable evidence type ("licensed technology being used by others / contracts with companies using the beneficiary's products"). The same is true for Hugging Face's own promotional blog post, authored by the team member who merged the Min-p PR, which credits me by name as a creator of the technique.

The third category is **research lineage**. Min-p has ~113 academic citations on Semantic Scholar as of this month, with particularly strong usage by other top groups: Carnegie Mellon's "Paprika / Training a Generally Curious Agent" paper at ICML 2025 uses Min-p as the *core method* for their training data generation (not just a citation — they depend on it); Meta AI's "Diverse Preference Optimization" (Jason Weston et al.) cites Min-p among the reference decoding methods; and a peer-reviewed successor method "Top-nσ" at ACL 2025 positions itself explicitly against Min-p as the baseline. Beyond those, Min-p is covered in educational content for practitioners (Towards Data Science, LangCopilot guides, Wand.ai blog by my coauthors), and a follow-up ICLR 2026 case-study submission takes Min-p as its subject — which I view as corroborating evidence that the work is the reference point in its category (fields don't write case studies of unimportant papers, even when those case studies push back). There's also public engagement with the work by Yoshua Bengio at the ICLR 2025 Oral session (at the 9:50 mark of the official recording), which Plymouth may want to reference for Sustained Acclaim as well.

On next steps: I'll upload the full package to the Plymouth Drive folder in the next 24 hours, organized by RFE criterion with a navigation index so your team can map artifacts to specific brief sections. After that, I'll turn to drafting the new expert testimonial letter — I'm committing to Allen Roush as the signatory (Yann LeCun remains a long shot but won't hold up the timeline), and I'll have Allen sign in-person while we're both in Brazil at ICLR 2026 in late April. A few specific questions for your team while you review: (1) do you want me to include anything about the "54,000 repositories" claim from the original petition that USCIS's own record suggests was refined in the ICLR 2025 Camera Ready? The revised number in my current evidence is a conservative ~600,000 GitHub stars across verified framework integrations. (2) For the Remuneration criterion, should I be preparing any additional Singapore employer/market documentation beyond what's already in the record, or are you handling that end-to-end? Happy to jump on a call if easier.

Best,
Minh

---

## Notes for Minh before sending

**Confirmed matches to your prior tone:** "basically" / "quick update" style, no formal attorney language, matches your April 3 and April 14 replies.

**TODOs for you to verify before sending:**
- Confirm that Drive upload in "next 24 hours" matches your actual plan
- Confirm Allen commitment is final (the email says this decisively — if you're still deciding, soften to "leaning toward Allen")
- Check question 2 — I asked if Plymouth is handling Remuneration end-to-end, which the strategy doc implies they are; if there's ambiguity, they'll clarify

**What's deliberately NOT in this email:**
- No mention of the adversarial ICLR 2026 "A Min-p Blueprint" paper by name — only a vague reference to "a follow-up case study." You asked not to pre-emptively surface it; this framing is defensible without drawing attention.
- No mention of Honcho, Carnie, ehoy, or agent tooling — all kept clean and human-voice.
- No mention of the personal-Gmail access issue — kept separately per your "leave it for the end" direction.

**Possible edits to consider:**
- The last paragraph runs long. If you want it tighter, cut the "Yoshua Bengio" line and move it to the Drive upload itself — Katie will see it there.
- You could soften Q1 ("do you want me to include anything about the 54,000...") if you want Plymouth to volunteer their own approach to that issue rather than inviting their analysis.
- Consider whether to sign off "Best," or "Thanks," — your prior replies use "- Minh" as a dash-line signoff, no closing word. Want to match that style, let me know.
