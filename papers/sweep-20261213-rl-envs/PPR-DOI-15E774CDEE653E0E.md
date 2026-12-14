---
type: paper
provenance: external-literature
paper_id: PPR-DOI-15E774CDEE653E0E
title: "WebWorld: A Large-Scale World Model for Web Agent Training"
authors: ["Zikai Xiao", "Jianhong Tu", "Chuhang Zou", "Yuxin Zuo", "Zhi Li", "Peng Wang", "Bowen Yu", "Fei Huang", "Junyang Lin", "Zuozhu Liu"]
year: 2026
doi: "10.48550/arxiv.2602.14721"
doi_type: arxiv-repository-doi
arxiv: "2602.14721v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2602.14721"
latest_url: "https://arxiv.org/abs/2602.14721"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C4: Env Infrastructure, RLVR Stacks & World Models"
short_label: "WebWorld"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "0558dae21091c52ef7da6d6b98f19850bcafd4ad919e30a97eee42493951c548"
arxiv_abs_html_sha256: "cd318d0f22f51e898b1d9b06524fa3258b2468e3d76e26f5d41842a80de7630d"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# WebWorld: A Large-Scale World Model for Web Agent Training

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.14721v1` (published 2026-02-16, updated 2026-02-16; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C4: Env Infrastructure, RLVR Stacks & World Models (`WebWorld`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Web agents require massive trajectories to generalize, yet real-world training is constrained by network latency, rate limits, and safety risks. We introduce \textbf{WebWorld} series, the first open-web simulator trained at scale. While existing simulators are restricted to closed environments with thousands of trajectories, WebWorld leverages a scalable data pipeline to train on 1M+ open-web interactions, supporting reasoning, multi-format data, and long-horizon simulations of 30+ steps. For intrinsic evaluation, we introduce WebWorld-Bench with dual metrics spanning nine dimensions, where WebWorld achieves simulation performance comparable to Gemini-3-Pro. For extrinsic evaluation, Qwen3-14B trained on WebWorld-synthesized trajectories improves by +9.2\% on WebArena, reaching performance comparable to GPT-4o. WebWorld enables effective inference-time search, outperforming GPT-5 as a world model. Beyond web simulation, WebWorld exhibits cross-domain generalization to code, GUI, and game environments, providing a replicable recipe for world model construction.

## Triage summary (abstract-level; NOT full-text audited)

- Large-scale web world model for reproducible, high-throughput multi-turn web agent RL training.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
