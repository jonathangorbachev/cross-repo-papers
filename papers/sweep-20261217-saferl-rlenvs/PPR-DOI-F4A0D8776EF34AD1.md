---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F4A0D8776EF34AD1
title: "Feedback-Driven Reasoning for Execution-Free Code Evaluation"
authors: ["Salma Roshdy Aly", "Hussein Assaf", "Ziad Kobti"]
year: 2026
doi: "10.48550/arxiv.2612.21269"
doi_type: arxiv-repository-doi
arxiv: "2612.21269v2"
arxiv_id: "2612.21269"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.21269"
latest_url: "https://arxiv.org/abs/2612.21269"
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
categories: ["cs.SE", "cs.AI"]
primary_category: "cs.SE"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C5"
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

# Feedback-Driven Reasoning for Execution-Free Code Evaluation

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.21269v2`, published `2026-12-14T00:26:39Z`, updated `2026-12-16T00:38:47Z`).
- Primary category: `cs.SE` | Categories: `cs.SE, cs.AI`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C5` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Proposes the training-free TopDown Method (TDM) for reference- and execution-free LLM code judges, decoupling specification-only output prediction from code-tracing simulated execution with blind bidirectional discrepancy feedback and reliability-weighted aggregation.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_2`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Reference-free large language model (LLM) judges assess code correctness without execution, test suites, or reference implementations. However, their reliance on interpreting candidate programs makes them susceptible to overlooking subtle functional defects. Inspired by perceptual decision-making and top-down program comprehension, we propose the TopDown method (TDM), a training-free approach that strengthens existing LLM code judges through specification-driven evidence. TDM separates expected program behavior from simulated execution: specification-only agents predict expected outputs for concrete inputs, while code-tracing agents infer the corresponding program outputs without execution. Discrepancies trigger bidirectional feedback, allowing both sides to reassess their outputs without access to the opposing answer. Persistent discrepancies are weighted according to their estimated reliability and incorporated into the judge's original verdict. Preliminary experiments on HumanEvalPack across six programming languages and MBPP+, using two open-weight LLM families, demonstrate improvements in Kendall's $τ$ of 12-19% and 10-23%, respectively, over standalone judging, with statistically significant ranking improvements in 11 of 12 comparisons against standalone judging, self-consistency, and multi-agent judging. Compared with MCTS-Judge, TDM achieves higher pairwise accuracy across all four model-benchmark configurations while consuming approximately one-sixth of its generated tokens. TDM also significantly improves Matthews correlation coefficient for Qwen-7B, with no statistically significant differences for Llama-8B. These findings highlight the potential of feedback-driven evidence refinement for improving execution-free code correctness evaluation. Our replication package is publicly available.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.21269
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.21269v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.21269
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
