---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F8695282B0D1AFAF
title: "Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading"
authors: ["Ali-Adeeb Abbas", "Esmaeil Seraj"]
year: 2026
doi: "10.48550/arxiv.2611.11894"
doi_type: arxiv-repository-doi
arxiv: "2611.11894v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11894"
latest_url: "https://arxiv.org/abs/2611.11894"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "9392ea41c79c0c22f3325d96f6378d76d7648df854112393a032aca0404623d0"
arxiv_abs_html_sha256: "3fa5223037a9724f064b9e928d39a29a625ef0ce69c7684324a4af560aca2e79"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading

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

- `Digest: November 10`; ledger line 241; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Distilling Instructions into Weights: Closed-Form Edits Fix a Robot Policy's Misreading** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Closed-form instruction distillation copies the per-layer effect of an explicit rewording into the language model's MLP weights, and on 128 held-out seeds the authors report success rising from 27 to 106 episodes, with 81 fixed and 2 broken, while an update of the same size in random directions leaves success unchanged and a variant storing 0.16% of the parameter count keeps most of the effect. The same edit lifts two other tasks without detectable harm on the remaining 13, does less or nothing when placed in the action expert or action head, and the authors warn that reruns with unchanged weights flip about a third of paired outcomes, so evaluations should pair seeds and rerun the unedited policy. ([abstract](https://arxiv.org/abs/2611.11894))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a clean case of a targeted weight intervention with a size-matched random-direction control, and its variance finding, a third of paired outcomes flipping with unchanged weights, is a direct constraint on how 9D should read any single-seed policy comparison. Abstract-only: the repair needs a known-good rewording to distil, it is shown on one policy and a small task set, and it is not established that the edit generalises beyond the instruction form it was distilled from. ([abstract](https://arxiv.org/abs/2611.11894))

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

- Current record page: https://arxiv.org/abs/2611.11894
- Versioned PDF: https://arxiv.org/pdf/2611.11894v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11894 (captured bytes SHA-256 `9392ea41c79c0c22f3325d96f6378d76d7648df854112393a032aca0404623d0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 241

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

