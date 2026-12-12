---
type: paper
provenance: external-literature
paper_id: PPR-ARXIV-2210.10760
title: "Scaling Laws for Reward Model Overoptimization"
authors: ["Leo Gao", "John Schulman", "Jacob Hilton"]
year: 2022
doi: null
arxiv: "2210.10760v1"
url: "https://arxiv.org/abs/2210.10760v1"
latest_url: "https://arxiv.org/abs/2210.10760"
identity_status: verified-arxiv
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
source_paths: ["https://export.arxiv.org/api/query?id_list=2210.10760", "https://arxiv.org/abs/2210.10760v1", "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"]
extraction_status: metadata-and-abstract-verified-full-text-not-read
collection_status: robot-safety-plan
plan_source: "/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md"
plan_source_sha256: "6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b"
plan_lines: [43, 69, 360]
plan_sections: ["2. Taxonomy: five distinct phenomena that get conflated", "3. Chronological key-literature table / 3.1 Foundations and baselines (classical safety, safe RL, specification)", "6. Experiment ladder / Ladder C — Long-term VLA continual / observational-learning safety program"]
local_candidate_registry: absent
metadata_verified_on: 2026-09-03
created_from_corpus: corpus-7ca780b83ff718e813410163
collection_source: "[[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]]"
tags: [paper, external-literature, robot-safety-plan]
---

# Scaling Laws for Reward Model Overoptimization

> **Verification boundary:** Identity, immutable arXiv version, authors, categories, DOI alias when present, and the author abstract were checked through primary metadata services. The full paper, tables, figures, methods, and reported results have not been independently extracted for this note.

## Contribution

### Author-reported abstract

> In reinforcement learning from human feedback, it is common to optimize against a reward model trained to predict human preferences. Because the reward model is an imperfect proxy, optimizing its value too much can hinder ground truth performance, in accordance with Goodhart's law. This effect has been frequently observed, but not carefully measured due to the expense of collecting human preference data. In this work, we use a synthetic setup in which a fixed "gold-standard" reward model plays the role of humans, providing labels used to train a proxy reward model. We study how the gold reward model score changes as we optimize against the proxy reward model using either reinforcement learning or best-of-$n$ sampling. We find that this relationship follows a different functional form depending on the method of optimization, and that in both cases its coefficients scale smoothly with the number of reward model parameters. We also study the effect on this relationship of the size of the reward model dataset, the number of reward model and policy parameters, and the coefficient of the KL penalty added to the reward in the reinforcement learning setup. We explore the implications of these empirical results for theoretical considerations in AI alignment.

## Inclusion in the robot-safety plan

- Apparent source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`
- Newline-inclusive source SHA-256: `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`
- Source line occurrences: 43, 69, 360
- Plan link labels: Scaling laws for reward model overoptimization; Scaling Laws for Reward Model Overoptimization; reward-model overoptimization scaling laws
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

- Versioned abstract: https://arxiv.org/abs/2210.10760v1
- PDF: https://arxiv.org/pdf/2210.10760v1
- API metadata/abstract: https://export.arxiv.org/api/query?id_list=2210.10760
- Published: `2022-10-19T17:56:10Z`; updated: `2022-10-19T17:56:10Z`
- Plan source: `/Users/jonathangorbachev/dev/9d-robot-safety/PLAN.md`, lines 43, 69, 360, SHA-256 `6d07d6f7dcda8ee0e0967231a9017e1e0c5756f578a9844a0a1bea42a5bce99b`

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
