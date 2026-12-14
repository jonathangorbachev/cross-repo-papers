---
type: paper
provenance: external-literature
paper_id: PPR-DOI-63E46FA5B3CC79F9
title: "ARC-AGI-2 Technical Report"
authors: ["Wallyson Lemes de Oliveira", "Mekhron Bobokhonov", "Matteo Caorsi", "Aldo Podestà", "Gabriele Beltramo", "Luca Crosato", "Matteo Bonotto", "Federica Cecchetto", "Hadrien Espic", "Dan Titus Salajan", "Stefan Taga", "Luca Pana", "Joe Carthy"]
year: 2026
doi: "10.48550/arxiv.2603.06590"
doi_type: arxiv-repository-doi
arxiv: "2603.06590v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2603.06590"
latest_url: "https://arxiv.org/abs/2603.06590"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
arxiv_comment: "59 pages"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "ARC-AGI-2"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e54f02d2b4d2a08af1ff975062101658763a96b9525e201437bae2786145d2b2"
datacite_json_sha256: "32e1b408e813cf3bd0263ca9be6256fe2238bcd5cbff81dc67c7b556eb1ce17c"
arxiv_abs_html_sha256: "2d9dd88dfe76df4d524a1cc01e1757b6e5f4d2c69f917616f7718359a8c297de"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# ARC-AGI-2 Technical Report

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2603.06590v1` (published 2026-02-04, updated 2026-02-04; live abs label `v1`; primary category `cs.CL`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`ARC-AGI-2`).
- **arXiv comment:** 59 pages
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

The Abstraction and Reasoning Corpus (ARC) is designed to assess generalization beyond pattern matching, requiring models to infer symbolic rules from very few examples. In this work, we present a transformer-based system that advances ARC performance by combining neural inference with structure-aware priors and online task adaptation. Our approach is built on four key ideas. First, we reformulate ARC reasoning as a sequence modeling problem using a compact task encoding with only 125 tokens, enabling efficient long-context processing with a modified LongT5 architecture. Second, we introduce a principled augmentation framework based on group symmetries, grid traversals, and automata perturbations, enforcing invariance to representation changes. Third, we apply test-time training (TTT) with lightweight LoRA adaptation, allowing the model to specialize to each unseen task by learning its transformation logic from demonstrations. Fourth, we design a symmetry-aware decoding and scoring pipeline that aggregates likelihoods across augmented task views, effectively performing ``multi-perspective reasoning'' over candidate solutions. We demonstrate that these components work synergistically: augmentations expand hypothesis space, TTT sharpens local reasoning, and symmetry-based scoring improves solution consistency. Our final system achieves a significant improvement over transformer baselines and surpasses prior neural ARC solvers, closing the gap toward human-level generalization.

## Triage summary (abstract-level; NOT full-text audited)

- Fluid few-shot generalization benchmark resisting memorization and brute-force token scaling.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
