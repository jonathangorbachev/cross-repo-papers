---
type: paper
provenance: external-literature
paper_id: PPR-DOI-64230D49DCDC2BC6
title: "Attribution-Based Compensation Is Incentive-Incompatible for LLMs"
authors: ["Matthew Keating", "Rasmus Torp", "Shailen Smith", "Michael A. Casey", "Adam Breuer"]
year: 2026
doi: "10.48550/arxiv.2611.35652"
doi_type: arxiv-repository-doi
arxiv: "2611.35652v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35652"
latest_url: "https://arxiv.org/abs/2611.35652"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: 40th Conference on Neural Information Processing Systems (NeurIPS 2026), ATTRIB Workshop: Attributing Model Behavior at Scale: Data Attribution and Provenance (2026)"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36"
datacite_json_sha256: "c87137c6b4d430f1f849ef622f93891b7a0b090297036fa5b2f43f11a9b2ad81"
arxiv_abs_html_sha256: "5ef004f18e27577054e38f185d75f7f95a478548a8da258bf1bcebd8907f249b"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Attribution-Based Compensation Is Incentive-Incompatible for LLMs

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

- `Digest: November 30–December 3`; ledger line 572; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Attribution-Based Compensation Is Incentive-Incompatible for LLMs** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Shows that author-compensation frameworks built on mainstream data attribution methods (including TRAK and LoGra) are incentive-incompatible and vulnerable to FU-attacks—fine-tuning on authors' data and/or unlearning on copyright-free data—without querying the attribution mechanism or altering source data. On NanoGPT with TRAK attribution, these attacks reduce all authors' compensation by 62.5% while preserving author-style generation according to an LLM judge, albeit with some validation accuracy drop. ([abstract](https://arxiv.org/abs/2611.35652))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to data attribution interpretability, post-training unlearning, and AI governance, demonstrating how standard fine-tuning and unlearning operations can misdirect influence attribution toward copyright-free data. Abstract-only: reports quantitative results only for NanoGPT with TRAK, omitting the validation-accuracy drop, LLM-judge calibration, and LoGra attack metrics. ([abstract](https://arxiv.org/abs/2611.35652))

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

- Current record page: https://arxiv.org/abs/2611.35652
- Versioned PDF: https://arxiv.org/pdf/2611.35652v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-08.xml` (SHA-256 `00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35652 (captured bytes SHA-256 `c87137c6b4d430f1f849ef622f93891b7a0b090297036fa5b2f43f11a9b2ad81`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35652.html` (SHA-256 `5ef004f18e27577054e38f185d75f7f95a478548a8da258bf1bcebd8907f249b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 572

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
