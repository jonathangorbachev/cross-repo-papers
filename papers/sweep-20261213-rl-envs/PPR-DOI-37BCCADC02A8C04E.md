---
type: paper
provenance: external-literature
paper_id: PPR-DOI-37BCCADC02A8C04E
title: "PACE: Parameter Change for Unsupervised Environment Design"
authors: ["Fang Yuan", "Quanjun Yin", "Siqi Shen", "Yuxiang Xie", "Junqiang Yang", "Long Qin", "Junjie Zeng", "Qinglun Li"]
year: 2026
doi: "10.48550/arxiv.2605.01358"
doi_type: arxiv-repository-doi
arxiv: "2605.01358v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2605.01358"
latest_url: "https://arxiv.org/abs/2605.01358"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "PACE"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "d6e348d8d4a461dca93cbd3a2b81de5bed86578b14cdffa7ee08deadce239565"
arxiv_abs_html_sha256: "21100c1c035a02063255f98bc41b582d19d58a488e0ad040f1366a54b0295d43"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# PACE: Parameter Change for Unsupervised Environment Design

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.01358v1` (published 2026-05-02, updated 2026-05-02; live abs label `v1`; primary category `cs.LG`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`PACE`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Unsupervised Environment Design (UED) offers a promising paradigm for improving reinforcement learning generalization by adaptively shaping training environments, but it requires reliable environment evaluation to remain effective. However, existing UED methods evaluate environments using indirect proxy signals such as regret, value-based errors, or Monte Carlo, which suffer from bias, high variance, or substantial computational overhead and fail to reflect agent realized learning progress. To address these limitations, we propose Parameter Change Environment Design (PACE), which evaluates an environment through the policy parameter change induced by training on that environment, directly grounding environment selection in realized learning progress. Specifically, PACE assigns environment value using a first-order approximation of the policy optimization objective, where the improvement induced by an environment is proportional to the squared L2 norm of the corresponding parameter update, enabling low-variance and computation-efficient evaluation without additional rollouts. Experiments on MiniGrid and Craftax show that PACE consistently outperforms established UED baselines, achieving higher IQM and smaller Optimality Gap on OOD evaluations, including an IQM of 96.4% and an Optimality Gap of 17.2% on MiniGrid.

## Triage summary (abstract-level; NOT full-text audited)

- Scores candidate UED environments by approximated policy parameter change rather than noisy regret/TD proxies.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
