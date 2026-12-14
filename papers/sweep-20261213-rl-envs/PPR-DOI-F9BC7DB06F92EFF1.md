---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F9BC7DB06F92EFF1
title: "$τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains"
authors: ["Shunyu Yao", "Noah Shinn", "Pedram Razavi", "Karthik Narasimhan"]
year: 2024
doi: "10.48550/arxiv.2406.12045"
doi_type: arxiv-repository-doi
arxiv: "2406.12045v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2406.12045"
latest_url: "https://arxiv.org/abs/2406.12045"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "tau-bench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "03e6ba4fb2a778ce9d9229d51960a0d5923b9b2bef5726a4bbcc78eee0b3fb41"
arxiv_abs_html_sha256: "59d742b0a2cf9a5f3aa5b4b55b06cb46e49c036cf814c9ae34f54e12d549f64e"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# $τ$-bench: A Benchmark for Tool-Agent-User Interaction in Real-World Domains

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2406.12045v1` (published 2024-06-17, updated 2024-06-17; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`tau-bench`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Existing benchmarks do not test language agents on their interaction with human users or ability to follow domain-specific rules, both of which are vital for deploying them in real world applications. We propose $τ$-bench, a benchmark emulating dynamic conversations between a user (simulated by language models) and a language agent provided with domain-specific API tools and policy guidelines. We employ an efficient and faithful evaluation process that compares the database state at the end of a conversation with the annotated goal state. We also propose a new metric (pass^k) to evaluate the reliability of agent behavior over multiple trials. Our experiments show that even state-of-the-art function calling agents (like gpt-4o) succeed on <50% of the tasks, and are quite inconsistent (pass^8 <25% in retail). Our findings point to the need for methods that can improve the ability of agents to act consistently and follow rules reliably.

## Triage summary (abstract-level; NOT full-text audited)

- Database-state verified multi-turn tool-agent-user benchmark introducing the pass^k consistency/reliability metric.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
