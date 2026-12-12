---
type: paper
provenance: external-literature
paper_id: PPR-DOI-05BC9F93D84D0A9C
title: "Dynamic Model Predictive Shielding for Provably Safe Reinforcement Learning"
authors: ["Arko Banerjee", "Kia Rahmani", "Joydeep Biswas", "Isil Dillig"]
year: 2024
doi: "10.48550/arxiv.2405.13863"
doi_type: arxiv-repository-doi
arxiv: "2405.13863v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2405.13863"
latest_url: "https://arxiv.org/abs/2405.13863"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
arxiv_comment: "Presented at Neurips 2024"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF"
reported_venue: "NeurIPS 2024"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "f45a113bbeecbf446f0a79a9673d03fc56f7ea8d28b006ebedc5771cbc52c9b7"
arxiv_abs_html_sha256: "c696f54e9dfcc7903f388e62875c9ed35ab71af1b1e7fa134468fdcabd72f9dc"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Dynamic Model Predictive Shielding for Provably Safe Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2405.13863v2` (published 2024-05-22, updated 2024-12-20; live abs label `v2`; primary category `cs.AI`).
- **Sweep track:** Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF (NeurIPS 2024).
- **arXiv comment:** Presented at Neurips 2024
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Among approaches for provably safe reinforcement learning, Model Predictive Shielding (MPS) has proven effective at complex tasks in continuous, high-dimensional state spaces, by leveraging a backup policy to ensure safety when the learned policy attempts to take risky actions. However, while MPS can ensure safety both during and after training, it often hinders task progress due to the conservative and task-oblivious nature of backup policies. This paper introduces Dynamic Model Predictive Shielding (DMPS), which optimizes reinforcement learning objectives while maintaining provable safety. DMPS employs a local planner to dynamically select safe recovery actions that maximize both short-term progress as well as long-term rewards. Crucially, the planner and the neural policy play a synergistic role in DMPS. When planning recovery actions for ensuring safety, the planner utilizes the neural policy to estimate long-term rewards, allowing it to observe beyond its short-term planning horizon. Conversely, the neural policy under training learns from the recovery plans proposed by the planner, converging to policies that are both high-performing and safe in practice. This approach guarantees safety during and after training, with bounded recovery regret that decreases exponentially with planning horizon depth. Experimental results demonstrate that DMPS converges to policies that rarely require shield interventions after training and achieve higher rewards compared to several state-of-the-art baselines.

## Triage summary (abstract-level; NOT full-text audited)

- Dynamic Model Predictive Shielding for provably safe RL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
