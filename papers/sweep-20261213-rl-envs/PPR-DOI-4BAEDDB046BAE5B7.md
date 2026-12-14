---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4BAEDDB046BAE5B7
title: "Beyond Pass@1: Self-Play with Variational Problem Synthesis Sustains RLVR"
authors: ["Xiao Liang", "Zhongzhi Li", "Yeyun Gong", "Yelong Shen", "Ying Nian Wu", "Zhijiang Guo", "Weizhu Chen"]
year: 2025
doi: "10.48550/arxiv.2508.14029"
doi_type: arxiv-repository-doi
arxiv: "2508.14029v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2508.14029"
latest_url: "https://arxiv.org/abs/2508.14029"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "SvS (Beyond Pass@1)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "ca35e0fbc42e9355490ddc4654414a699ee966a31a93fc8b686708be7ae2a098"
arxiv_abs_html_sha256: "8b4399c4e3a451fb17ae66e00c6aefc5c81b12a0b0030d74c2f06802ec8ea0cb"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Beyond Pass@1: Self-Play with Variational Problem Synthesis Sustains RLVR

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2508.14029v4` (published 2025-08-19, updated 2025-12-13; live abs label `v4`; primary category `cs.CL`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`SvS (Beyond Pass@1)`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement Learning with Verifiable Rewards (RLVR) has recently emerged as a key paradigm for post-training Large Language Models (LLMs), particularly for complex reasoning tasks. However, vanilla RLVR training has been shown to improve Pass@1 performance at the expense of policy entropy, leading to reduced generation diversity and limiting the Pass@k performance, which typically represents the upper bound of LLM reasoning capability. In this paper, we systematically analyze the policy's generation diversity from the perspective of training problems and find that augmenting and updating training problems helps mitigate entropy collapse during training. Based on these observations, we propose an online Self-play with Variational problem Synthesis (SvS) strategy for RLVR training, which uses the policy's correct solutions to synthesize variational problems while ensuring their reference answers remain identical to the originals. This self-improving strategy effectively maintains policy entropy during training and substantially improves Pass@k compared with standard RLVR, sustaining prolonged improvements and achieving absolute gains of 18.3% and 22.8% in Pass@32 performance on the competition-level AIME24 and AIME25 benchmarks, as well as on code generation tasks. Experiments on 12 reasoning benchmarks across varying model sizes from 3B to 32B consistently demonstrate the generalizability and robustness of SvS.

## Triage summary (abstract-level; NOT full-text audited)

- Self-play variational problem synthesis preserving verifiable answers to prevent policy entropy collapse in RLVR.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
