---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AFCDFB6D4C53BD96
title: "SWE-sweep-GUI: Long-Horizon GUI Software Testing for Coding Agents"
authors: ["Xiangyang Wang", "Deyao Hong", "Yizhe Chi", "Bingxiang He", "Cheng Qian", "Shulin Tian", "Junxiao Yang", "Erle Zhu", "Bo Zhang", "Jiayu Liu", "Yixuan Shi", "Bo Peng", "Fangzhou Xiong", "Zheng Jiang", "Mingju Gao", "Qiran Liu", "Kaisen Yang", "Calvin Xiao", "Chun Yu", "Huan-ang Gao"]
year: 2026
doi: "10.48550/arxiv.2612.23840"
doi_type: arxiv-repository-doi
arxiv: "2612.23840v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.23840"
latest_url: "https://arxiv.org/abs/2612.23840"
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
github_repos: []
digest_date: 2026-12-16
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_section: "Tasks, Environments, Benchmarks & Verifiers"
digest_subcluster: "C7"
digest_primary_code: "T3.4"
digest_listing_type: Cross
digest_version_cell: v1
digest_priority: P1
digest_listing: Wed listing
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5"
arxiv_api_bytes_sha256: "58ec681d0785dd1c11530856d796f5b979b626cedb42f4837b69075835848a76"
datacite_json_sha256: "c1455844d849617f9595f57e351a744002e37f511ddf43d3576d780c54315138"
arxiv_abs_html_sha256: "4f137c3a209e06deeb04ed948712e594c08300fa1195afd2d18bdfbfe41737c3"
metadata_verified_on: 2026-12-16
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261216
digest_source: "[[syntheses/digest-20261216/SYN-ALL-TOPICS-ARXIV-DIGEST-20261216|December 16 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261216, metadata-only]
---

# SWE-sweep-GUI: Long-Horizon GUI Software Testing for Coding Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page. This digest is **first-party** triage, not independently audited external evidence. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.23840v1` (published 2026-12-15, updated 2026-12-15; live abs label `v1`; primary category `cs.SE`).
- **Digest track / section:** Tasks-Envs-Benchmarks-Verifiers — Tasks, Environments, Benchmarks & Verifiers (`T3.4`, `C7`); priority `P1`; review depth `targeted-full-text`.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Digest-reported triage (NOT independently vault-audited)

- **Finding:** Introduces SWE-sweep-GUI, a 6-hour black-box autonomous GUI testing benchmark comprising 110 pinned Linux desktop applications (4 domains) and 2,312 manually reproduced historical bugs (only 6.1% crashes; >80% requiring GUI), scored by an LLM judge (GPT-6-Sol) matching reports against hidden references (94.57%-96.03% micro-Dice with 3 human annotators on 40 reports / 413 bugs). Across 2,310 runs (21 configurations of 11 frontier models), top-scoring GPT-6.2-Astra (max) discovers only 13.06% of reference bugs (302/2,312), ahead of GPT-6.2-Sol (10.94%) and Claude Opus 5.5 (7.61%), with 8/11 models below 5% and all 21 configs combined covering only 22.3%; GUI-only bugs average 2.1% discovery vs 4.9% for CLI-only, and Astra drops from 19.5% on data verification to 6.7% on GUI control and 7.7% on visual/audio perception. On a 24-bug incremental-information ladder, revealing the functional area lifts GPT-6.2-Astra and Claude Opus 5.5 only from 4.2%/0.0% to 25.0%/16.7%, whereas providing the concrete triggering scenario jumps discovery to 91.7%/70.8%.
- **Relevance & boundary:** Establishes a strongly unsaturated, realistic long-horizon GUI VM benchmark that isolates test-scenario design and visual/GUI-control bottlenecks beyond goal-directed CUA benchmarks. Sharp eval/RL boundary: scoring is recall-only via an LLM judge against partial historical bug sets without verifying or penalizing unmatched report entries (22,035 total entries, though DR@|G_a| and DR@30 preserve rho = 1.000 rankings), harnesses vary across models (Codex CLI vs Claude Code), and lack of executable per-bug test oracles prevents direct use as a precision-safe RLVR reward.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.23840
- Versioned PDF: https://arxiv.org/pdf/2612.23840v1
- Frozen digest artifact: `attachments/arxiv-digest-20261216/digest.md` (SHA-256 `3078c171a9499373e9840ce9b984767fdd16d8af70ed9fb98971dd394e8550b5`)
- Collection index: [[papers/digest-20261216/README|December 16 digest collection]]
- Import synthesis: [[SYN-ALL-TOPICS-ARXIV-DIGEST-20261216]]
