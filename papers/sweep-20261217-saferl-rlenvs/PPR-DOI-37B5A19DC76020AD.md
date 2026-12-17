---
type: paper
provenance: external-literature
paper_id: PPR-DOI-37B5A19DC76020AD
title: "AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?"
authors: ["Zixiao Huang", "Jiehao Wu", "Chuyun Shen", "Wenhao Li", "Huiting Shen", "Junjie Sheng", "Congliang Chen", "Tian Ding", "Ruoyu Sun", "Xiangfeng Wang"]
year: 2026
doi: "10.48550/arxiv.2612.25206"
doi_type: arxiv-repository-doi
arxiv: "2612.25206v1"
arxiv_id: "2612.25206"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25206"
latest_url: "https://arxiv.org/abs/2612.25206"
github_repo: null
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
categories: ["cs.DC", "cs.AI"]
primary_category: "cs.DC"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C7"
digest_listing_type: "cross"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# AscendArena: Can Coding Agents Optimize Production-Grade NPU Kernels?

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25206v1`, published `2026-10-15T17:48:31Z`, updated `2026-10-15T17:48:31Z`).
- Primary category: `cs.DC` | Categories: `cs.DC, cs.AI`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Repository-level coding-agent benchmark of 101 vendor-maintained AscendC operators across 8 categories with staged correctness checks and Ascend 910B profiling requiring aggregate speedup >1.05 and every profiled case >=0.95, where 6 model-harness configs achieve 12 to 50 robust successes.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (cross, source pool `outside_2`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Production kernel optimization aims to improve an existing implementation while preserving its interfaces and tested behavior and controlling performance regressions across workloads. Evaluating coding agents in this setting requires a shared starting implementation and a case-aware acceptance rule. We introduce AscendArena, a repository-level optimization benchmark of 101 vendor-maintained AscendC operators from the official CANN libraries, spanning eight categories. Agents edit implementation and necessary build files; frozen references, bindings, and cases support staged correctness checks and profiling on Ascend 910B hardware. A patch that passes the correctness checks achieves robust success when aggregate speedup exceeds 1.05 and every profiled case has speedup at least 0.95. Across six model-harness configurations, robust successes range from 12 to 50 operators. Their combined coverage is 59, with five operators succeeding under all six configurations. The higher-scoring harness differs between the two shared models. Of 191 aggregate-gain results, 16 breach the per-case regression floor. AscendArena connects repository-level code changes to correctness, aggregate speedup, and per-case performance, providing a common evaluation resource for NPU optimization agents.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25206
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25206v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25206
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
