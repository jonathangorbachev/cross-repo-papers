---
type: paper
provenance: external-literature
paper_id: PPR-DOI-96CB13BE5A24C1BE
title: "Beyond Fixed Tasks: Unsupervised Environment Design for Task-Level Pairs"
authors: ["Daniel Furelos-Blanco", "Charles Pert", "Frederik Kelbel", "Alex F. Spies", "Alessandra Russo", "Michael Dennis"]
year: 2025
doi: "10.48550/arxiv.2511.12706"
doi_type: arxiv-repository-doi
arxiv: "2511.12706v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2511.12706"
latest_url: "https://arxiv.org/abs/2511.12706"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
arxiv_comment: "Extended version of paper accepted for publication at the 40th AAAI Conference on Artificial Intelligence (AAAI)"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "ATLAS (Task-Level UED)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "f5e6e49323e1bd34d604a80a352faa05fed0f6e1534f90ac671311f05fd240c9"
arxiv_abs_html_sha256: "8c6a026b7c5f8ac9d756260e114ec38460b24b95bb30ee4d18741913bcbeddfb"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Beyond Fixed Tasks: Unsupervised Environment Design for Task-Level Pairs

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2511.12706v2` (published 2025-11-16, updated 2025-12-29; live abs label `v2`; primary category `cs.LG`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`ATLAS (Task-Level UED)`).
- **arXiv comment:** Extended version of paper accepted for publication at the 40th AAAI Conference on Artificial Intelligence (AAAI)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Training general agents to follow complex instructions (tasks) in intricate environments (levels) remains a core challenge in reinforcement learning. Random sampling of task-level pairs often produces unsolvable combinations, highlighting the need to co-design tasks and levels. While unsupervised environment design (UED) has proven effective at automatically designing level curricula, prior work has only considered a fixed task. We present ATLAS (Aligning Tasks and Levels for Autocurricula of Specifications), a novel method that generates joint autocurricula over tasks and levels. Our approach builds upon UED to automatically produce solvable yet challenging task-level pairs for policy training. To evaluate ATLAS and drive progress in the field, we introduce an evaluation suite that models tasks as reward machines in Minigrid levels. Experiments demonstrate that ATLAS vastly outperforms random sampling approaches, particularly when sampling solvable pairs is unlikely. We further show that mutations leveraging the structure of both tasks and levels accelerate convergence to performant policies.

## Triage summary (abstract-level; NOT full-text audited)

- Jointly designs reward-machine task specifications and environment layouts to avoid unsolvable task-level mismatches.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
