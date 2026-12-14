---
type: paper
provenance: external-literature
paper_id: PPR-DOI-02C3CC7C50AD6D44
title: "SPICE: Self-Play In Corpus Environments Improves Reasoning"
authors: ["Bo Liu", "Chuanyang Jin", "Seungone Kim", "Weizhe Yuan", "Wenting Zhao", "Ilia Kulikov", "Xian Li", "Sainbayar Sukhbaatar", "Jack Lanchantin", "Jason Weston"]
year: 2025
doi: "10.48550/arxiv.2510.24684"
doi_type: arxiv-repository-doi
arxiv: "2510.24684v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2510.24684"
latest_url: "https://arxiv.org/abs/2510.24684"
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
short_label: "SPICE"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b7e47e87145f351a7a75d8e72c784c07c932475dd7b1459cb45ea08323823f11"
datacite_json_sha256: "210b12027104e5d9ad3cb40c2cc01ba85bce958162377da0f867bfb6a4e41db2"
arxiv_abs_html_sha256: "178941b8f6296a1b7e9c87503e10aff2c7cd94c0ec2bc1857e697f07d21584f4"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SPICE: Self-Play In Corpus Environments Improves Reasoning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2510.24684v1` (published 2025-10-28, updated 2025-10-28; live abs label `v1`; primary category `cs.CL`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`SPICE`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Self-improving systems require environmental interaction for continuous adaptation. We introduce SPICE (Self-Play In Corpus Environments), a reinforcement learning framework where a single model acts in two roles: a Challenger that mines documents from a large corpus to generate diverse reasoning tasks, and a Reasoner that solves them. Through adversarial dynamics, the Challenger creates an automatic curriculum at the frontier of the Reasoner's capability, while corpus grounding provides the rich, near-inexhaustible external signal necessary for sustained improvement. Unlike existing ungrounded self-play methods that offer more limited benefits, SPICE achieves consistent gains across mathematical (+8.9%) and general reasoning (+9.8%) benchmarks on multiple model families. Our analysis reveals how document grounding is a key ingredient in SPICE to continuously generate its own increasingly challenging goals and achieve them, enabling sustained self-improvement.

## Triage summary (abstract-level; NOT full-text audited)

- Corpus-grounded Challenger-Reasoner self-play preventing closed-loop hallucination via unbounded raw-document grounding.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
