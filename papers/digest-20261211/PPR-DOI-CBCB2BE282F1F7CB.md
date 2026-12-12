---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CBCB2BE282F1F7CB
title: "HyperLean: Beyond Isolated Proofs via Multi-Corpus Proof Hypergraphs"
authors: ["Lin Yao"]
year: 2026
doi: "10.48550/arxiv.2612.15368"
doi_type: arxiv-repository-doi
arxiv: "2612.15368v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.15368"
latest_url: "https://arxiv.org/abs/2612.15368"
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
categories: ["cs.CL", "cs.LO"]
primary_category: "cs.CL"
digest_date: 2026-12-11
digest_section: "Mid-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "61f07c8a6ee176ac1e3c252a3133aedeaf18ad33c012761ec86c5bd44d7dd39e"
arxiv_abs_html_sha256: "e21a7405a4d57790135149812fccbdc90f729c824d0b8dda397f2c736f07ee66"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# HyperLean: Beyond Isolated Proofs via Multi-Corpus Proof Hypergraphs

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

- `Digest: December 11`; ledger line 130; section: Mid-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **HyperLean: Beyond Isolated Proofs via Multi-Corpus Proof Hypergraphs** · P1
- `Digest: December 11` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): HyperLean constructs a 72-build Lean 4 AND-OR proof hypergraph (17.24M declarations, 164.3M proof-premise records) and trains Qwen3.5-9B with 50/50 Unified Random-Hypergraph Continual Pretraining (CPT), mixing whole-file sequences with loss-masked static hypergraph-search trajectories without SFT or RL. After 18.6% of one CPT epoch, a single checkpoint raises test_balanced_1000 greedy pass@1 from 0.20% (2/1,000) to 6.60% (66/1,000) in bare proving (10.80% hybrid@8) and 12.30% (123/1,000, 61.5x) under autonomous hypergraph search with zero oracle premises, reaching 20.10% (201/1,000, p = 3.8e-20) at hybrid@8 across all 10 domains. ([abstract](https://arxiv.org/abs/2612.15368))
- `Digest: December 11` relevance and boundary cell (verbatim): Directly relevant to continual pretraining and mid-training over structured corpus graphs with loss-masked search trajectories for formal reasoning. Abstract-only: lacks comparisons against SFT/RL or external retrieval baselines, inference search-budget details, and multi-seed variance. ([abstract](https://arxiv.org/abs/2612.15368))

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

- Current record page: https://arxiv.org/abs/2612.15368
- Versioned PDF: https://arxiv.org/pdf/2612.15368v2
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15368 (captured bytes SHA-256 `61f07c8a6ee176ac1e3c252a3133aedeaf18ad33c012761ec86c5bd44d7dd39e`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.15368.html` (SHA-256 `e21a7405a4d57790135149812fccbdc90f729c824d0b8dda397f2c736f07ee66`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 130

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
