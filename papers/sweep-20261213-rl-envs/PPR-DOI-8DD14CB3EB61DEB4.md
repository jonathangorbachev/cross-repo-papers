---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8DD14CB3EB61DEB4
title: "SWE-rebench V2: Language-Agnostic SWE Task Collection at Scale"
authors: ["Ibragim Badertdinov", "Maksim Nekrashevich", "Anton Shevtsov", "Alexander Golubev"]
year: 2026
doi: "10.48550/arxiv.2602.23866"
doi_type: arxiv-repository-doi
arxiv: "2602.23866v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2602.23866"
latest_url: "https://arxiv.org/abs/2602.23866"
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
categories: ["cs.SE", "cs.CL"]
primary_category: "cs.SE"
arxiv_comment: "ICML 2026"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "SWE-rebench V2"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "a9742661773fec4c2c76f60dbb703e249fa2f5e37615444ba9c97da92ea68b51"
arxiv_abs_html_sha256: "99d63c6e4dc0fcd774f2c7275396cb5f16c78d845a882c458c42b39a8d36ff78"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SWE-rebench V2: Language-Agnostic SWE Task Collection at Scale

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.23866v2` (published 2026-02-27, updated 2026-06-01; live abs label `v2`; primary category `cs.SE`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`SWE-rebench V2`).
- **arXiv comment:** ICML 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Software engineering agents (SWE) are improving rapidly, with recent gains largely driven by reinforcement learning (RL). However, RL training is constrained by the scarcity of large-scale task collections with reproducible execution environments and reliable test suites. Although a growing number of benchmarks have emerged, datasets suitable for training remain limited in scale and diversity or often target a limited set of high-resource language ecosystems. We introduce SWE-rebench V2, a language-agnostic automated pipeline for harvesting executable real-world SWE tasks and constructing RL training environments at scale. The pipeline synthesizes repository-specific installation and test procedures via an interactive setup agent, and filters unsound instances using an ensemble of LLM judges, validated against human-verified SWE-bench annotations. Using this pipeline, we construct a dataset of 32,079 tasks spanning 20 languages and 3,617 repositories, with pre-built images for reproducible execution. To further scale training data, we additionally release 120,000+ tasks with installation instructions, fail-to-pass tests and rich metadata, where the problem statement is generated based on the original pull request description. We validate the collected instances through a diagnostic study that covers a subset of tasks in five programming languages across seven popular models, and provide instance-level metadata that flags common confounders such as overly restrictive tests and underspecified descriptions. We release the datasets, the collection and execution code, and associated artifacts to enable large-scale training of SWE agents across diverse languages and repositories.

## Triage summary (abstract-level; NOT full-text audited)

- Language-agnostic automated SWE task harvesting pipeline scaling verified containerized environments across ecosystems.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
