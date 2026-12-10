---
type: paper
provenance: external-literature
paper_id: PPR-DOI-611EDBA26F75F91D
title: "Find, Count and Fix Wrong Labels from a Trained Model, without Clean Labels or Shared Data"
authors: ["Yuchen Li", "Zongqi Fan", "Xintong Li", "Nguyen H. Tran", "Ken-Tye Yong"]
year: 2026
doi: "10.48550/arxiv.2611.22449"
doi_type: arxiv-repository-doi
arxiv: "2611.22449v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.22449"
latest_url: "https://arxiv.org/abs/2611.22449"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "6de33cbbcf4d963574f53a06478a1328ba66cb338cdceb9e600632c0937f739f"
arxiv_abs_html_sha256: "7e2daf988f02b6e0371e4ee513cf6aa64fd0f4663eae5f7c27dc9b2badbdfae9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Find, Count and Fix Wrong Labels from a Trained Model, without Clean Labels or Shared Data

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

- `Digest: November 30–December 3`; ledger line 132; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Find, Count and Fix Wrong Labels from a Trained Model, without Clean Labels or Shared Data** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Normalized per-example gradient allocations from a trained model flag mislabeled training examples when relabeling as the nearest other class fits the allocation better, requiring no threshold, clean data, held-out set, or further training. Even after fitting 99-100% of wrong labels, the audit achieves 0.94-0.96 AUC on the noisiest CIFAR-10N split (vs. 0.73-0.76 for loss, gradient norm, and self-influence), leads across 22 image and 9 text settings up to 1,000 classes, and retraining without flagged examples raises test accuracy by up to 47 points while auditing 5,000 images in 14 to 27 seconds on one GPU. ([abstract](https://arxiv.org/abs/2611.22449))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to pre/mid-training data curation and broad ML by extracting label-noise audits from final model weights without needing clean validation data or sharing raw inputs. Abstract-only: lacks model architectures, per-dataset noise levels, false-positive rates on clean examples, and comparisons against methods granted a small clean set. ([abstract](https://arxiv.org/abs/2611.22449))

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

- Current record page: https://arxiv.org/abs/2611.22449
- Versioned PDF: https://arxiv.org/pdf/2611.22449v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.22449 (captured bytes SHA-256 `6de33cbbcf4d963574f53a06478a1328ba66cb338cdceb9e600632c0937f739f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.22449.html` (SHA-256 `7e2daf988f02b6e0371e4ee513cf6aa64fd0f4663eae5f7c27dc9b2badbdfae9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 132

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
