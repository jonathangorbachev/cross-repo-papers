---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C6AA3C6E3C6D2D59
title: "The Geometry of Language Model Logits: Generic Structure and Learned Departures"
authors: ["Swathi Shree Narashiman", "Aravind Ramana Venkatramanan", "Nambi Seshadri"]
year: 2026
doi: "10.48550/arxiv.2610.18520"
doi_type: arxiv-repository-doi
arxiv: "2610.18520v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.18520"
latest_url: "https://arxiv.org/abs/2610.18520"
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
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30"
datacite_json_sha256: "34530b8a883d305b3bc68640d1dc0d2abe429b5134a785f987480217e0a74f21"
arxiv_abs_html_sha256: "86eb9d5ba6cf3733695477e74fe061081cb59ff3eca384b010c40ef48438204a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Geometry of Language Model Logits: Generic Structure and Learned Departures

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

- `Digest: November 30–December 3`; ledger line 355; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Geometry of Language Model Logits: Generic Structure and Learned Departures** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Across prediction contexts, architectures, and scales, ordered vocabulary-head logits follow a log-linear rank law z_(r) ≈ μ - α log r that emerges progressively during pretraining. While generic order-statistic baselines reproduce the log-linear shape, trained language models reach slopes α ≈ 1.4-1.7 compared with α ≈ 0.2 at initialization, and α correlates with predictive performance. ([abstract](https://arxiv.org/abs/2610.18520))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Clean empirical law for pretraining dynamics and output-head geometry that separates generic extreme-value statistics from learned spectral sharpening. Abstract-only: omits which architectures and scales were measured, correlation magnitudes between α and loss, and how α behaves under post-training. ([abstract](https://arxiv.org/abs/2610.18520))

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

- Current record page: https://arxiv.org/abs/2610.18520
- Versioned PDF: https://arxiv.org/pdf/2610.18520v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-04.xml` (SHA-256 `2bda8bed44f095f5971faeae94f0953be7f0c2f450530de8c2fc0d80fb5d8c30`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.18520 (captured bytes SHA-256 `34530b8a883d305b3bc68640d1dc0d2abe429b5134a785f987480217e0a74f21`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2610.18520.html` (SHA-256 `86eb9d5ba6cf3733695477e74fe061081cb59ff3eca384b010c40ef48438204a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 355

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
