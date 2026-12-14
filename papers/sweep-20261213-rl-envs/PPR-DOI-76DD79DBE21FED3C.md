---
type: paper
provenance: external-literature
paper_id: PPR-DOI-76DD79DBE21FED3C
title: "SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark"
authors: ["Soham Dan", "Jeff Da", "Sanyam Bhutani", "Miguel Romero Calvo", "Ivan Guevara", "Fernando Carabedo", "Jose Bernal", "Julio Reyna", "Luis Leandro Monsalve Mendez", "Ying Liu", "Daniel Yue Zhang"]
year: 2026
doi: "10.48550/arxiv.2610.24206"
doi_type: arxiv-repository-doi
arxiv: "2610.24206v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.24206"
latest_url: "https://arxiv.org/abs/2610.24206"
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
categories: ["cs.SE", "cs.AI"]
primary_category: "cs.SE"
arxiv_comment: "Dataset: https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro/viewer"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "SWE-Bench Pro V2"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "6579a00f478511d32f5838dfa1d0c08f3e5de4eafc22bac0f041533c6e33ae47"
arxiv_abs_html_sha256: "cb99d59b4fecd3b5c93a62640ebaacba0d5bd9ecc4d8412c8d1935c60f22363d"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SWE-Bench Pro V2: A Cleaner, Harder-to-Game Coding Benchmark

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2610.24206v2` (published 2026-10-16, updated 2026-11-11; live abs label `v2`; primary category `cs.SE`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`SWE-Bench Pro V2`).
- **arXiv comment:** Dataset: https://huggingface.co/datasets/ScaleAI/SWE-bench_Pro/viewer
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

SWE-Bench Pro is a widely used benchmark of long-horizon software engineering tasks for coding agents. As agents improve, they reach task issues earlier agents never touched and interact with the evaluation environment in ways the original harness did not anticipate. We present SWE-Bench Pro V2, a revised public split built to keep the benchmark accurate as capabilities advance. Agentic audits, expert adjudication and blind re-implementation repaired or retired 480 of the 731 tasks: 23 contracted engineers spent 404 hours, each working in a language they write professionally, and every revised instruction was verified by a second engineer solving the task from the text alone. A hardened protocol restricts network access to the model endpoint and re-grades every patch in a clean container, so agents cannot retrieve upstream fixes or get credit for changes outside their patch. On the 642 V2 tasks frontier agents resolve up to 99.4% while other systems stay clearly separated, and a 51-task Hard split spreads systems from 52.9% to 98.0%. We release the benchmark and distill lessons for maintaining agent benchmarks over time.

## Triage summary (abstract-level; NOT full-text audited)

- Overhaul refining 642 tasks (plus 51-task Hard split) with network-isolated re-grading against answer-retrieval exploits.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
