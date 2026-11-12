---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7C7FF849FA621E2D
title: "XS-VLA: Teaching Tiny Vision-Language-Action Models with Spatial Supervision and Demonstration Conditioning"
authors: ["Iok Tong Lei", "Ying Jie Yap", "Wei Huang", "Qingchen Xie", "Qianzhi Li", "Yujie Zhang", "Xiaolong Liu", "Zhidong Deng"]
year: 2026
doi: "10.48550/arxiv.2607.04171"
doi_type: arxiv-repository-doi
arxiv: "2607.04171v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2607.04171"
latest_url: "https://arxiv.org/abs/2607.04171"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846"
datacite_json_sha256: "bf82e7c80fab6e2e39c9b6cb5fe78887fca98e67c7d2ca4ea8e80ead6efda9c9"
arxiv_abs_html_sha256: "a27c1b1a0b3608c12cecacacfc34e239bc2ac45523bd01e563b9a2f71c2c7466"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# XS-VLA: Teaching Tiny Vision-Language-Action Models with Spatial Supervision and Demonstration Conditioning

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

- `Digest: November 11`; ledger line 223; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **XS-VLA: Teaching Tiny Vision-Language-Action Models with Spatial Supervision and Demonstration Conditioning** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v5; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper presents XS-VLA, a staged training framework that initializes a compact backbone with coarse-grained spatial distillation from teacher-derived region labels and then trains an action-space velocity field conditioned on a demonstration latent with latent flow matching and KL regularization, deploying a policy with 243.99M parameters and no teacher or posterior encoder. It reports 90.25% average LIBERO success in each of two training seeds versus 86.00% for a SmolVLA-0.25B base trained under the same settings, and average strict success rising from 21.7% to 65.0% on three Mobile ALOHA tasks, with matched image pretraining and Huber/MSE controls for both stages. ([abstract](https://arxiv.org/abs/2607.04171))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a compact-VLA training comparator with a same-setting baseline, which is what 9D's robotics program needs when asking whether auxiliary supervision or a larger base model earns a success gain. Abstract-only: two seeds are reported and both are stated as identical, the tasks are LIBERO and three Mobile ALOHA tasks, and no data-scale or compute accounting is given, so the abstract cannot establish that the gain survives seed variation or transfers beyond those suites. ([abstract](https://arxiv.org/abs/2607.04171))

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

- Current record page: https://arxiv.org/abs/2607.04171
- Versioned PDF: https://arxiv.org/pdf/2607.04171v5
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-06.xml` (SHA-256 `27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.04171 (captured bytes SHA-256 `bf82e7c80fab6e2e39c9b6cb5fe78887fca98e67c7d2ca4ea8e80ead6efda9c9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 223

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

