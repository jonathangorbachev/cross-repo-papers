---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2CB9454C3DAA6C5A
title: "Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It"
authors: ["Jay Desai", "Fanyou Wu", "Srinivasan H. Sengamedu"]
year: 2026
doi: "10.48550/arxiv.2612.04613"
doi_type: arxiv-repository-doi
arxiv: "2612.04613v2"
arxiv_id: "2612.04613"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.04613"
latest_url: "https://arxiv.org/abs/2612.04613"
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
categories: ["cs.SE", "cs.AI", "cs.CL"]
primary_category: "cs.SE"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C7"
digest_listing_type: "replace"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Don't Over-Engineer It: AI Coding Agents Write Too Much Code, and a Short Prompt Reduces It

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.04613v2`, published `2026-12-02T20:43:31Z`, updated `2026-12-16T02:30:12Z`).
- Primary category: `cs.SE` | Categories: `cs.SE, cs.AI, cs.CL`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Introduces the Over-Engineering Score (OES) across 6,790 agent-task pairs from 14 public agents on SWE-bench Verified, finding median OES of 0.67 to 8.20x reference size and a 1-1.5x Goldilocks zone with 59.6% resolution rate versus 34.8% for patches above 10x under difficulty controls.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_2`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

AI coding agents routinely produce correct solutions that include far more code than necessary, adding unrequested tests, documentation, refactoring and error handling beyond what the task requires. We formalize this phenomenon as over-engineering and introduce the Over-Engineering Score (OES), a family of metrics comparing the size and location of an agent's patch with the reference solution. Analyzing 6,790 agent--task pairs from 14 public agents on SWE-bench Verified, we find that over-engineering is pervasive (median OES between 0.67 and 8.20$\times$ the reference size, depending on the agent) and that a "Goldilocks zone" of 1--1.5$\times$ the reference has the highest resolution rate (59.6% vs. 34.8% for patches above 10$\times$), an association that persists under difficulty controls. A short system-prompt constraint that tells the agent to make the minimal change and not to add tests, documentation, type annotations, error handling or refactoring unless asked reduces mean OES by 40% across 14 models from 7 providers (13 of 14 models; median per-model reduction 43%), mostly by stopping edits to files the reference fix does not touch. Much of what it removes is unrequested test code: excluding test files, the reduction is 14%. It also cuts input tokens per task for 13 of 14 models, by up to 42%, and mean OES also falls for every model on SWE-bench Multilingual and Pro. Resolution does not change significantly in aggregate on any benchmark, and per-model effects go both ways.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.04613
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.04613v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.04613
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
