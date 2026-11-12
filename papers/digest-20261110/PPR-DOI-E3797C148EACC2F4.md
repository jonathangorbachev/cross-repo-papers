---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3797C148EACC2F4
title: "Characterizing Learning in Deep Neural Networks using Tractable Algorithmic Complexity Analysis"
authors: ["Pedram Bakhtiarifard", "Sophia N. Wilson", "Mahmoud H. A. Afifi", "Jonathan Wenshøj", "Raghavendra Selvan"]
year: 2026
doi: "10.48550/arxiv.2605.15551"
doi_type: arxiv-repository-doi
arxiv: "2605.15551v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.15551"
latest_url: "https://arxiv.org/abs/2605.15551"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "a7a5633d9e343b82e4a81526c2585e299326d944a3585f3693011c9b1e084e4b"
arxiv_abs_html_sha256: "ddde829fad5c7634cb029dcf238194abf4706aa56893651417e9f5315f8b3522"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Characterizing Learning in Deep Neural Networks using Tractable Algorithmic Complexity Analysis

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

- `Digest: November 10`; ledger line 360; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Characterizing Learning in Deep Neural Networks using Tractable Algorithmic Complexity Analysis** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Introduces the Quantized Block Decomposition method, which quantizes network weights to a finite alphabet and aggregates per bit-plane Coding Theorem Method estimates so that Kolmogorov-Chaitin-Solomonoff complexity can be estimated for non-binary objects such as network weights. The authors report that this complexity decreases as models learn, scales with the data budget, increases during overfitting, follows the delayed generalization observed in grokking, correlates with generalization performance, and resides predominantly in the most significant bit-planes. ([abstract](https://arxiv.org/abs/2605.15551))
- `Digest: November 10` relevance and boundary cell (verbatim): A compression-based learning-phase measure that could serve as a cheap diagnostic of whether a learner is still absorbing structure or has begun to memorize, which is the kind of internal signal the interpretability and data-value programmes would want to test prospectively rather than retrospectively. Abstract-only: the abstract gives no estimator variance, no comparison against held-out performance under matched data, and no evidence that the measure would change a data or checkpoint decision. ([abstract](https://arxiv.org/abs/2605.15551))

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

- Current record page: https://arxiv.org/abs/2605.15551
- Versioned PDF: https://arxiv.org/pdf/2605.15551v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.15551 (captured bytes SHA-256 `a7a5633d9e343b82e4a81526c2585e299326d944a3585f3693011c9b1e084e4b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 360

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

