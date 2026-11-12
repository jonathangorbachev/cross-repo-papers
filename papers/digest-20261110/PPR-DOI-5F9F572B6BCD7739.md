---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5F9F572B6BCD7739
title: "Language model capabilities fail in a shared, predictable order under compression and perturbation"
authors: ["Zhixiang Wang", "Ulas Bagci"]
year: 2026
doi: "10.48550/arxiv.2611.11695"
doi_type: arxiv-repository-doi
arxiv: "2611.11695v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11695"
latest_url: "https://arxiv.org/abs/2611.11695"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "ed364721a7e5099580f3eed133127fbbb981eef422eaf47c137a20aacb6dbe71"
arxiv_abs_html_sha256: "e2154c6663a234d4976c5c2561b04b70b69ad04ec4ab04c89c0ea782737da694"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Language model capabilities fail in a shared, predictable order under compression and perturbation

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

- `Digest: November 10`; ledger line 386; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Language model capabilities fail in a shared, predictable order under compression and perturbation** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Applying seven perturbation and compression methods to eight instruction-tuned models and scoring 16 tasks in four answer formats against preregistered predictions, the authors report that short-answer capabilities failed in nearly the same order under four random perturbations with different mechanisms, at a median correlation of 0.90, and within each model under pruning and quantization at 0.875. Fragility profiles measured under random perturbation predicted which tasks and facts compression removes first and, after four-task calibration, held-out task accuracy with a median absolute error of 0.11-0.12 against 0.20-0.21 for uniform decline, though the order did not transfer across models under GPTQ quantization or hold for long-form tasks. ([abstract](https://arxiv.org/abs/2611.11695))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a rare prospective test of whether a measured profile predicts what a learner retains, with preregistered predictions and an explicit failure report on long-form tasks, the shape 9D's learnability metrics need. Abstract-only: prediction is at the level of task order and aggregate held-out accuracy rather than per-example value, and with no interval around the median errors the four-task calibration cost is not established as small. ([abstract](https://arxiv.org/abs/2611.11695))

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

- Current record page: https://arxiv.org/abs/2611.11695
- Versioned PDF: https://arxiv.org/pdf/2611.11695v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11695 (captured bytes SHA-256 `ed364721a7e5099580f3eed133127fbbb981eef422eaf47c137a20aacb6dbe71`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 386

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

