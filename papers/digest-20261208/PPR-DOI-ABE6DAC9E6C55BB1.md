---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ABE6DAC9E6C55BB1
title: "Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?"
authors: ["Wenlong Wang", "Fergal Reid"]
year: 2026
doi: "10.48550/arxiv.2609.01924"
doi_type: arxiv-repository-doi
arxiv: "2609.01924v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.01924"
latest_url: "https://arxiv.org/abs/2609.01924"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee"
datacite_json_sha256: "91e9dd97c19a1337be1a56ebb5e7e32dba19dc7ad328a8b2976c8d094fb5569a"
arxiv_abs_html_sha256: "62e62219278927e4fa2700a414affd3586149dc1caf59aae5064a668ce6879c1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?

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

- `Digest: December 8`; ledger line 240; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Looped Transformers under the Jacobian Lens: Does the Global Workspace Survive Recurrence?** · P1
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Applies the Jacobian lens to two looped transformers (Ouro and Huginn) beside three standard transformers, showing a single final-layer lens fails in Ouro's earlier loops because a mean Jacobian carries unstated prompt concepts on 90% of test questions inside a loop and 19% across a loop boundary. With one lens per iteration, Ouro's later loops cancel most of the handed state and rewrite it—retaining a second-loop answer edit on only 18.7% of questions versus 56.1% and 74.4% in two standard transformers—while Huginn is readable only in a short window before each target (staying readable only while prompt-fed at every recurrence) and editable only in the last window. ([abstract](https://arxiv.org/abs/2609.01924))
- `Digest: December 8` relevance and boundary cell (verbatim): Sharp mechanistic interpretability and dynamics result showing that the looped transformer Ouro cancels and rebuilds intermediate states across later loops rather than maintaining a persistent global workspace, while Huginn exhibits narrower readability and editability windows. Abstract-only: omits benchmark tasks, sample counts, model sizes, standard transformer identities, and criteria defining successful edits or readability windows. ([abstract](https://arxiv.org/abs/2609.01924))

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

- Current record page: https://arxiv.org/abs/2609.01924
- Versioned PDF: https://arxiv.org/pdf/2609.01924v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-02.xml` (SHA-256 `3d7e73d491927dc93cdd5005f492da3324e7bb7146c4d86bc2796d4b1b119cee`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.01924 (captured bytes SHA-256 `91e9dd97c19a1337be1a56ebb5e7e32dba19dc7ad328a8b2976c8d094fb5569a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2609.01924.html` (SHA-256 `62e62219278927e4fa2700a414affd3586149dc1caf59aae5064a668ce6879c1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 240

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
