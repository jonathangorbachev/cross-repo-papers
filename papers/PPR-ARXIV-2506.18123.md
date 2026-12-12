---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2506.18123
title: "RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies"
authors: ["Pranav Atreya", "Karl Pertsch", "Tony Lee", "Moo Jin Kim", "Arhan Jain", "Artur Kuramshin", "Clemens Eppner", "Cyrus Neary", "Edward Hu", "Fabio Ramos", "Jonathan Tremblay", "Kanav Arora", "Kirsty Ellis", "Luca Macesanu", "Marcel Torne Villasevil", "Matthew Leonard", "Meedeum Cho", "Ozgur Aslan", "Shivin Dass", "Jie Wang", "William Reger", "Xingfang Yuan", "Xuning Yang", "Abhishek Gupta", "Dinesh Jayaraman", "Glen Berseth", "Kostas Daniilidis", "Roberto Martin-Martin", "Youngwoon Lee", "Percy Liang", "Chelsea Finn", "Sergey Levine"]
year: 2025
doi: null
arxiv: "2506.18123v2"
url: "https://arxiv.org/abs/2506.18123v2"
latest_url: "https://arxiv.org/abs/2506.18123"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
source_paths: ["https://export.arxiv.org/api/query?id_list=2506.18123", "https://arxiv.org/abs/2506.18123v2", "/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
metadata_verified_on: 2026-09-02
created_from_corpus: corpus-7ca780b83ff718e813410163
learnability_source_sha256: "c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984"
pipeline_map: "[[SYN-LEARNABILITY-PIPELINE-LAYER-MAP-20260902]]"
tags: [paper, external-literature, learnability, pipeline-map]
---

# RoboArena: Distributed Real-World Evaluation of Generalist Robot Policies

> **Verification boundary:** arXiv identity, latest version, authors, categories, and abstract were checked through the official API. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Comprehensive, unbiased, and comparable evaluation of modern generalist policies is uniquely challenging: existing approaches for robot benchmarking typically rely on heavy standardization, either by specifying fixed evaluation tasks and environments, or by hosting centralized ''robot challenges'', and do not readily scale to evaluating generalist policies across a broad range of tasks and environments. In this work, we propose RoboArena, a new approach for scalable evaluation of generalist robot policies in the real world. Instead of standardizing evaluations around fixed tasks, environments, or locations, we propose to crowd-source evaluations across a distributed network of evaluators. Importantly, evaluators can freely choose the tasks and environments they evaluate on, enabling easy scaling of diversity, but they are required to perform double-blind evaluations over pairs of policies. Then, by aggregating preference feedback from pairwise comparisons across diverse tasks and environments, we can derive a ranking of policies. We instantiate our approach across a network of evaluators at seven academic institutions using the DROID robot platform. Through more than 600 pairwise real-robot evaluation episodes across seven generalist policies, we demonstrate that our crowd-sourced approach can more accurately rank the performance of existing generalist policies than conventional, centralized evaluation approaches, while being more scalable, resilient, and trustworthy. We open our evaluation network to the community and hope that it can enable more accessible comparisons of generalist robot policies.

## Inclusion in the authoritative learnability map

- Source: `/Users/jonathangorbachev/dev/9d-learnability-integration/foundations/lit.md`
- Newline-inclusive source SHA-256: `c4a91aefdc1042a112ca0c4fce0ce7a51ee21270a772a049b006f804c81a2984`
- Source line occurrences: 112, 351
- Numbered method rows: 37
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

- Versioned abstract: https://arxiv.org/abs/2506.18123v2
- PDF: https://arxiv.org/pdf/2506.18123v2
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2506.18123
- Published: `2025-06-22T18:13:31Z`; updated: `2025-11-29T22:53:38Z`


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
