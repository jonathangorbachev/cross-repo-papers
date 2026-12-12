---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2310.12567
title: "Safety-Gymnasium: A Unified Safe Reinforcement Learning Benchmark"
authors: ["Jiaming Ji", "Borong Zhang", "Jiayi Zhou", "Xuehai Pan", "Weidong Huang", "Ruiyang Sun", "Yiran Geng", "Yifan Zhong", "Juntao Dai", "Yaodong Yang"]
year: 2023
doi: null
arxiv: "2310.12567v3"
url: "https://arxiv.org/abs/2310.12567v3"
latest_url: "https://arxiv.org/abs/2310.12567"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=2310.12567", "https://arxiv.org/abs/2310.12567v3", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [70, 335, 372]
plan_sections: ["3. Chronological key-literature table / 3.1 Foundations and baselines (classical safety, safe RL, specification)", "6. Experiment ladder / Ladder B — Publication-grade causal benchmark: **HARM-ATTRIB**", "7. Recommended starting stack"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Safety-Gymnasium: A Unified Safe Reinforcement Learning Benchmark

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Artificial intelligence (AI) systems possess significant potential to drive societal progress. However, their deployment often faces obstacles due to substantial safety concerns. Safe reinforcement learning (SafeRL) emerges as a solution to optimize policies while simultaneously adhering to multiple constraints, thereby addressing the challenge of integrating reinforcement learning in safety-critical scenarios. In this paper, we present an environment suite called Safety-Gymnasium, which encompasses safety-critical tasks in both single and multi-agent scenarios, accepting vector and vision-only input. Additionally, we offer a library of algorithms named Safe Policy Optimization (SafePO), comprising 16 state-of-the-art SafeRL algorithms. This comprehensive library can serve as a validation tool for the research community. By introducing this benchmark, we aim to facilitate the evaluation and comparison of safety performance, thus fostering the development of reinforcement learning for safer, more reliable, and responsible real-world applications. The website of this project can be accessed at https://sites.google.com/view/safety-gymnasium.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 70, 335, 372
- Plan link labels: Safety-Gymnasium; NeurIPS 2023; Safety-Gymnasium + SafePO with 16 algorithms
- Plan sections: 3. Chronological key-literature table / 3.1 Foundations and baselines (classical safety, safe RL, specification); 6. Experiment ladder / Ladder B — Publication-grade causal benchmark: **HARM-ATTRIB**; 7. Recommended starting stack
- Corpus snapshot used for discovery: `corpus-7ca780b83ff718e813410163`

The labels and placement above report how the source plan uses the paper. They are not independently verified paper findings.

## System and setting

Not independently extracted beyond the author-reported abstract.

## Empirical findings

No atomic external claim note has been created. Numerical, causal, or comparative claims remain ineligible for load-bearing synthesis until checked against the immutable full text.

## Methods and controls

Pending full-text extraction.

## Boundary conditions

This identity record establishes discoverability and plan membership, not proposition-level comparability, scientific independence, or external consensus.

## Limitations

Metadata-level curation cannot verify intervention fidelity, comparator adequacy, uncertainty, effect sizes, or research-group and dataset lineage.

## Exact source locations

- Versioned abstract: https://arxiv.org/abs/2310.12567v3
- PDF: https://arxiv.org/pdf/2310.12567v3
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2310.12567
- Published: `2023-10-19T08:19:28Z`; updated: `2024-10-06T15:42:14Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 70, 335, 372, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

## Related work

- [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903|Robot Safety and Harm Attribution Literature from the 2026-09-03 Plan]]

## Extraction audit

- [x] Metadata verified against the official arXiv API
- [x] Versioned arXiv identity recorded
- [ ] DOI alias verified through Crossref
- [x] Author abstract copied from the API
- [x] Source-plan occurrence bound by line and SHA-256
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
