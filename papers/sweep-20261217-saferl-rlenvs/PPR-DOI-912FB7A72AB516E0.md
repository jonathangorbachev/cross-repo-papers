---
type: paper
provenance: external-literature
paper_id: PPR-DOI-912FB7A72AB516E0
title: "LifeArcBench: Benchmarking Personal Agents on Long-Horizon Everyday Life Delegation"
authors: ["Ruichao Mao", "Teng Guo", "Zhihao Liao", "Hanxiu Chen", "Zhou Fang", "Hao Wang", "Binghui Dong", "Kui Liu", "Zhubin Gu", "Xingmin Zhu"]
year: 2026
doi: "10.48550/arxiv.2612.26010"
doi_type: arxiv-repository-doi
arxiv: "2612.26010v1"
arxiv_id: "2612.26010"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26010"
latest_url: "https://arxiv.org/abs/2612.26010"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C7"
digest_listing_type: "new"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# LifeArcBench: Benchmarking Personal Agents on Long-Horizon Everyday Life Delegation

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26010v1`, published `2026-12-16T06:54:46Z`, updated `2026-12-16T06:54:46Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.CL`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** LifeArcBench evaluates personal agents across 600 consecutive episodes over 825 days (10 personas, 8 cities, searchable history growing 9.2K to 166.8K tokens) with transactional service ledgers, 7 read-only connectors, channel permission boundaries, and two-stage deterministic hard-constraint plus fine-tuned 4B option-judge scoring (86.33% accuracy, kappa=0.647 on 300 doubly annotated items).
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `outside_4`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Large language models are becoming personal agents that run everyday errands for one user over months. Such delegation requires inferring the unstated premises of a terse request from bills, messages, and conversations that span months; respecting the permission boundary of each channel; and deciding when to intervene proactively. We present LifeArcBench, a benchmark for personal agents in the Chinese everyday-services ecosystem. Agents act in an environment with transactional service ledgers, seven read-only connectors, and household long-term memory. Ten fictional personas in eight cities yield 600 consecutive episodes over 825 days, while each persona's searchable history grows from 9.2K to 166.8K tokens. Scoring is two-stage: deterministic code checks hard constraints, and a fine-tuned 4B option-judge scores the remaining semantics (86.33% accuracy, $κ=0.647$ on 300 doubly annotated trajectories). Across 12 models (7,200 trajectories) the best success rate is 78.00%. On 60 unprompted long-range episodes, a stronger BM25+dense retriever adds 11.7-15.0 points on two models, placing all past assistant conversations ($\le$60K tokens) in context lifts them to 56.7-75.0%, and handing over the 1-2 source records raises four representative models from 13.3-35.0% to 61.7-86.7%: the main bottleneck is proactive cross-domain query planning, followed by multi-constraint accounting. Models also diverge on pre-authorized direct handling, completing writes after consent, and proactive reminder timing.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26010
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26010v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26010
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
