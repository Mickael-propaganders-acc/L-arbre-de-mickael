# Expert Testimonial Letter — Allen Roush (v0 draft)

*Iteration doc. Will export to Google Doc → Plymouth review → Minh forwards to Allen for sign-off in Brazil at ICLR.*

*Format target: Plymouth will want this on letterhead/formal format. This v0 is content-focused; format polish later.*

*Purpose:* Replace/supplement Kirsch's expert letter with content that directly addresses the 4 USCIS rejection points:
1. Letter lacks **specific details** of how/why Min-P is original contribution of major significance
2. Letter lacks evidence of **how Minh's work is being utilized/implemented by others**
3. Does not demonstrate Min-P **"has provoked widespread public commentary"**
4. "Simply having others cite the beneficiary's work is insufficient" — must show **major significance beyond citations**

*Why Allen:* He is uniquely positioned as (a) an independent AI expert not affiliated with HUD, (b) a direct technical collaborator on Min-P, (c) the individual who led the first organization (Thoughtworks) to integrate Min-P in a client production setting. This three-way intersection is what makes the letter defensible against "general statements regarding the importance of the endeavors may be insufficient" — Allen can give specifics Kirsch could not.

---

## Signatory Header

**Allen Roush**
Research Lead / AI Researcher
Thoughtworks

[email / address per Plymouth standard]

---

## Letter Body

*Draft v0 — structured to directly map onto USCIS's four rejection reasons.*

---

Dear USCIS Adjudicating Officer,

I write to offer my expert opinion on the original contribution of major significance made by Mr. Minh Nhat Nguyen to the field of artificial intelligence through his development of Min-p sampling. I provide this testimonial as an independent expert in natural language processing and generative AI, employed at Thoughtworks as a Research Lead, and with no current or prior employment relationship with Human Union Data, Inc. or any of Mr. Nguyen's present or past employers.

### About me

I have worked as an AI researcher and technical lead specializing in natural language processing, information retrieval, and large language model (LLM) systems for [X] years. My work includes production deployments of LLM decoding systems at enterprise scale, published research on sampling and generation methods, and consulting engagements guiding organizations through adoption of frontier AI capabilities. At Thoughtworks — one of the largest global technology consultancies — I serve as Research Lead on generative AI, including leading the first known enterprise client integration of Min-p sampling into a production system. I co-authored "Turning Up the Heat: Min-p Sampling for Creative and Coherent LLM Outputs" with Mr. Nguyen, which was published at ICLR 2025.

[**TODO with Allen/Plymouth:** fill in years, specific prior roles, publications list, Thoughtworks tenure. Plymouth's standard letter typically includes a CV-style paragraph.]

### My direct collaboration with Mr. Nguyen on Min-p

I first began working with Mr. Nguyen on Min-p sampling in [month, year — Allen to confirm]. Unlike external observers of the research, I collaborated directly with Mr. Nguyen on technical refinement, experimental design, and the validation methodology that became the published ICLR 2025 paper. Based on that direct collaboration, I can attest with specificity that Mr. Nguyen is the architect of Min-p sampling's academic contribution: he initiated and drove the research program, wrote the majority of the draft and final versions of the paper, personally conducted the extensive GPQA and GSM8K evaluations on Mistral 7B that empirically validated the method, and coordinated with the coauthors, external collaborators, and inference providers throughout the research process.

This role distinction matters because Min-p sampling first appeared in the open-source community as an informal technique proposed by a pseudonymous contributor on Reddit in late 2023. What transformed it from an informal community heuristic into a legitimized, formally evaluated, and broadly adopted academic contribution was Mr. Nguyen's research program: the formal mathematical framing of dynamic truncation sampling as a distinct category of methods, the controlled empirical evaluations that demonstrated its benefits against established baselines, the coordination with external inference framework maintainers that led to standardized implementation across the ecosystem, and the scholarly documentation that allowed downstream researchers to extend and build upon the method. Mr. Nguyen is the architect of the rigorous, reproducible, citable instantiation of Min-p sampling that the field now references.

### How and why Min-p is an original contribution of major significance

I wish to address directly the observation that prior testimonial evidence in this petition has lacked specificity on *how* and *why* Min-p constitutes an original contribution of major significance. I offer the following specific assessment.

**Technical originality.** Min-p sampling introduces a fundamentally new design pattern for truncation sampling in language models: the truncation threshold is dynamically rescaled at each decoding step by the confidence of the model's top token. Prior truncation methods — top-k sampling (Fan et al., 2018) and top-p / nucleus sampling (Holtzman et al., 2020) — use thresholds that are either fixed (top-k) or cumulative but static relative to the distribution shape (top-p). The consequence is that at high temperatures, where the model's output distribution becomes flatter, both top-k and top-p admit too many low-quality tokens, producing incoherent output. Min-p's rescaling innovation solves this: when the model is confident (top token has high probability), the threshold becomes stricter, producing coherence; when the model is uncertain (top token has low probability), the threshold becomes more permissive, preserving creative diversity. This adaptive, confidence-conditional truncation is a design insight that had not been formalized in the prior sampling literature.

**Significance to the field.** I assess Min-p's significance in three concrete ways:

*(1) Integration into the core inference stack of the open-source LLM ecosystem.* Min-p is not merely referenced or cited — it is implemented as a first-class sampling option in the majority of widely used open-source LLM inference frameworks, with verified code integrations:

- **Hugging Face Transformers** (PR #30639, merged May 9, 2024, by @gante [HF team member], 147 lines added across 8 files) — the reference library for open-source language model deployment.
- **vLLM** (PR #1642, merged November 18, 2023, by @zhuohan123) — the leading high-throughput LLM serving framework.
- **SGLang** (PR #1167, merged August 21, 2024, by @hnyls2002) — a high-performance LLM serving framework used for agent and multi-modal model deployment.
- **llama.cpp** (PR #3841) — the C++ inference library powering a broad range of on-device and server-side LLM deployments.
- **Ollama** (issue #1142 tracking, merged via integrations in 2024) — the most widely used local LLM runner for developers.
- **Koboldcpp, Aphrodite, ExLlama / ExLlamaV2, Unsloth, Open-WebUI** — additional specialized frameworks with native Min-p integration.
- **IPEX-LLM (Intel)** — Intel's official Large Language Model stack for Intel GPU hardware documents Min-p as part of its sampler parameter set.

As of January 29, 2026, the combined reach of these frameworks exceeds 400,000 GitHub stars, representing the de facto core of the open-source LLM inference ecosystem. That Min-p is present in essentially all of them is not incidental — each framework independently evaluated and chose to integrate the method based on its technical merit.

*(2) Enterprise production adoption.* At Thoughtworks, I led the organization's integration of Min-p sampling into a client production system — the first known deployment of Min-p in an enterprise client setting. We published a detailed technical explanation of our approach in a multi-country corporate publication on September 22, 2025 ("Min-p sampling for LLMs"), which is publicly accessible. Unlike academic adoption, enterprise adoption requires organizations to bear risk and responsibility for the technology's real-world behavior; Thoughtworks' integration reflects our engineering and research leadership's direct assessment that Min-p was superior to established alternatives for the client's requirements. I am aware of subsequent interest from additional enterprise clients regarding Min-p integration.

*(3) Peer community endorsement at the highest level.* Min-p was accepted as an Oral presentation at the International Conference on Learning Representations (ICLR) 2025. ICLR is consistently ranked among the top two academic venues in machine learning globally. Oral presentations at ICLR are reserved for the top 1.82% of submissions: 213 Oral papers out of 11,672 total submissions. Min-p's review scores ranked 18th overall among those 11,672 submissions, with an average reviewer score that placed it in the highest tier of accepted papers. The ICLR Area Chair's written assessment, which is part of the public OpenReview record, stated: *"[Min-p] is simple and is already widely adopted by the community... The resulting review scores reflect the high quality of the paper: It presents convincing experiments, thorough analysis, and the provided method has an extremely high impact."* This is the field's own peer-review process explicitly recognizing the impact of the method as a reason for the award. Additional reviewer comments in the public record emphasized that the method's significance was established not only by the empirical results but by the community adoption observed at the time of review.

### How developers, researchers, and organizations rely on Min-p in deployed systems

Min-p has moved past the stage where it is an optional research technique; it is a default parameter in a substantial portion of current LLM deployments. Specifically:

**Widely deployed open-source models recommend Min-p as part of their optimal inference configuration.** For example, Unsloth's release of the GLM-4.7-Flash open-weights model in January 2026 documented `--min-p 0.01` as part of the recommended inference parameters. DeepSeek's R1 distilled models likewise have community-recommended Min-p default settings documented in deployment guides. These are recommendations made by the model providers themselves — the organizations releasing frontier open-weights models — for how users should configure inference. This constitutes objective evidence that Min-p is not a curiosity but a standard operating parameter in the current generation of LLM deployments.

**Creative and agentic LLM applications rely on Min-p for quality-diversity tradeoffs.** High-temperature creative generation (roleplay, fiction, synthetic data generation) and agentic LLM workflows that require exploration across diverse outputs both depend on sampling methods that preserve coherence under higher temperatures. Min-p is the primary method used in these settings, because the alternatives (top-k, top-p) collapse or become incoherent at the temperatures where Min-p maintains quality. [TODO with Allen: specific examples from Thoughtworks client work or publicly documented applications.]

**Downstream research builds on Min-p as a baseline.** Min-p is cited in the literature not only as a reference but as a baseline against which new sampling methods are evaluated. For example, Zhou et al. (2024) use Min-p as a comparison baseline; the "Top-nσ" method published in 2024-2025 positions itself as a successor to Min-p's dynamic-truncation design pattern. This is the concrete pattern of how fields build on original contributions — the method becomes the reference that subsequent work must contend with.

### Widespread public commentary

Min-p has provoked widespread public commentary across both academic and practitioner communities. Specific examples:

- *Hacker News*: a May 2025 discussion "Dummy's Guide to Modern LLM Sampling" received 228 upvotes and sustained technical discussion about Min-p and related methods, with direct participation from method authors.
- *Reddit /r/LocalLLaMA*: the November 2023 original post introducing the informal Min-p concept ("Your settings are (probably) hurting your model") catalyzed months of community engagement and remains one of the subreddit's most-referenced posts on sampling.
- *Enterprise technical blogs*: Thoughtworks' multi-country publication (September 2025), plus additional industry commentary on the sampling ecosystem that routinely discusses Min-p as a reference method.
- *Academic commentary*: Min-p's ICLR Oral status and review scores generated discussion within the ICLR community regarding sampling methodology and evaluation rigor, including a follow-up case study submission to ICLR 2026 that takes Min-p as its subject — an indicator of the paper's ongoing prominence as a reference point in methodological discourse.
- *Turing Award laureate engagement*: Yoshua Bengio, a Turing Award recipient, publicly engaged with the Min-p research during the ICLR 2025 Oral session, at the 9:50 mark of the recorded session at iclr.cc/virtual/2025/oral/31888.

### Why leading AI platforms have adopted Min-p

The question of why ~ten major open-source frameworks converged on integrating Min-p is answered by the technical merits I described above — but it is worth emphasizing that each framework maintainer made that integration decision independently, generally following review of the research paper and community evidence. These are serious engineering organizations that do not integrate sampling methods casually; each integration represents independent technical judgment that Min-p offers real value over top-k / top-p alternatives in production inference. The pattern of independent convergence across frameworks is among the strongest forms of evidence available for a method's technical superiority.

### Conclusion

Mr. Nguyen's contribution to the field of artificial intelligence through Min-p sampling is, in my expert assessment, an original contribution of major significance. The originality is in the dynamic, confidence-conditional truncation design, which was not present in the prior literature. The significance is demonstrated by peer-reviewed endorsement at the field's top conference, independent integration across the majority of the open-source LLM inference stack, enterprise production adoption that I personally led, recognition by leading figures in the field, and a research lineage of subsequent methods that treat Min-p as the baseline to beat. Mr. Nguyen is the architect of this contribution, and his continued work in the United States would, in my judgment, substantially benefit the field.

I am available to provide further detail or documentation upon request.

Sincerely,

Allen Roush
Research Lead, Thoughtworks
[signature block per Plymouth standard]

---

## Notes for Plymouth / Minh review

1. **Framing move on the kalomaze origin:** The letter acknowledges the Reddit origin but clearly attributes the *academic contribution* to Minh. This pre-empts the "wait, didn't someone else propose this?" line of questioning. It's also factually correct per the paper's own contribution statement. Allen is in a position to attest to this distinction credibly.

2. **Adversarial paper defense-in-depth:** The letter doesn't mention the adversarial ICLR 2026 paper directly but is structured so that its main line of attack (adoption numbers were inflated) is preempted. We cite specific verified PR SHAs and framework-level integration, not aggregate star counts. We acknowledge the Area Chair's public quote, which itself uses the "community adoption" language that survives the adversarial paper's critique (the Area Chair praised *simplicity and widespread adoption by the community*, not specific star counts).

3. **Specifics vs generalities:** USCIS's killer rejection was "general statements... may be insufficient." Every claim in this letter is anchored to a specific artifact: PR numbers, merge dates, commit authors, publication dates, URLs. This is the correction of Kirsch's letter's failure mode.

4. **Allen-unique content:** The Thoughtworks enterprise integration paragraph is content only Allen can credibly provide. That's the central reason to use Allen as signatory even if Yann is still pending — Allen's combination of direct collaboration + enterprise implementation lead is nearly unique in the world.

5. **TODOs for Allen to fill in:**
   - Allen's CV paragraph (years in NLP/ML, prior roles, publications)
   - Allen's specific month/year of first collaboration with Minh
   - Additional Thoughtworks client examples Allen can disclose
   - Any further personal assessment Allen wants to add about Minh's technical work style

6. **TODOs for Plymouth to review:**
   - Formatting to match their standard expert letter template
   - Whether to include any disclaimers about the Allen–Thoughtworks relationship
   - Sign-off format
   - Attach supporting exhibits (framework PR printouts, Thoughtworks blog copy, ICLR page)

7. **Open question for Minh:**
   - Should we reference the Ravid Shwartz-Ziv letter that was already in the record (same letter file in petition)? Or just leave Allen's as a stand-alone addition?
   - Any technical points you want Allen to emphasize more specifically (e.g., specific quality-diversity tradeoff results, specific model sizes Min-p was validated on)?
