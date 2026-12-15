---
type: paper
provenance: external-literature
paper_id: PPR-DOI-766CCBDE5961FE31
title: "Divergence of Learning Dynamics and Compactification on Quiver Moduli"
authors: ["Siu-Cheong Lau"]
year: 2026
doi: "10.48550/arxiv.2612.22491"
doi_type: arxiv-repository-doi
arxiv: "2612.22491v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22491"
latest_url: "https://arxiv.org/abs/2612.22491"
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
categories: ["cs.LG", "math.OC"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804"
datacite_json_sha256: "04c9746b01beb8a2c6c380a487739f93eae32136b2fa1c6b919208514344794f"
arxiv_abs_html_sha256: "3db1dc71b13cd37a18ca5bb2ea8413d7f4f9226350fcc4558807641d3d594f35"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Divergence of Learning Dynamics and Compactification on Quiver Moduli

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

- `Digest: December 15`; ledger line 279; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Divergence of Learning Dynamics and Compactification on Quiver Moduli** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): For smooth regression networks with a shared scalar affine bottleneck on datasets with p >= 1 features and at least p+2 observations, the authors prove an open set of initializations under Euclidean gradient flow exhibits t^{1/3} output-weight divergence while still admitting strict descent, and compactify the loss onto framed quiver moduli where a quiver-path metric crosses chart boundaries in finite time (illustrated on BoolQ features). They also prove almost-sure SGD convergence to the critical set and show normalized frames reduce next-byte prediction test loss versus fixed coordinates in all 48 paired comparisons across six frozen predictors. ([abstract](https://arxiv.org/abs/2612.22491))
- `Digest: December 15` relevance and boundary cell (verbatim): Contributes formal learning-dynamics theory explaining Euclidean weight-norm divergence and introducing a geometric compactification that improves optimization traversal. Abstract-only: omits loss-reduction effect sizes and variance across the 48 next-byte comparisons, training budgets, and tests on end-to-end transformers. ([abstract](https://arxiv.org/abs/2612.22491))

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

- Current record page: https://arxiv.org/abs/2612.22491
- Versioned PDF: https://arxiv.org/pdf/2612.22491v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-07.xml` (SHA-256 `5f67fec875000c9dab5f82283e05ae97eef439ca961f765da3301732eb0ec804`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.22491 (captured bytes SHA-256 `04c9746b01beb8a2c6c380a487739f93eae32136b2fa1c6b919208514344794f`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.22491.html` (SHA-256 `3db1dc71b13cd37a18ca5bb2ea8413d7f4f9226350fcc4558807641d3d594f35`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 279

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
