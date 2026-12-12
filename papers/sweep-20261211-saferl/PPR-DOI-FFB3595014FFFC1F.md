---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FFB3595014FFFC1F
title: "Multi-Agent Constrained Policy Optimisation"
authors: ["Shangding Gu", "Jakub Grudzien Kuba", "Munning Wen", "Ruiqing Chen", "Ziyan Wang", "Zheng Tian", "Jun Wang", "Alois Knoll", "Yaodong Yang"]
year: 2021
doi: "10.48550/arxiv.2110.02793"
doi_type: arxiv-repository-doi
arxiv: "2110.02793v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2110.02793"
latest_url: "https://arxiv.org/abs/2110.02793"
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
categories: ["cs.AI", "cs.MA"]
primary_category: "cs.AI"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF"
reported_venue: "AAAI/JMLR"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "ba370f4221f1a6dbc4b67590b9b78b9926fc4db53187ed1b7d3497c7230c8e48"
arxiv_abs_html_sha256: "9daca6581fb70c13cf609bbe1524a4b45c9d0fc3e152a908fe73df233b69f8b7"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Multi-Agent Constrained Policy Optimisation

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2110.02793v2` (published 2021-10-06, updated 2022-02-10; live abs label `v2`; primary category `cs.AI`).
- **Sweep track:** Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF (AAAI/JMLR).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Developing reinforcement learning algorithms that satisfy safety constraints is becoming increasingly important in real-world applications. In multi-agent reinforcement learning (MARL) settings, policy optimisation with safety awareness is particularly challenging because each individual agent has to not only meet its own safety constraints, but also consider those of others so that their joint behaviour can be guaranteed safe. Despite its importance, the problem of safe multi-agent learning has not been rigorously studied; very few solutions have been proposed, nor a sharable testing environment or benchmarks. To fill these gaps, in this work, we formulate the safe MARL problem as a constrained Markov game and solve it with policy optimisation methods. Our solutions -- Multi-Agent Constrained Policy Optimisation (MACPO) and MAPPO-Lagrangian -- leverage the theories from both constrained policy optimisation and multi-agent trust region learning. Crucially, our methods enjoy theoretical guarantees of both monotonic improvement in reward and satisfaction of safety constraints at every iteration. To examine the effectiveness of our methods, we develop the benchmark suite of Safe Multi-Agent MuJoCo that involves a variety of MARL baselines. Experimental results justify that MACPO/MAPPO-Lagrangian can consistently satisfy safety constraints, meanwhile achieving comparable performance to strong baselines.

## Triage summary (abstract-level; NOT full-text audited)

- Multi-Agent Constrained Policy Optimisation (MACPO & MAPPO-Lagrangian) for SafeMARL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
