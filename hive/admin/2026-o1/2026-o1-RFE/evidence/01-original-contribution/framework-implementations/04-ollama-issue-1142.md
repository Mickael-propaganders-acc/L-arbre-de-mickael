# Ollama — Min-p Integration (Issue #1142 + PRs #1825, #2013)

> **Ollama — the most widely used local LLM runner (90,000+ GitHub stars) — closed its Min-p feature-request issue on July 27, 2024, after integrating Min-p via merging community PRs. The closure was done personally by Ollama's founder and CEO.**

## URL
https://github.com/ollama/ollama/issues/1142

## Key facts
| | |
|---|---|
| Issue number | #1142 |
| Title | "Add support for llamacpp min_p sampler" |
| Closed by | @jmorganca (Ollama founder/CEO) |
| Closure date | July 27, 2024 |
| User reactions on issue | 👍 12, 👀 3 |
| Implementation PRs | #1825 (@Robitx), #2013 (@nathanpbell) |

## Why this matters for the RFE
Ollama is *the* dominant tool for local LLM deployment — 90,000+ stars. The Ollama founder personally closing the Min-p feature issue means the top decision-maker at the dominant local-LLM platform approved Min-p integration.

Min-p is available in Ollama as a `Modelfile` parameter. Unsloth's open-weight model releases (e.g., GLM-4.7-Flash, and their quantized serving of DeepSeek R1) specify Min-p values in their Ollama-compatible inference configurations.

## Verification for USCIS
Visit the issue URL above; view the two linked PRs for code-level evidence. Check Ollama's Modelfile documentation at ollama.com for the `min_p` parameter.
