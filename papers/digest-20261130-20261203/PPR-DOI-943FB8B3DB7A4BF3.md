---
type: paper
provenance: external-literature
paper_id: PPR-DOI-943FB8B3DB7A4BF3
title: "Inference-Time Weak-to-Strong Transfer for Efficient Distillation"
authors: ["Yuxiao Yang", "Shangzhe Li", "Tianrun Yu", "Kaixiang Zhao", "Taylor W. Killian", "Weitong Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.35245"
doi_type: arxiv-repository-doi
arxiv: "2611.35245v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35245"
latest_url: "https://arxiv.org/abs/2611.35245"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "9cfc64dc6b9e9a2cf938eb6b8c7b0172cc935d9273d03287fcff7ee9f297b202"
arxiv_abs_html_sha256: "11fd49254e0cd7b5fc5fac7642869a08cb50d72385f49888b2d35d8e0085c943"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Inference-Time Weak-to-Strong Transfer for Efficient Distillation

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

- `Digest: November 30–December 3`; ledger line 242; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Inference-Time Weak-to-Strong Transfer for Efficient Distillation** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Using the closed-form policy of a KL-regularized distillation objective, inference-time weak-to-strong transfer applies small-teacher guidance to frozen students to rank supervision sources—tracking trained Direct-OPD checkpoint trends—and drives inference-time-guided rejection fine-tuning (IT-RFT) on verified trajectories. Across math, code, and instruction following, IT-RFT achieves competitive or higher performance than OPD baselines with up to 7.3x fewer GPU-hours in mixed-domain distillation, with student-conditioned weak-teacher responses outperforming direct responses from more capable models. ([abstract](https://arxiv.org/abs/2611.35245))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Practical post-training distillation and weak-to-strong generalization method that eliminates repeated student training runs for teacher selection and improves compute efficiency. Abstract-only: omits absolute benchmark scores, model families and sizes, verification criteria, and per-domain compute breakdowns. ([abstract](https://arxiv.org/abs/2611.35245))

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

- Current record page: https://arxiv.org/abs/2611.35245
- Versioned PDF: https://arxiv.org/pdf/2611.35245v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35245 (captured bytes SHA-256 `9cfc64dc6b9e9a2cf938eb6b8c7b0172cc935d9273d03287fcff7ee9f297b202`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35245.html` (SHA-256 `11fd49254e0cd7b5fc5fac7642869a08cb50d72385f49888b2d35d8e0085c943`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 242

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
