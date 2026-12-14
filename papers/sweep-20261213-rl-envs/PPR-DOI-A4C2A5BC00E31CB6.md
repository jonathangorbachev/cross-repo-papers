---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A4C2A5BC00E31CB6
title: "WebGym: Scaling Training Environments for Visual Web Agents with Realistic Tasks"
authors: ["Hao Bai", "Alexey Taymanov", "Tong Zhang", "Aviral Kumar", "Spencer Whitehead"]
year: 2026
doi: "10.48550/arxiv.2601.02439"
doi_type: arxiv-repository-doi
arxiv: "2601.02439v6"
arxiv_version: v6
url: "https://doi.org/10.48550/arxiv.2601.02439"
latest_url: "https://arxiv.org/abs/2601.02439"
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
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
arxiv_comment: "Completed acknowledgements"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "WebGym"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "7a2043af6865e053c582408c475bc1095cfeb04f789dacfca81fc3262b4454a1"
arxiv_abs_html_sha256: "91160e5acc3c2b76e0082ff03f490a85a6779f0a6229e876e3e47997136cad8b"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# WebGym: Scaling Training Environments for Visual Web Agents with Realistic Tasks

> **Verification boundary:** identity, ordered listed authors, year, current version (`v6`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2601.02439v6` (published 2026-01-05, updated 2026-05-02; live abs label `v6`; primary category `cs.LG`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`WebGym`).
- **arXiv comment:** Completed acknowledgements
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We present WebGym, the largest-to-date open-source environment for training realistic visual web agents. Real websites are non-stationary and diverse, making artificial or small-scale task sets insufficient for robust policy learning. WebGym contains nearly 300,000 tasks with rubric-based evaluations across diverse, real-world websites and difficulty levels. We train agents with a simple reinforcement learning (RL) recipe, which trains on the agent's own interaction traces (rollouts), using task rewards as feedback to guide learning. To enable scaling RL, we speed up sampling of trajectories in WebGym by developing a high-throughput asynchronous rollout system, designed specifically for web agents. Our system achieves a 4-5x rollout speedup compared to naive implementations. Second, we scale the task set breadth, depth, and size, which results in continued performance improvement. Fine-tuning a strong base vision-language model, Qwen-3-VL-8B-Instruct, on WebGym results in an improvement in success rate on an out-of-distribution test set from 26.2% to 42.9%, significantly outperforming agents based on proprietary models such as GPT-4o and GPT-5-Thinking that achieve 27.1% and 29.8%, respectively. This improvement is substantial because our test set consists only of tasks on websites never seen during training, unlike many other prior works on training visual web agents.

## Triage summary (abstract-level; NOT full-text audited)

- Scales visual web-agent RL to ~300K rubric-evaluated tasks over live websites via high-throughput async rollouts.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
