---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2207.10050
title: "Discriminator-Weighted Offline Imitation Learning from Suboptimal Demonstrations"
authors: ["Haoran Xu", "Xianyuan Zhan", "Honglei Yin", "Huiling Qin"]
year: 2022
doi: null
arxiv: "2207.10050v1"
url: "https://arxiv.org/abs/2207.10050v1"
latest_url: "https://arxiv.org/abs/2207.10050"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2207.10050", "https://arxiv.org/abs/2207.10050v1", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map]
---

# Discriminator-Weighted Offline Imitation Learning from Suboptimal Demonstrations

> **Verification boundary:** arXiv identity, latest version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> We study the problem of offline Imitation Learning (IL) where an agent aims to learn an optimal expert behavior policy without additional online environment interactions. Instead, the agent is provided with a supplementary offline dataset from suboptimal behaviors. Prior works that address this problem either require that expert data occupies the majority proportion of the offline dataset, or need to learn a reward function and perform offline reinforcement learning (RL) afterwards. In this paper, we aim to address the problem without additional steps of reward learning and offline RL training for the case when demonstrations contain a large proportion of suboptimal data. Built upon behavioral cloning (BC), we introduce an additional discriminator to distinguish expert and non-expert data. We propose a cooperation framework to boost the learning of both tasks, Based on this framework, we design a new IL algorithm, where the outputs of discriminator serve as the weights of the BC loss. Experimental results show that our proposed algorithm achieves higher returns and faster training speed compared to baseline algorithms.

## Inclusion in the authoritative learnability map

- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Source line occurrences: 98, 292, 371
- Numbered method rows: 23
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

- Versioned abstract: https://arxiv.org/abs/2207.10050v1
- PDF: https://arxiv.org/pdf/2207.10050v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2207.10050
- Published: `2022-07-20T17:29:04Z`; updated: `2022-07-20T17:29:04Z`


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
