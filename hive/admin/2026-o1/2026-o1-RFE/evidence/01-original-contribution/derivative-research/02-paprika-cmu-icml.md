# CMU / ICML 2025 — "Training a Generally Curious Agent" (Paprika) uses Min-p

> **Carnegie Mellon University researchers built their ICML 2025 paper on Min-p sampling as the core method for generating training data for their agent.**

## The headline fact
A team from Carnegie Mellon (including advisors *Russ Salakhutdinov*, *J. Zico Kolter*, and *Jeff Schneider*) used Min-p sampling as the sampling method for their ICML 2025 paper "Training a Generally Curious Agent" (Paprika). They specifically chose Min-p over alternatives and justified the choice by quoting Mr. Nguyen's paper's explanation of the method.

## The citation (verbatim from the paper)
> *"For data generation, we use Min-p sampling (Nguyen et al., 2024) with temperature 1.5 and Min-p parameter 0.3, as we saw that this setting consistently generated diverse training data that resulted in higher test-time accuracy."*

> *"We accomplish this by generating a large number of trajectories at a high temperature with Min-p sampling (Nguyen et al., 2024). Min-p sampling works by using an adaptive threshold p_scaled ∝ p_max, where p_max is the highest probability predicted by the model on the next token, to truncate the vocabulary to tokens that have a probability larger than p_scaled and sample from them — this enables us to generate diverse yet coherent trajectories at a higher temperature."*

## Why this matters
This is the highest tier of "implementation by others": a top-tier research group (CMU, major academic lab) chose Min-p as a *dependency* for their own published research, explained the method using Mr. Nguyen's paper, and specified exact parameters from it. The Paprika paper itself is at ICML 2025 (one of the top two ML conferences alongside ICLR).

## Key facts
- **Paper:** "Training a Generally Curious Agent" by Tajwar, Jiang, Thankaraj, Rahman, Kolter, Schneider, Salakhutdinov (CMU)
- **Venue:** ICML 2025 (Proceedings of Machine Learning Research vol 267)
- **arXiv:** https://arxiv.org/abs/2502.17543
- **Institution:** Carnegie Mellon University
- **Advisors/senior authors:** Russ Salakhutdinov (Distinguished Professor, previous Apple head of AI research), J. Zico Kolter (Distinguished Professor, Chief Scientist at Bosch), Jeff Schneider (Research Professor)
- **Use of Min-p:** Core method for training data generation and evaluation

## Date: Pre-cutoff ✓ (Feb 24, 2025 submission; ICML 2025 acceptance)
