---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C589DFCFB97FAF9A
title: "TraceGym: Failure-Driven Environment Synthesis for Training Terminal Agents"
authors: ["Dingjie Song", "Yutong Dai", "Kai Mei", "Lichao Sun", "Zeyuan Chen", "Ran Xu"]
year: 2026
doi: "10.48550/arxiv.2612.23755"
doi_type: arxiv-repository-doi
arxiv: "2612.23755v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23755"
latest_url: "https://arxiv.org/abs/2612.23755"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C1"
digest_primary_code: "T3.4"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "58ec681d0785dd1c11530856d796f5b979b626cedb42f4837b69075835848a76"
datacite_json_sha256: "3909cdf144f15913a8868e8a6508c271a9330aa22b691082577e9b8552346c2f"
arxiv_abs_html_sha256: "0e85d242ac6c669cf6f93abf6669caf98bf980ff418ff8f42bea84f907dfea44"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# TraceGym: Failure-Driven Environment Synthesis for Training Terminal Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23755v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.AI`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T3.4`, `C1`); priority `P1`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Introduces TraceGym, which diagnoses 120 failed Qwen3.6-27B attempts on 41 Terminal-Bench 2.1 tasks into 10 frozen failure contracts, injects single bounded informational artifacts into benchmark-disjoint TMax-15K tasks while keeping instructions and executable verifiers bitwise unchanged (2,110/2,500 static passes; 225 runtime-matched training environments across 9 domains), and trains via RFT plus success-adaptive curriculum GRPO using only native verifier rewards without teacher demonstrations. TraceGym-27B lifts Terminal-Bench 2.1 success from 48.8% to 56.2% (+7.4 pp vs 50.3% for Tmax-27B under the same Terminus-2 protocol; ablations: 51.9% RFT-only, 51.9% unmodified source tasks, 53.9% uniform curriculum) and OOD TerminalWorld-Verified from 44.5% to 50.0% (+5.5 pp vs 47.0% Tmax-27B), cutting verifier-rejected completed attempts from 23.0% to 14.0% without regressing on SWE-bench Verified (76.5%) or Aider Polyglot (49.0% vs 47.9%). Cross-model 1-round GRPO on Qwen3.5-4B (without using 4B's failures) improves Terminal-Bench 2.1 from 17.2% to 20.2% (+3.0 pp) and TerminalWorld-Verified from 18.0% to 22.5% (+4.5 pp).
- **Relevance & boundary:** Demonstrates a practical, verifier-preserving paradigm for failure-driven RL environment synthesis that avoids bespoke reward engineering and teacher trajectory distillation. Key boundaries: Terminal-Bench 2.1 gains concentrate heavily on the 41 failure-source tasks (+18.3 vs +2.1 pp), single-change ablations fall within trial-to-trial variance (Base single-trial range 46.1%-55.1%), the added artifact is read in only 28.7% of Base rollouts (Base pass rate 71.4% vs 72.2%), OOD evaluation uses 1 attempt/task, and no empirical comparison is made against other failure-driven synthesis methods.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23755
- Versioned PDF: https://arxiv.org/pdf/2612.23755v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
