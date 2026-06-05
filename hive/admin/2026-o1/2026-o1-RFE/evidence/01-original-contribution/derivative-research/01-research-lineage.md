# Research Lineage (summary)

> **Min-p is cited by ~113 papers as of January 2026, and has spawned named descendant methods (Top-nσ, Min-k). The citation pattern — including ICML-accepted papers using Min-p as a dependency, peer-reviewed successor methods, and citations from major industrial labs — confirms Min-p's integration into the research canon.**

## Key examples (see other files in this folder for detail)

- **`02-paprika-cmu-icml.md`** — CMU's Paprika (ICML 2025) uses Min-p as a core dependency for training data generation
- **`03-meta-diverse-preference-optimization.md`** — Meta AI (FAIR) paper cites Min-p as a reference method
- **`04-top-n-sigma-acl.md`** — Top-nσ (ACL 2025) is a peer-reviewed direct successor to Min-p
- **`05-citation-breadth-summary.md`** — Full citation pattern summary; ~113 citing papers across ICML, ICLR, NeurIPS, ACL venues

## Named descendant methods (all citing Min-p as the antecedent)
- **Top-nσ** (ACL 2025): logit-space extension of Min-p's dynamic-truncation design
- **Min-k Sampling** (arXiv 2604.11012, April 2026 — post-cutoff but signals lineage)
- **Top-H Decoding** (NeurIPS 2025 poster): positioned as SoTA alternative to Min-p, explicitly compared

## Why this matters for the RFE
USCIS criterion: *"Evidence that the beneficiary's findings in the field... have already significantly influenced the field as a whole."*

Methods that get named descendants (the Top-n, Min-k pattern) have become the reference standard in their category. Papers with Min-p as a *dependency* (not just a citation) are the strongest form of methodological influence — the field is building on Min-p, not just referencing it.

## Note on adversarial literature
A follow-up ICLR 2026 submission (openreview.net/pdf?id=c2ozZYoZFd) takes Min-p as its case study subject for a rebuttal on methodology. Academic fields do not write dedicated case-study rebuttals of unimportant papers — the existence of the rebuttal itself is evidence of prominence. The rebuttal's opening framing: *"a high-visibility ICLR 2025 Oral paper."*

## Verification for USCIS
- Semantic Scholar citation list: https://api.semanticscholar.org/graph/v1/paper/arXiv:2407.01082/citations
- Google Scholar: search "Turning Up the Heat: Min-p Sampling"
