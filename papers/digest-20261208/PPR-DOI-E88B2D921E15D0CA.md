---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E88B2D921E15D0CA
title: "Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts"
authors: ["Andrei Cristian Popescu", "Haitz Sáez de Ocáriz Borde", "Pietro Liò"]
year: 2026
doi: "10.48550/arxiv.2607.20519"
doi_type: arxiv-repository-doi
arxiv: "2607.20519v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2607.20519"
latest_url: "https://arxiv.org/abs/2607.20519"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d"
datacite_json_sha256: "b50175d2deaa295151e2f47d0e036f655f2c995e42db3fd7dcbeb0072db00425"
arxiv_abs_html_sha256: "fc2091e1b0d825a00c614dfa01b570372c3f834ca7a1510af4cc7cdd1d733219"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts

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

- `Digest: December 8`; ledger line 165; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Adaptive Depth in Looped Transformers: Diagnosing Learned Halting Gates and Trajectory Readouts** · P2
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Diagnoses adaptive depth in looped Transformers across modular arithmetic, binary parity, and Ouro-1.4B and 2.6B checkpoints by separating trajectory formation from exit readout. Fixed-prior depth supervision creates difficulty-aware trajectories where simple post-hoc confidence readouts often match or outperform learned linear and MLP gates, localizing halting failures to joint gate-induced trajectory distortion while showing lower average exit depth in Ouro yields measured inference latency savings. ([abstract](https://arxiv.org/abs/2607.20519))
- `Digest: December 8` relevance and boundary cell (verbatim): Clarifies a training-dynamics and adaptive test-time compute bottleneck in looped Transformers by showing joint halting supervision degrades intermediate state trajectories. Abstract-only: omits exact accuracy-compute Pareto curves, measured latency reductions, synthetic task lengths, and hyperparameter details of the fixed-prior versus ponder baselines. ([abstract](https://arxiv.org/abs/2607.20519))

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

- Current record page: https://arxiv.org/abs/2607.20519
- Versioned PDF: https://arxiv.org/pdf/2607.20519v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-01.xml` (SHA-256 `0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.20519 (captured bytes SHA-256 `b50175d2deaa295151e2f47d0e036f655f2c995e42db3fd7dcbeb0072db00425`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2607.20519.html` (SHA-256 `fc2091e1b0d825a00c614dfa01b570372c3f834ca7a1510af4cc7cdd1d733219`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 165

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
