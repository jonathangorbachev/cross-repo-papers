---
type: paper
provenance: external-literature
paper_id: PPR-DOI-934BFCDAC9D2E4CA
title: "Predicting Reward Hacking in RLVR Requires Accounting for Gradient Geometry"
authors: ["Tobias Steinbrecher", "Florian E. Dorner", "Fanny Yang"]
year: 2026
doi: "10.48550/arxiv.2612.24033"
doi_type: arxiv-repository-doi
arxiv: "2612.24033v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.24033"
latest_url: "https://arxiv.org/abs/2612.24033"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
github_repos: ["https://github.com/tobistei/reward-hacking-gradients"]
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C6"
digest_primary_code: "T3.1"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "4cee40fe6b89198ef204db279949194cdb440ffcedb35d09674e588c0bd157b9"
datacite_json_sha256: "713719b8fbf60087d7812fa80dccf918c5aa834860f158e3be1fec71b2bd773a"
arxiv_abs_html_sha256: "f227b0e095b9f49d72ea4bf76c5c5cb492ae82b87a0a9336b576915fa9278dfc"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# Predicting Reward Hacking in RLVR Requires Accounting for Gradient Geometry

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.24033v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.LG`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T3.1`, `C6`); priority `P1`; review depth `targeted-full-text`.
- **Official GitHub repo (HTTP 200 verified 2026-12-16):** [https://github.com/tobistei/reward-hacking-gradients](https://github.com/tobistei/reward-hacking-gradients)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Proves (Proposition 1) that for any finite prompt set and completion space |A| >= 4, two binary verifiers with identical initial confusion matrices and arbitrarily high Youden's J_0 can drive exact policy gradient on a fully expressive log-linear policy to accuracy 1 versus 0. Proposes a reusable CountSketch empirical tangent-kernel simulation over a fixed base-model completion bank and evaluates it across 315 Dr. GRPO (SGD) runs on 5 model-task pairs (Qwen2.5-1.5B/7B and Llama-3.1-8B on MATH; Qwen2.5-Coder-1.5B/7B on MBPP+) with 21-126 LLM-judge verifiers. The simulation achieves mean Spearman rho = 0.616 at endpoint, 0.692 at trajectory peak, and 0.708 at post-hoc step 20, outperforming Youden's J (0.276), precision (0.442), and per-prompt precision (0.513) on 4/5 settings (endpoint drops to 0.394 on Qwen2.5-7B/MATH vs 0.638 for J, though peak reaches 0.743 and step 20 reaches 0.876).
- **Relevance & boundary:** Directly actionable for pre-screening imperfect LLM-judge verifiers before committing RLVR compute, with bank/kernel reuse across verifiers and 10% oracle label subsampling staying within ~0.05 median rho. Scope is limited to base models <= 8B, plain SGD Dr. GRPO without KL/importance sampling, training-distribution accuracy (not unseen-prompt generalization), and long-horizon degradation from finite base-bank coverage and frozen-kernel drift.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.24033
- Versioned PDF: https://arxiv.org/pdf/2612.24033v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
