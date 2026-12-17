---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B0F000F345EAF28
title: "MOSAIC: Benchmarking Late-Bound Robotic Manipulation"
authors: ["Tingyi Yang", "Yinghua Zhou", "Hao Gu", "Hao Dong", "Maulik Bhatt", "Thang Vu", "Charles Ochoa", "Rowan McAllister", "Igor Vasiljevic", "Vitor Guizilini", "Junjie Ye", "Yue Wang"]
year: 2026
doi: "10.48550/arxiv.2612.27226"
doi_type: arxiv-repository-doi
arxiv: "2612.27226v1"
arxiv_id: "2612.27226"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.27226"
latest_url: "https://arxiv.org/abs/2612.27226"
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
categories: ["cs.RO", "cs.AI", "cs.CV"]
primary_category: "cs.RO"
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

# MOSAIC: Benchmarking Late-Bound Robotic Manipulation

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.27226v1`, published `2026-12-16T18:59:31Z`, updated `2026-12-16T18:59:31Z`).
- Primary category: `cs.RO` | Categories: `cs.RO, cs.AI, cs.CV`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Introduces late-bound robotic manipulation and the MOSAIC benchmark pairing shared pre-instruction experience and starting states with multiple distinct later task instructions plus ground-truth relevant-event annotations to test selective episodic memory.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (cross, source pool `outside_5`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Humans often experience daily events without knowing which details a later request will need. Motivated by this, we formulate late-bound manipulation, where a robot collects experience before receiving its task instruction. In this setting, the current observation alone is insufficient, and only a task-dependent part of history is useful. Existing memory policies typically process the full history, yet more history is not better. Irrelevant past events distract execution while driving up GPU memory use and latency. To this end, prior methods commonly compress the entire history, which is lossy and drops fine details before the task is known. To study this problem, we introduce MOSAIC, a benchmark that pairs a shared history and starting state with different later instructions, along with ground-truth annotations of the relevant events. We further introduce ReWAM, a sparse-retrieval framework for world-action modeling, with three baselines (ReWAM-Native, ReWAM-Sup, and ReWAM-Agent). Each baseline retains detailed visual history in memory and reads a few task-relevant chunks at inference. Experiments show that full-history conditioning works for simple tasks, whereas temporal, relational, and trajectory tasks benefit from selective recall. Controlled interventions further separate failures in finding past evidence from failures in using it, while sparse access keeps inference latency nearly constant over long histories.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.27226
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.27226v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.27226
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
