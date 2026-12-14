---
type: paper
provenance: external-literature
paper_id: PPR-DOI-856FE280C40B2ECB
title: "Group Sequence Policy Optimization"
authors: ["Chujie Zheng", "Shixuan Liu", "Mingze Li", "Xiong-Hui Chen", "Bowen Yu", "Chang Gao", "Kai Dang", "Yuqiong Liu", "Rui Men", "An Yang", "Jingren Zhou", "Junyang Lin"]
year: 2025
doi: "10.48550/arxiv.2507.18071"
doi_type: arxiv-repository-doi
arxiv: "2507.18071v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2507.18071"
latest_url: "https://arxiv.org/abs/2507.18071"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "GSPO"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "b34bc9f3d2c3586c9da0f67bb0bb8f1213a281a1a4181295183a1182d05dcd48"
arxiv_abs_html_sha256: "0d6d6712bb5db92cd25f589a51d593802a0a396683aadd7916ac175fe80043ab"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Group Sequence Policy Optimization

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2507.18071v2` (published 2025-07-24, updated 2025-07-28; live abs label `v2`; primary category `cs.LG`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`GSPO`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This paper introduces Group Sequence Policy Optimization (GSPO), our stable, efficient, and performant reinforcement learning algorithm for training large language models. Unlike previous algorithms that adopt token-level importance ratios, GSPO defines the importance ratio based on sequence likelihood and performs sequence-level clipping, rewarding, and optimization. We demonstrate that GSPO achieves superior training efficiency and performance compared to the GRPO algorithm, notably stabilizes Mixture-of-Experts (MoE) RL training, and has the potential for simplifying the design of RL infrastructure. These merits of GSPO have contributed to the remarkable improvements in the latest Qwen3 models.

## Triage summary (abstract-level; NOT full-text audited)

- Replaces token-level importance ratios with sequence-level ratios/clipping to stabilize large-scale MoE RL.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
