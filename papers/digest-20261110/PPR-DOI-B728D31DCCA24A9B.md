---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B728D31DCCA24A9B
title: "Linear Generator Networks for Nonlinear Partial Differential Equations"
authors: ["Shafayeth Jamil", "Rehan Kapadia"]
year: 2026
doi: "10.48550/arxiv.2603.29264"
doi_type: arxiv-repository-doi
arxiv: "2603.29264v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2603.29264"
latest_url: "https://arxiv.org/abs/2603.29264"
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
categories: ["cs.LG", "physics.flu-dyn"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "5e696fa08c8d6c7f13377faa36cda70b1ede34fb608ed1c90c7b8b2828edb8c6"
arxiv_abs_html_sha256: "fa01138337110ba2d27771cd43f0acf7b1376c5b51d5d2f2922dfc9731cd3d08"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Linear Generator Networks for Nonlinear Partial Differential Equations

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

- `Digest: November 10`; ledger line 209; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Linear Generator Networks for Nonlinear Partial Differential Equations** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): LGN-KM is a neural operator that learns a nonlinear lift together with a continuous-time linear generator decomposed as a skew-symmetric conservative part minus a positive-definite diagonal dissipation, so stability holds by construction and the eigenstructure of the lifted dynamics is exposed. On 2D Navier-Stokes turbulence the generator yields a multi-branch dispersion relation and models trained independently at viscosities 100 times apart learn the same coupling spectrum with R2 = 0.87, and on optical-fiber pulses it recovers group-velocity dispersion to within 3.1% with no fitted constant. ([abstract](https://arxiv.org/abs/2603.29264))
- `Digest: November 10` relevance and boundary cell (verbatim): Adjacent to the structured-transition program: a generator split into conservative and dissipative parts, with the spectrum readable and stability guaranteed, is a template for a latent transition operator whose modes can be inspected rather than only rolled out. Abstract-only: the training data, resolution and evaluation protocol for the turbulence and fiber results are not given, and none of the three systems is a learned world model of an agent, so transfer to latent world models is untested. ([abstract](https://arxiv.org/abs/2603.29264))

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

- Current record page: https://arxiv.org/abs/2603.29264
- Versioned PDF: https://arxiv.org/pdf/2603.29264v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.29264 (captured bytes SHA-256 `5e696fa08c8d6c7f13377faa36cda70b1ede34fb608ed1c90c7b8b2828edb8c6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 209

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

