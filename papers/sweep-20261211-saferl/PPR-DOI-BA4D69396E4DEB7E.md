---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BA4D69396E4DEB7E
title: "SafeDreamer: Safe Reinforcement Learning with World Models"
authors: ["Weidong Huang", "Jiaming Ji", "Chunhe Xia", "Borong Zhang", "Yaodong Yang"]
year: 2023
doi: "10.48550/arxiv.2307.07176"
doi_type: arxiv-repository-doi
arxiv: "2307.07176v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2307.07176"
latest_url: "https://arxiv.org/abs/2307.07176"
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
categories: ["cs.LG", "cs.AI", "cs.CV"]
primary_category: "cs.LG"
arxiv_comment: "ICLR 2024"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF"
reported_venue: "ICLR 2024"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "7ece265cd7d88d2643a79f15ba2c7c8712fd76238e49f096438e5e80447895bb"
arxiv_abs_html_sha256: "e19a3de4b156b68b44d82bbcd316d90fe7e3f8eecdd5f2f7803925517c7a782f"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# SafeDreamer: Safe Reinforcement Learning with World Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2307.07176v3` (published 2023-07-14, updated 2024-08-07; live abs label `v3`; primary category `cs.LG`).
- **Sweep track:** Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF (ICLR 2024).
- **arXiv comment:** ICLR 2024
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

The deployment of Reinforcement Learning (RL) in real-world applications is constrained by its failure to satisfy safety criteria. Existing Safe Reinforcement Learning (SafeRL) methods, which rely on cost functions to enforce safety, often fail to achieve zero-cost performance in complex scenarios, especially vision-only tasks. These limitations are primarily due to model inaccuracies and inadequate sample efficiency. The integration of the world model has proven effective in mitigating these shortcomings. In this work, we introduce SafeDreamer, a novel algorithm incorporating Lagrangian-based methods into world model planning processes within the superior Dreamer framework. Our method achieves nearly zero-cost performance on various tasks, spanning low-dimensional and vision-only input, within the Safety-Gymnasium benchmark, showcasing its efficacy in balancing performance and safety in RL tasks. Further details can be found in the code repository: \url{https://github.com/PKU-Alignment/SafeDreamer}.

## Triage summary (abstract-level; NOT full-text audited)

- SafeDreamer integrating Lagrangian planning and world-model imagination for vision-based SafeRL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
