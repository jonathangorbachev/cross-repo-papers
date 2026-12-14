---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BAA26B4FBA1F38DB
title: "WorkArena++: Towards Compositional Planning and Reasoning-based Common Knowledge Work Tasks"
authors: ["Léo Boisvert", "Megh Thakkar", "Maxime Gasse", "Massimo Caccia", "Thibault Le Sellier De Chezelles", "Quentin Cappart", "Nicolas Chapados", "Alexandre Lacoste", "Alexandre Drouin"]
year: 2024
doi: "10.48550/arxiv.2407.05291"
doi_type: arxiv-repository-doi
arxiv: "2407.05291v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2407.05291"
latest_url: "https://arxiv.org/abs/2407.05291"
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
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "WorkArena++"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "d0b9497f574b6f1f3dc9bf4587ad9b8a7234192d2d6ef6f4074047ceae339b6d"
arxiv_abs_html_sha256: "f725045447723dc2ff3d726131fb9cab99a36b4f16e89a75a21125e62fab44e9"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# WorkArena++: Towards Compositional Planning and Reasoning-based Common Knowledge Work Tasks

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2407.05291v2` (published 2024-07-07, updated 2025-02-05; live abs label `v2`; primary category `cs.AI`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`WorkArena++`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

The ability of large language models (LLMs) to mimic human-like intelligence has led to a surge in LLM-based autonomous agents. Though recent LLMs seem capable of planning and reasoning given user instructions, their effectiveness in applying these capabilities for autonomous task solving remains underexplored. This is especially true in enterprise settings, where automated agents hold the promise of a high impact. To fill this gap, we propose WorkArena++, a novel benchmark consisting of 682 tasks corresponding to realistic workflows routinely performed by knowledge workers. WorkArena++ is designed to evaluate the planning, problem-solving, logical/arithmetic reasoning, retrieval, and contextual understanding abilities of web agents. Our empirical studies across state-of-the-art LLMs and vision-language models (VLMs), as well as human workers, reveal several challenges for such models to serve as useful assistants in the workplace. In addition to the benchmark, we provide a mechanism to effortlessly generate thousands of ground-truth observation/action traces, which can be used for fine-tuning existing models. Overall, we expect this work to serve as a useful resource to help the community progress toward capable autonomous agents. The benchmark can be found at https://github.com/ServiceNow/WorkArena.

## Triage summary (abstract-level; NOT full-text audited)

- Compositional multi-step planning and reasoning extension of WorkArena over real enterprise workflows.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
