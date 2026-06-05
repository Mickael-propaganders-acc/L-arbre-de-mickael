# llama.cpp — Min-p Integration (PR #3841), with Min-p as a *default-enabled* sampler

> **llama.cpp — the C/C++ inference library powering on-device and self-hosted LLM deployment globally (70,000+ GitHub stars) — integrated Min-p in October 2023. Min-p is a default-enabled sampler in llama.cpp's core sampling chain, with default value `min_p = 0.05`.**

## URL
https://github.com/ggerganov/llama.cpp/pull/3841

## Key facts
| | |
|---|---|
| PR number | #3841 |
| Merge date | October 2023 |
| Implementation | Native C++ `min_p` sampler in core sampling pipeline |
| Default value | `min_p = 0.05` (on by default) |

## The strongest adoption signal in the evidence package
Unlike frameworks where Min-p is optional, llama.cpp ships with Min-p *on by default* in its sampler chain. Direct quote from the llama.cpp CLI output:
> `sampler chain: logits -> logit-bias -> penalties -> dry -> top-k -> typical -> top-p -> min-p -> xtc -> temp-ext -> dist`
> `sampler params: top_k = 40, top_p = 0.950, min_p = 0.050, ...`

## Downstream reach
llama.cpp is the reference implementation for dozens of downstream projects, each of which inherits Min-p:
- Ollama (built on llama.cpp)
- LM Studio (uses llama.cpp internally)
- koboldcpp (fork of llama.cpp)
- llama-cpp-python
- IPEX-LLM (Intel's Intel-GPU-accelerated fork)
- Many model deployment platforms and inference services

## Note on attribution
Min-p first appeared in llama.cpp before Mr. Nguyen's academic paper. The informal community technique was implemented by other contributors. However, it was Mr. Nguyen's academic work — the rigorous evaluation against baselines, the mathematical formalization, the coordination with framework maintainers, and the ICLR Oral publication — that transformed Min-p from an informal community heuristic into a legitimized, citable, and broadly adopted academic contribution. Frameworks like HF Transformers, vLLM, SGLang, Unsloth all integrated Min-p *after* the academic paper gave them a citable reference.

## Verification for USCIS
Visit the PR URL above. Check llama.cpp's `common/common.h` for default `min_p` value. Unsloth's GLM-4.7-Flash model release notes (January 2026) explicitly document the `min_p = 0.05` default.
