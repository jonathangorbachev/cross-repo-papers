---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A04D68FB1D3F5C29
title: "Are LLMs Ready for Scientific Discovery? A Capability-Oriented Benchmark for AI Scientists"
authors: ["Chuhan Shi", "Xiaoquan Ren", "Sicheng Song", "Haobo Li", "Rui Sheng", "Yushi Sun"]
year: 2026
doi: "10.48550/arxiv.2607.11079"
doi_type: arxiv-repository-doi
arxiv: "2607.11079v2"
arxiv_id: "2607.11079"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.11079"
latest_url: "https://arxiv.org/abs/2607.11079"
github_repo: "https://github.com/SDABench/SDABench"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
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

# Are LLMs Ready for Scientific Discovery? A Capability-Oriented Benchmark for AI Scientists

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2607.11079v2`, published `2026-07-13T04:39:40Z`, updated `2026-12-16T08:17:58Z`).
- Primary category: `cs.AI` | Categories: `cs.AI`.
- Verified GitHub repository: [SDABench/SDABench](https://github.com/SDABench/SDABench).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Introduces SDABench across 6 scientific capabilities and 5 domains with 527 real-data instances (SDA-Real) and 6,000 automated-pipeline synthetic instances (SDA-Synth) in MCQ and open-ended formats, showing across 15 LLMs that models degrade sharply beyond descriptive analysis.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_1`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Existing benchmarks for scientific data analysis evaluate LLMs primarily on code execution or workflow completion, overlooking that scientific analysis serves to support distinct types of scientific claims: hypothesis exploration, statistical inference, mechanistic explanation, each with different assumptions and validity criteria. We introduce SDABench, a benchmark that reorganizes evaluation around six capabilities (descriptive, exploratory, inferential, predictive, causal, and mechanistic) across five domains (Biology, Chemistry, Environment, Geography, Physics). SDABench comprises 527 real-data instances (SDA-Real) and 6000 synthetic instances (SDA-Synth), each in both multiple-choice and open-ended formats, constructed through an automated pipeline. Evaluating 15 representative LLMs, we find that models handle descriptive analysis well but degrade sharply on tasks requiring assumption selection, latent-process modeling, or mechanistic reasoning. SDABench further provides a five-stage error analysis framework that locates where LLMs fail: more advanced models more reliably identify the relevant scope and variables, but still struggle to select appropriate analytical procedures, model variable relationships, and draw valid conclusions.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2607.11079
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2607.11079v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2607.11079
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
