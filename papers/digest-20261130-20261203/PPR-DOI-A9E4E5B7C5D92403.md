---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A9E4E5B7C5D92403
title: "For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances"
authors: ["Alexander Shirnin", "Aleksey Kudelya"]
year: 2026
doi: "10.48550/arxiv.2609.19504"
doi_type: arxiv-repository-doi
arxiv: "2609.19504v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.19504"
latest_url: "https://arxiv.org/abs/2609.19504"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30"
datacite_json_sha256: "0b91c084e16d58c97c964e2b7500c400b0918a07b8c7d41d1d9c63694cae0a6b"
arxiv_abs_html_sha256: "e25e0423c85e7859eeea244384fb49d75751dc0f6073ba9c031c1f6a77cce6e0"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances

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

- `Digest: November 30–December 3`; ledger line 478; section: AI safety and alignment; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **For Your Eyes Only: Evaluating Coordination Between Isolated Language Model Instances** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Evaluates zero-shot tacit coordination between isolated model instances using For Your Eyes Only, a cooperative signalling game on 300 psycholinguistic word pairs across seven models from four families, measured by Double-Pass Success Rate to control for output bias. Most models lose coordination once constrained to avoid detectable signals while one frontier model stays near-perfect under filtering; models can also execute deliberate misdirection, and within-architecture coordination consistently beats cross-architecture coordination. ([abstract](https://arxiv.org/abs/2609.19504))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Useful safety and AI-control comparator probing whether independent model instances share tacit steganographic or bias-based channels without shared memory. Abstract-only: omits all seven model identities, exact Double-Pass Success Rates before and after filtering, filter criteria, and cross-architecture score gaps. ([abstract](https://arxiv.org/abs/2609.19504))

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

- Current record page: https://arxiv.org/abs/2609.19504
- Versioned PDF: https://arxiv.org/pdf/2609.19504v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-04.xml` (SHA-256 `2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.19504 (captured bytes SHA-256 `0b91c084e16d58c97c964e2b7500c400b0918a07b8c7d41d1d9c63694cae0a6b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2609.19504.html` (SHA-256 `e25e0423c85e7859eeea244384fb49d75751dc0f6073ba9c031c1f6a77cce6e0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 478

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
