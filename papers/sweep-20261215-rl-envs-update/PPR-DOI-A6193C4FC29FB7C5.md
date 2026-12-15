---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A6193C4FC29FB7C5
title: "Beyond Uniform Rewards: Shaping Margins at Decision Boundaries for Group Relative Policy Optimization"
authors: ["Wenhao Dong", "Jiexiang Wang", "Lirong Gao", "Jinglei Chen", "Sheng Guo", "Xiao-Ping Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.20757"
doi_type: arxiv-repository-doi
arxiv: "2612.20757v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20757"
latest_url: "https://arxiv.org/abs/2612.20757"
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
github_repos: ["https://github.com/win521424/MARPO"]
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "MARPO"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b5d56e57700ecd17702d6fbd5168cfdee715549d96ce75b74f3a043743b951d5"
datacite_json_sha256: "0c0764d69117199eaf6afddf0c19c97e261e6d1ddb766e67c45410bdf62a9a60"
arxiv_abs_html_sha256: "cbd1f6221ee10e4398136fb7e0baa53beacd0d3dbd32f8f9113ed480adb24b1f"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Beyond Uniform Rewards: Shaping Margins at Decision Boundaries for Group Relative Policy Optimization

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.20757v1` (published 2026-12-13, updated 2026-12-13; live abs label `v1`; primary category `cs.LG`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`MARPO`).
- **Official GitHub repo (HTTP 200 verified 2026-12-15):** [https://github.com/win521424/MARPO](https://github.com/win521424/MARPO)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement Learning with Verifiable Rewards (RLVR) has emerged as an effective paradigm for eliciting reasoning capabilities in large language models (LLMs), yet its application to classification tasks with limited label spaces remains challenging. Existing RLVR methods either rely on binary correctness rewards, which provide insufficient discrimination among trajectories, or leverage likelihood-based rewards that optimize absolute confidence while ignoring the competition among candidate labels. To address this issue, we propose MARPO, a Margin-Aware Relative Policy Optimization framework that aligns reward optimization with the inherent decision process of classification tasks by explicitly modeling the relative advantage between the gold label and its top incorrect label. Specifically, MARPO introduces a margin-aware reward based on length-normalized token-level likelihood differences and further employs a margin-aware curriculum learning strategy that dynamically prioritizes challenging samples near the decision boundary for optimization. Extensive experiments across diverse classification benchmarks demonstrate that MARPO consistently outperforms existing RLVR approaches, achieving substantial improvements over standard GRPO and strong baselines, and validating the effectiveness of decision-aligned reward design for improving LLM reasoning on classification tasks.

## Triage summary (abstract-level; NOT full-text audited)

- Margin-aware RLVR reward modeling gold-vs-top-incorrect likelihood margins paired with a dynamic decision-boundary curriculum.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
