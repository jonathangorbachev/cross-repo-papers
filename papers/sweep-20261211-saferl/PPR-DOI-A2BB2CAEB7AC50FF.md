---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A2BB2CAEB7AC50FF
title: "Safe In-Context Reinforcement Learning"
authors: ["Amir Moeini", "Minjae Kwon", "Alper Kamil Bozkurt", "Yuichi Motai", "Rohan Chandra", "Lu Feng", "Shangtong Zhang"]
year: 2025
doi: "10.48550/arxiv.2509.25582"
doi_type: arxiv-repository-doi
arxiv: "2509.25582v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2509.25582"
latest_url: "https://arxiv.org/abs/2509.25582"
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
arxiv_comment: "ICML 2026"
sweep_id: sweep-20261211-saferl
sweep_track: "Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference"
reported_venue: "ICML 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "ed65a95d6a832425c32c49b1448ef3a6e0709a5d92a6dd734e6fafe9f8e28d4b"
arxiv_abs_html_sha256: "3d041538aff027b034b59d960696fa3614a35b0ce953cea3a2ba539f62eb215b"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe In-Context Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2509.25582v4` (published 2025-09-29, updated 2026-07-23; live abs label `v4`; primary category `cs.LG`).
- **Sweep track:** Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference (ICML 2026).
- **arXiv comment:** ICML 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

In-context reinforcement learning (ICRL) is an emerging RL paradigm where an agent, after pretraining, can adapt to out-of-distribution test tasks without any parameter updates, instead relying on an expanding context of interaction history. While ICRL has shown impressive generalization, safety during this adaptation process remains unexplored, limiting its applicability in real-world deployments where test-time behavior is expected to be safe. In this work, we propose SCARED: Safe Contextual Adaptive Reinforcement via Exact-penalty Dual, the first method that promotes safe adaptation of ICRL under the constrained Markov decision process framework. During the parameter-update-free adaptation process, our agent not only maximizes the reward but also keeps the accumulated cost within a user-specified safety budget. We also demonstrate that the agent actively reacts to the safety budget; with a higher safety budget, the agent behaves more aggressively, and with a lower safety budget the agent behaves more conservatively. Across challenging benchmarks, SCARED consistently enables safe and robust in-context adaptation, outperforming existing ICRL and safe meta-RL baselines.

## Triage summary (abstract-level; NOT full-text audited)

- Safe In-Context Reinforcement Learning formulating CMDP safety during parameter-free OOD adaptation.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
