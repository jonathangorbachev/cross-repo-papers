---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D138128AD02A4DE7
title: "Solving Tasks or Building Spaghetti Repositories? SpaghettiCodeBench: Benchmarking Repository Maintainability Beyond Task Completion"
authors: ["Qiliang Liang", "Jianyong Xia", "Kewen Zhu", "Zhihao Li", "Zhong Liang", "Zongchao Chen", "Ran Le", "Yang Song", "Tao Zhang", "Yunfang Wu", "Yang Liu"]
year: 2026
doi: "10.48550/arxiv.2612.25624"
doi_type: arxiv-repository-doi
arxiv: "2612.25624v1"
arxiv_id: "2612.25624"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25624"
latest_url: "https://arxiv.org/abs/2612.25624"
github_repo: "https://github.com/COOLPKU/SpaghettiCodeBench"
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
categories: ["cs.SE", "cs.AI", "cs.CL"]
primary_category: "cs.SE"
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

# Solving Tasks or Building Spaghetti Repositories? SpaghettiCodeBench: Benchmarking Repository Maintainability Beyond Task Completion

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25624v1`, published `2026-12-13T15:24:11Z`, updated `2026-12-13T15:24:11Z`).
- Primary category: `cs.SE` | Categories: `cs.SE, cs.AI, cs.CL`.
- Verified GitHub repository: [COOLPKU/SpaghettiCodeBench](https://github.com/COOLPKU/SpaghettiCodeBench).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Decouples from-zero repository construction from independent maintenance across 30 task families under a fixed 20-turn budget (measuring Future Pass@20 and Token Tax), showing Future Pass@20 across 10 builder models spans only 50.3% to 74.7% versus >93% on clean reference repositories.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (cross, source pool `outside_3`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Coding agents increasingly build repositories whose code becomes the starting point for future work, yet benchmarks usually score only passing immediate tests. This overlooks verbose, duplicated, or tangled spaghetti code until a later maintainer must understand or extend it. To measure downstream maintainability directly, we present SpaghettiCodeBench, a two-stage benchmark that decouples from-zero repository construction from independent maintenance. Across 30 task families, builders construct repositories over cumulative requirements, and independent maintainers then solve future maintenance tasks under a fixed 20-turn budget on each repository and a clean reference. We evaluate maintainability primarily through maintenance success (Future Pass@20) and token cost relative to the reference (Token Tax). Across 10 builder models, Future Pass@20 ranges from 50.3\% to 74.7\%, below the 93.3\% reference rate, and successful edits require $1.09\times$ to $1.95\times$ as many tokens as the reference. Diagnostic analysis shows that contract violations account for most failures, and higher structural burden in the built codebases correlates with higher token cost. In summary, this work provides a reproducible testbed for evaluating and developing coding agents that support sustainable software evolution beyond immediate task completion. The code and data are available at https://github.com/COOLPKU/SpaghettiCodeBench

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25624
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25624v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25624
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
