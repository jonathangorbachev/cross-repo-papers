---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8DD3044532F1BF0C
title: "Large Learning Rates Impair Length Generalization"
authors: ["Anil Kamber", "Rahul Parhi"]
year: 2026
doi: "10.48550/arxiv.2611.35584"
doi_type: arxiv-repository-doi
arxiv: "2611.35584v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35584"
latest_url: "https://arxiv.org/abs/2611.35584"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36"
datacite_json_sha256: "076f98b5fbe19041d54cdbefcfe4c4f89f6aa1204c579129446461ad1caa5d42"
arxiv_abs_html_sha256: "8b330520442cfc108ee7f0f8a24098827ac1375a72e3bd5d8ed3990ba5517b9e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Large Learning Rates Impair Length Generalization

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

- `Digest: November 30–December 3`; ledger line 491; section: Model dynamics and physics; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Large Learning Rates Impair Length Generalization** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Studying a single-layer linear recurrent neural network overparameterized to realize any Markov parameter sequence over a fixed horizon, sufficiently large learning rates trigger edge-of-stability dynamics that converge to global minima with worse length generalization than smaller learning rates outside that regime. Within edge-of-stability runs, larger learning rates further harm length generalization and select minima with larger spectral radius on controllable and observable modes, explained via a closed-form expression for the training-loss maximum Hessian eigenvalue at any global minimum. ([abstract](https://arxiv.org/abs/2611.35584))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important training-physics and model-dynamics result challenging the assumption that large learning rates and edge-of-stability dynamics uniformly aid generalization, linking them directly to recurrent spectral radius and horizon extrapolation failure. Abstract-only: limits experiments to single-layer linear RNNs without multi-layer/nonlinear architectures, concrete learning-rate thresholds, or extrapolation length curves. ([abstract](https://arxiv.org/abs/2611.35584))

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

- Current record page: https://arxiv.org/abs/2611.35584
- Versioned PDF: https://arxiv.org/pdf/2611.35584v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-08.xml` (SHA-256 `00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35584 (captured bytes SHA-256 `076f98b5fbe19041d54cdbefcfe4c4f89f6aa1204c579129446461ad1caa5d42`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35584.html` (SHA-256 `8b330520442cfc108ee7f0f8a24098827ac1375a72e3bd5d8ed3990ba5517b9e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 491

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
