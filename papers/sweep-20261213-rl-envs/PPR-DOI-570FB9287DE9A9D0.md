---
type: paper
provenance: external-literature
paper_id: PPR-DOI-570FB9287DE9A9D0
title: "SWE-Flow: Synthesizing Software Engineering Data in a Test-Driven Manner"
authors: ["Lei Zhang", "Jiaxi Yang", "Min Yang", "Jian Yang", "Mouxiang Chen", "Jiajun Zhang", "Zeyu Cui", "Binyuan Hui", "Junyang Lin"]
year: 2025
doi: "10.48550/arxiv.2506.09003"
doi_type: arxiv-repository-doi
arxiv: "2506.09003v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2506.09003"
latest_url: "https://arxiv.org/abs/2506.09003"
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
arxiv_comment: "Accepted by ICML2025"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "SWE-Flow"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "9925eb62610198c94035e70b0c8bb411a3753c707c0c12d175f1ca184773e8b0"
arxiv_abs_html_sha256: "c35350dce0d4551ea453a99fa9fd9ca9a33447e6620d5d4af6cb64bba9ba5eea"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SWE-Flow: Synthesizing Software Engineering Data in a Test-Driven Manner

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2506.09003v2` (published 2025-06-10, updated 2025-06-11; live abs label `v2`; primary category `cs.CL`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`SWE-Flow`).
- **arXiv comment:** Accepted by ICML2025
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We introduce **SWE-Flow**, a novel data synthesis framework grounded in Test-Driven Development (TDD). Unlike existing software engineering data that rely on human-submitted issues, **SWE-Flow** automatically infers incremental development steps directly from unit tests, which inherently encapsulate high-level requirements. The core of **SWE-Flow** is the construction of a Runtime Dependency Graph (RDG), which precisely captures function interactions, enabling the generation of a structured, step-by-step *development schedule*. At each step, **SWE-Flow** produces a partial codebase, the corresponding unit tests, and the necessary code modifications, resulting in fully verifiable TDD tasks. With this approach, we generated 16,061 training instances and 2,020 test instances from real-world GitHub projects, creating the **SWE-Flow-Eval** benchmark. Our experiments show that fine-tuning open model on this dataset significantly improves performance in TDD-based coding. To facilitate further research, we release all code, datasets, models, and Docker images at [Github](https://github.com/Hambaobao/SWE-Flow).

## Triage summary (abstract-level; NOT full-text audited)

- Synthesizes test-driven development (TDD) SWE tasks from Runtime Dependency Graphs without relying on scraped GitHub issues.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
