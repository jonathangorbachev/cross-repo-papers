---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A95C1FB59BCB7F84
title: "Only Linear Constraints Survive Coarse-Graining: Evaluating Physics-Constrained Neural Operators on Stochastically Forced Turbulence"
authors: ["Michael Groom", "Rafael Oliveira"]
year: 2026
doi: "10.48550/arxiv.2610.07811"
doi_type: arxiv-repository-doi
arxiv: "2610.07811v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07811"
latest_url: "https://arxiv.org/abs/2610.07811"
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
categories: ["physics.flu-dyn", "physics.comp-ph"]
primary_category: "physics.flu-dyn"
digest_date: October 7
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b"
datacite_json_sha256: "1a4b4aa7fa601076548618a8b2b8eac9f1d9da14b09b48b675835f81680ba371"
arxiv_abs_html_sha256: "1b31abd90cce411a28e437781405ad1613cfcc8aa363567c9758ac1c52138741"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Only Linear Constraints Survive Coarse-Graining: Evaluating Physics-Constrained Neural Operators on Stochastically Forced Turbulence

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

- `Digest: October 7`; ledger line 352; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Only Linear Constraints Survive Coarse-Graining: Evaluating Physics-Constrained Neural Operators on Stochastically Forced Turbulence** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Shows that a physics-informed loss is only strictly valid if the equations being enforced are closed on the fields being fitted, so on coarse-grained, stochastically forced data nonlinear constraints do not commute with the filter while constant-coefficient linear constraints remain valid (for 2D incompressible Navier-Stokes: continuity and global momentum balance); enforcing these exactly via a closed-form projection on the output of a Fourier neural operator achieves a continuity error of 5.0×10⁻⁷ against 0.51 for a plain FNO and 0.17 for a physics-informed FNO. The projection costs an extra 2% of training time, takes the fraction of rollouts whose energy remains bounded at 448 steps from 0.18 to 0.87, and closing the global energy balance with a constant subgrid flux fitted from coarse training data removes the 20.9% energy deficit that enforcing the unclosed balance produces. ([abstract](https://arxiv.org/abs/2610.07811))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to 9D's structured-dynamics interests as a caution: consistency losses on coarse-grained observations encode an implicit closure and misbehave when the enforced equations are not closed, while exactly enforceable linear constraints are a tractable alternative. Abstract-only: transfer of the argument to latent robot-dynamics or world models, and the regime dependence of the reported numbers, are not established. ([abstract](https://arxiv.org/abs/2610.07811))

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

- Current record page: https://arxiv.org/abs/2610.07811
- Versioned PDF: https://arxiv.org/pdf/2610.07811v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-06.xml` (SHA-256 `90653c813ebd67e39bfbdcfa0d94a02ba6007371faf7067007e9981a852ab42b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07811 (captured bytes SHA-256 `1a4b4aa7fa601076548618a8b2b8eac9f1d9da14b09b48b675835f81680ba371`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 352

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

