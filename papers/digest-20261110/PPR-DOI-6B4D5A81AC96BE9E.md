---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B4D5A81AC96BE9E
title: "When Are Nearby Experts Composable? Cross-Task Model Merging in Neural Thickets"
authors: ["Suxin Ji", "Hungtao Wan", "Mingjun Liu", "An Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.11177"
doi_type: arxiv-repository-doi
arxiv: "2611.11177v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11177"
latest_url: "https://arxiv.org/abs/2611.11177"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "b4120cf7aed2199be0384a71c4ff469f8d99a3bea4007c9988655cf69b891dd1"
arxiv_abs_html_sha256: "6565fb5830573edcacb4bc865ce3e0bd75ecf60a6865b0ec1930cf51c6961fe5"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# When Are Nearby Experts Composable? Cross-Task Model Merging in Neural Thickets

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

- `Digest: November 10`; ledger line 291; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **When Are Nearby Experts Composable? Cross-Task Model Merging in Neural Thickets** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper formulates expert-pair selection for joint base-relative retention, measured by strict joint success and worst-task gain with unconditional abstention accounting, and shows with an exact finite-difference decomposition and an arbitrarily small orthogonal counterexample that proximity and orthogonality alone do not make two experts composable. Across six checkpoints, 21 task pairs and five independent perturbation pools its quality-constrained spectral selection improves strict joint success over Top-1 averaging, and for the five models with at least 1.5B parameters matched quality-only, global-cosine and spectral ranking attain 49.1%, 50.5% and 53.1% joint success, with mean worst-task gain of +0.61 percentage points against 17.1% regression and 13.0% abstention. ([abstract](https://arxiv.org/abs/2611.11177))
- `Digest: November 10` relevance and boundary cell (verbatim): This is a measured case of group value being non-additive, because two items that each work alone can fail jointly, which is the interaction structure any per-datapoint value score must eventually represent. Abstract-only: the task suite, checkpoint family and selection budget are not given, the comparison covers four methods, and joint success on merged experts does not show that the same geometry predicts the value of adding a training example. ([abstract](https://arxiv.org/abs/2611.11177))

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

- Current record page: https://arxiv.org/abs/2611.11177
- Versioned PDF: https://arxiv.org/pdf/2611.11177v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11177 (captured bytes SHA-256 `b4120cf7aed2199be0384a71c4ff469f8d99a3bea4007c9988655cf69b891dd1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 291

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

