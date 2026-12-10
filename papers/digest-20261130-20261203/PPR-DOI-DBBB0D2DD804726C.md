---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DBBB0D2DD804726C
title: "Square-Root Error Amplification in Proper Autoregressive Learning"
authors: ["Tao Jiang", "Haoyu Zhang", "Yunhe LI", "Shaowei Cai"]
year: 2026
doi: "10.48550/arxiv.2611.40738"
doi_type: arxiv-repository-doi
arxiv: "2611.40738v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40738"
latest_url: "https://arxiv.org/abs/2611.40738"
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
categories: ["cs.LG", "cs.DS"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "4ec62b815f4015d745c5be7c8fb47c51e681d8e00c275106b934d1ef095ae142"
arxiv_abs_html_sha256: "6a0458866c9b0771bb0e8e1a97deae3cbfc9cec9761e2e25ee87d99a999e71e6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Square-Root Error Amplification in Proper Autoregressive Learning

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

- `Digest: November 30–December 3`; ledger line 575; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Square-Root Error Amplification in Proper Autoregressive Learning** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): For binary autoregressive linear models with bounded parameters and features under misspecification, the authors construct a polynomial-time proper learner with squared Hellinger error amplification factor O(min{d, sqrt(H)}) (for dimension d and sequence length H) alongside an adaptive oracle inequality. Assuming NP is not in BPP, they prove no polynomial-time proper learner achieves o(sqrt(H)) uniformly over d, establishing square-root amplification in H as the sharp computational price of proper autoregressive learning compared to computationally unconstrained constant-factor bounds. ([abstract](https://arxiv.org/abs/2611.40738))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Sharpens theoretical bounds on exposure bias and autoregressive training-inference mismatch for pre-training and sequence modeling theory. Abstract-only: restricted to binary autoregressive linear models with bounded parameters and features, with no empirical validation on neural architectures or finite-sample constant factors. ([abstract](https://arxiv.org/abs/2611.40738))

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

- Current record page: https://arxiv.org/abs/2611.40738
- Versioned PDF: https://arxiv.org/pdf/2611.40738v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40738 (captured bytes SHA-256 `4ec62b815f4015d745c5be7c8fb47c51e681d8e00c275106b934d1ef095ae142`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40738.html` (SHA-256 `6a0458866c9b0771bb0e8e1a97deae3cbfc9cec9761e2e25ee87d99a999e71e6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 575

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
