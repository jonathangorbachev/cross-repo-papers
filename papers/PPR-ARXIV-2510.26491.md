---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2510.26491
title: "Data-Efficient RLVR via Off-Policy Influence Guidance"
authors: ["Erle Zhu", "Dazhi Jiang", "Yuan Wang", "Xujun Li", "Jiale Cheng", "Yuxian Gu", "Yilin Niu", "Aohan Zeng", "Jie Tang", "Minlie Huang", "Hongning Wang"]
year: 2025
doi: null
arxiv: "2510.26491v2"
url: "https://arxiv.org/abs/2510.26491v2"
latest_url: "https://arxiv.org/abs/2510.26491"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2510.26491", "https://arxiv.org/abs/2510.26491v2", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map]
---

# Data-Efficient RLVR via Off-Policy Influence Guidance

> **Verification boundary:** arXiv identity, latest version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Data selection is a critical aspect of Reinforcement Learning with Verifiable Rewards (RLVR) for enhancing the reasoning capabilities of large language models (LLMs). Current data selection methods are largely heuristic-based, lacking theoretical guarantees and generalizability. This work proposes a theoretically-grounded approach using influence functions to estimate the contribution of each data point to the learning objective. To overcome the prohibitive computational cost of policy rollouts required for online influence estimation, we introduce an off-policy influence estimation method that efficiently approximates data influence using pre-collected offline trajectories. Furthermore, to manage the high-dimensional gradients of LLMs, we employ sparse random projection to reduce dimensionality and improve storage and computation efficiency. Leveraging these techniques, we develop \textbf{C}urriculum \textbf{R}L with \textbf{O}ff-\textbf{P}olicy \text{I}nfluence guidance (\textbf{CROPI}), a multi-stage RL framework that iteratively selects the most influential data for the current policy. Experiments on models up to 7B parameters demonstrate that CROPI significantly accelerates training. On a 1.5B model, it achieves a 2.66x step-level acceleration while using only 10\% of the data per stage compared to full-dataset training. Our results highlight the substantial potential of influence-based data selection for efficient RLVR.

## Inclusion in the authoritative learnability map

- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Source line occurrences: 391
- Numbered method rows: none; expansion/prose reference
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

## Pipeline placement

See [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]. The placement there is a triage judgment based on verified metadata/abstract plus the existing source-map description; it is not a substitute for a full-text claim audit.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical or causal claims remain ineligible for load-bearing synthesis until checked against the versioned paper.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This identity record establishes discoverability and source-map membership, not proposition-level comparability with 9D experiments.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, independence, or downstream outcome claims.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2510.26491v2
- PDF: https://arxiv.org/pdf/2510.26491v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2510.26491
- Published: `2025-10-30T13:40:52Z`; updated: `2026-04-15T04:43:06Z`


## Related work

- [[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902|Learnability Literature by Pipeline Layer]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [x] Author abstract copied from the API
- [x] Authoritative learnability source occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
