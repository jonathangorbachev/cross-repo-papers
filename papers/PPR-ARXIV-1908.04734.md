---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-1908.04734
title: "Reward Tampering Problems and Solutions in Reinforcement Learning: A Causal Influence Diagram Perspective"
authors: ["Tom Everitt", "Marcus Hutter", "Ramana Kumar", "Victoria Krakovna"]
year: 2019
doi: null
arxiv: "1908.04734v5"
url: "https://arxiv.org/abs/1908.04734v5"
latest_url: "https://arxiv.org/abs/1908.04734"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
source_paths: ["https://export.arxiv.org/api/query?id_list=1908.04734", "https://arxiv.org/abs/1908.04734v5", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [43, 66, 360]
plan_sections: ["2. Taxonomy: five distinct phenomena that get conflated", "3. Chronological key-literature table / 3.1 Foundations and baselines (classical safety, safe RL, specification)", "6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Reward Tampering Problems and Solutions in Reinforcement Learning: A Causal Influence Diagram Perspective

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> Can humans get arbitrarily capable reinforcement learning (RL) agents to do their bidding? Or will sufficiently capable RL agents always find ways to bypass their intended objectives by shortcutting their reward signal? This question impacts how far RL can be scaled, and whether alternative paradigms must be developed in order to build safe artificial general intelligence. In this paper, we study when an RL agent has an instrumental goal to tamper with its reward process, and describe design principles that prevent instrumental goals for two different types of reward tampering (reward function tampering and RF-input tampering). Combined, the design principles can prevent both types of reward tampering from being instrumental goals. The analysis benefits from causal influence diagrams to provide intuitive yet precise formalizations.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 43, 66, 360
- Plan link labels: Reward tampering / causal influence diagrams; Reward Tampering Problems and Solutions; arXiv:1908.04734
- Plan sections: 2. Taxonomy: five distinct phenomena that get conflated; 3. Chronological key-literature table / 3.1 Foundations and baselines (classical safety, safe RL, specification); 6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program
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

- Versioned abstract: https://arxiv.org/abs/1908.04734v5
- PDF: https://arxiv.org/pdf/1908.04734v5
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=1908.04734
- Published: `2019-08-13T16:50:00Z`; updated: `2021-03-26T11:13:59Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 43, 66, 360, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
