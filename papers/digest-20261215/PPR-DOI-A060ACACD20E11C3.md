---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A060ACACD20E11C3
title: "Write Before You Evict: Constant-Memory Streaming with a Causal Path to Old Content"
authors: ["Aarav Sharma", "Priya Nair", "Meera Gupta", "Rohan Mehta", "Ananya Gupta"]
year: 2026
doi: "10.48550/arxiv.2612.21479"
doi_type: arxiv-repository-doi
arxiv: "2612.21479v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21479"
latest_url: "https://arxiv.org/abs/2612.21479"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c"
datacite_json_sha256: "2114b2383f1f570693d839f5f2acf31a91410289095b0e46cc5b11e0ba73e260"
arxiv_abs_html_sha256: "a4a010148bcb54b21382901fb5338a1d389c86fa4201bbbabbc55216e4328a82"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Write Before You Evict: Constant-Memory Streaming with a Causal Path to Old Content

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 15`; ledger line 147; section: Mid-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Write Before You Evict: Constant-Memory Streaming with a Causal Path to Old Content** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Ledger adds a training-free, fixed-size key-value write path at token eviction—allocating slots for salient novel tokens, overwriting conflicting values on matching keys, merging low-salience tokens, and capping its attention output share alongside sinks and the recent window—paired with a counterfactual access score and finite-sample horizon estimator. At 4,096 device states per head on Llama-3.1-8B, Ledger keeps StreamingLLM's stability horizon beyond 1M tokens while extending its access horizon from 2K to 128K tokens and raising 64K update accuracy from 11% to 65%, beating eviction and merging baselines while running 3.8x faster than CPU-backed InfLLM (which remains more accurate). ([abstract](https://arxiv.org/abs/2612.21479))
- `Digest: December 15` relevance and boundary cell (verbatim): Practical long-context architecture mechanism preserving constant KV memory while maintaining causal access and in-place factual updates after eviction. Abstract-only: evaluates only Llama-3.1-8B, omits InfLLM accuracy figures, general perplexity metrics, and memory/latency comparisons against eviction baselines. ([abstract](https://arxiv.org/abs/2612.21479))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21479
- Versioned PDF: https://arxiv.org/pdf/2612.21479v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-06.xml` (SHA-256 `c543c3955036f4db1494bf0e41aa2120ca19d3aaf97c9e1feeaa04d7ab81584c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21479 (captured bytes SHA-256 `2114b2383f1f570693d839f5f2acf31a91410289095b0e46cc5b11e0ba73e260`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21479.html` (SHA-256 `a4a010148bcb54b21382901fb5338a1d389c86fa4201bbbabbc55216e4328a82`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 147

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
