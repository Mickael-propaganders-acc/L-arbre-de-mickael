# Truncation Sampling Improves Long-Context Coherence (OOD Framing)

**Status:** Draft / Idea stage
**Date:** 2025-02-25

## Draft Title & Abstract

**Truncation sampling improves the coherence of long-context outputs, by treating them as Out-Of-Distribution**

The benefits of logit truncation samplers like Top P, Top K and Min P in Large Language Models (LLMs) have been understudied, particularly for frontier models.

We show that truncation samplers improve long-context coherence on frontier models such as Qwen, Llama 4, Deepseek V3 and Mistral by [X]%, at no additional compute or training cost.

We posit that long context output coherence can be framed as an Out-Of-Distribution problem: Models struggle to generalise from their "default" training data distribution, which is mainly short single-turn interactions, to long multi-turn interactions. Long outputs can be considered Gaussian distribution of long-tail, branching, high entropy outputs. Truncation samplers that preserve textual coherence in OOD scenarios (such as high temperature) are hence suited to preserve textual coherence in long-context modelling.

---

## Ideas from Call

### 1. Min-P for Long Context

Focus on **Part 2 — theory section**: explain the phenomenon + introduce framing of long-context as an OOD problem.

Key motivations (gripes with original min-p paper):
- Lack of direct demonstrated relevance/benefit to **frontier enterprise-grade models**
- Relative lack of very detailed/interesting theory (was essentially an empirical paper)

#### Experiments / Directions

**a) Pretraining data length → long context performance**
- Hypothesis: length of multiturn pretraining data affects long context performance
- Run ablations for different dataset lengths to demonstrate the OOD generalisation problem

**b) Implications of OOD framing**
If we can establish long-context-as-OOD, it opens the door for:
1. Ways to apply OOD methods to LLMs — arguably underexplored / not considered relevant
2. New axes of generalisation — if you can improve long context by training on longer context, can you do this for other things?

### 2. Training Temperature → Inference Effects

Separate but related idea: test the effect of pretraining at different temperatures and downstream effects at inference.

Related discussion (Raj Dabre, Feb 18):
> "During transformer training, suppose you divide the logits with a temperature coefficient T>1, before applying the softmax function. What do you think will happen to the probability distribution after training finishes?"

Minh's take:
> The basic answer is inference distribution has lower entropy, but the more interesting answer is nobody has tested generalisation effects of *lower* training temperature on large SOTA frontier models.

---

## References

- [Min-P paper (ICLR 2025 Oral)](https://arxiv.org/abs/2407.01082) — Minh is lead author
- [Raj Dabre tweet](https://x.com/prajdabre/status/2024245247459676376) — training temperature question
