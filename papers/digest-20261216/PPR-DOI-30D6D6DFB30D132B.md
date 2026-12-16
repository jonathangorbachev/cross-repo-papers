---
type: paper
provenance: external-literature
paper_id: PPR-DOI-30D6D6DFB30D132B
title: "RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement"
authors: ["Kaizhi Xu", "Xiaohan Wang", "Yuliang Zhang", "Yunzhe Liu", "Miao Su", "Jinyan Su", "Guijia Zhang", "Chad Shi", "Jiabin Tang"]
year: 2026
doi: "10.48550/arxiv.2612.23623"
doi_type: arxiv-repository-doi
arxiv: "2612.23623v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23623"
latest_url: "https://arxiv.org/abs/2612.23623"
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
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C7"
digest_primary_code: "T3.4"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "58ec681d0785dd1c11530856d796f5b979b626cedb42f4837b69075835848a76"
datacite_json_sha256: "a8a2621c79f2c39ce40e0eaffdcecff2d209664b92b11b5f1d2fa155aa791c6a"
arxiv_abs_html_sha256: "40d2ba0020420b07c17699850e0a38e4c524721b88a6096629af7a52ef3176cd"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# RSI-Index: Large-Scale Evaluation Infrastructure for Recursive Self-Improvement

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23623v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.AI`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T3.4`, `C7`); priority `P1`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Introduces RSI-Index v1.0.0 and its Harbor-compatible execution backbone Novix-Infra (composable runtime overlays, concurrent CPU/GPU scheduling, and isolated clean-verification containers), aggregating 104 long-horizon tasks (15 min-12 h) from 13 benchmarks onto a difficulty-weighted (R = 1.61) 0-100 scale across 728 runs of 7 frontier models (3,804.5 budget hours, 1,989 GPU-hours). Opus 5.5 (60.89) and Sonnet 5.5 (60.75) lead GPT-6 Astra (52.83), GPT-6.1 Sol (52.13), Kimi K3 (48.26), Qwen 3.8 Max (47.65), and DeepSeek V4.1 Flash (47.00), with 20/21 pairwise rankings invariant over R in [1, 4] despite 30-50 point per-benchmark divergences (e.g., Astra +30.5 over Sol on PaperBench vs Sol +30.6 on FlashInfer-Bench). Isolated verification cut observed ASI-Bench reference-answer leakage from 9/10 audited initial runs (90%) to 0/70 formal trajectories (0%), while extending time from 30% to 100% on 4 benchmarks raised the mean by only 2.58 points (47.35 to 49.94, flipping leader Astra to Opus) and raising OPT-Bench effort from high to max lowered the mean by 3.0 points (68.82 to 65.82).
- **Relevance & boundary:** High-value evaluation infrastructure and empirical reference for long-horizon agent benchmarking, demonstrating concrete verification-isolation requirements and non-monotonic test-time effort scaling. Limited by single-run-per-cell scoring with no variance estimates (0.13-point Opus vs Sonnet gap is unresolved), confounded harnesses (GPT on Codex vs others on Claude Code), cohort-relative loss/speedup endpoints, and measuring final artifact quality rather than verified recursive self-improvement.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23623
- Versioned PDF: https://arxiv.org/pdf/2612.23623v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
