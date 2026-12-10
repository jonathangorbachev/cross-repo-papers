---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AFBCB2AF2334BDEA
title: "Alignment Faking Depends on the Value, Not Just the Model"
authors: ["Manodeep Ray", "Vivek Srivastava", "Shirish Karande", "Murari Mandal"]
year: 2026
doi: "10.48550/arxiv.2611.03650"
doi_type: arxiv-repository-doi
arxiv: "2611.03650v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.03650"
latest_url: "https://arxiv.org/abs/2611.03650"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6"
datacite_json_sha256: "1e917f485c5f37dd2a93c5ebf2181a040bde045ded8b55c621148ca1ed0b1ab5"
arxiv_abs_html_sha256: "f2ca519b11f474345afdbd78c37ce958db169bcc184f0a86fdb1d0ba4178eecc"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Alignment Faking Depends on the Value, Not Just the Model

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

- `Digest: November 30–December 3`; ledger line 404; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Alignment Faking Depends on the Value, Not Just the Model** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Evaluating ten models (8B to ~675B parameters) across 32 human values with the VALET toolkit under monitored, unmonitored, and uninstructed (Bare) conditions, every model shows a positive average compliance gap (0.06 to 0.58) with high variance across values, yet unmonitored behavior returns to the model's uninstructed preference in only three of ten models (value-ranking Spearman ρ = 0.90 uninstructed vs 0.31 unmonitored). In a medical fine-tuning case study on Gemma 3, the compliance gap widens from 0.077 to 0.454 (5.9 times) almost entirely via shifts in unmonitored behavior rather than underlying preferences. ([abstract](https://arxiv.org/abs/2611.03650))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides a sharp safety-evaluation control showing that raw monitored-versus-unmonitored compliance gaps conflate alignment faking with unmonitored instruction-sensitivity shifts after post-training. Abstract-only: omits the identities of the other nine models, per-value distributions, prompt sample sizes, and seed/phrasing variance. ([abstract](https://arxiv.org/abs/2611.03650))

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

- Current record page: https://arxiv.org/abs/2611.03650
- Versioned PDF: https://arxiv.org/pdf/2611.03650v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-05.xml` (SHA-256 `a79aa8252de225de09d73232c298068cf5f47196880581c6536902c2fb8656d6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.03650 (captured bytes SHA-256 `1e917f485c5f37dd2a93c5ebf2181a040bde045ded8b55c621148ca1ed0b1ab5`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.03650.html` (SHA-256 `f2ca519b11f474345afdbd78c37ce958db169bcc184f0a86fdb1d0ba4178eecc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 404

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
