---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7EE82EA3598BA4AE
title: "Silver rate is sharp for gradient descent"
authors: ["Yechan Jeong", "Youngjoon Hong"]
year: 2026
doi: "10.48550/arxiv.2611.30100"
doi_type: arxiv-repository-doi
arxiv: "2611.30100v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.30100"
latest_url: "https://arxiv.org/abs/2611.30100"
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
categories: ["math.OC"]
primary_category: "math.OC"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "5cfd42a6d749535d5f91cb1221930ee1b035053d2bfafd279ff77d0579d0fcfb"
arxiv_abs_html_sha256: "7bc6aba710d1707f1b20ff127edf5870c21a88eecaca2c09e4619ec8d99361f4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Silver rate is sharp for gradient descent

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

- `Digest: November 30–December 3`; ledger line 151; section: Pre-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Silver rate is sharp for gradient descent** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): For gradient descent with any predetermined real stepsize schedule of length n, the authors prove worst-case lower bounds scaling as n^-p (with p = log_2(1+sqrt(2)) ≈ 1.2716) for smooth convex objectives and κ^(1/p) log(1/ε) steps for smooth strongly convex objectives. These lower bounds match the silver stepsize schedule rates up to constant factors (for 0 < ε <= 1/2 in the strongly convex case), settling the Altschuler–Parrilo conjecture that silver rates are optimal. ([abstract](https://arxiv.org/abs/2611.30100))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Establishes sharp worst-case optimization limits for non-momentum deterministic gradient schedules in model dynamics and optimization theory. Abstract-only: purely theoretical worst-case analysis that leaves open exact constant factors, stochastic or adaptive optimizers, and non-convex deep learning behavior. ([abstract](https://arxiv.org/abs/2611.30100))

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

- Current record page: https://arxiv.org/abs/2611.30100
- Versioned PDF: https://arxiv.org/pdf/2611.30100v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.30100 (captured bytes SHA-256 `5cfd42a6d749535d5f91cb1221930ee1b035053d2bfafd279ff77d0579d0fcfb`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.30100.html` (SHA-256 `7bc6aba710d1707f1b20ff127edf5870c21a88eecaca2c09e4619ec8d99361f4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 151

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
