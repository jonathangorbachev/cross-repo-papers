---
type: paper
provenance: external-literature
paper_id: PPR-DOI-960214C4BB3D5A7D
title: "Can Video Generation Models Really Learn to Reason?"
authors: ["Hongji Chen", "Jingqi Tong", "Hangcheng Li", "Mingzhe Li", "Yurong Mou", "Yongzhuo Yang", "Haowei Zhang", "Zile Wang", "Zhide Xie", "Shenling Qiu", "Ke Chen", "Xiaomeng Hu", "Chenglin Li", "Shihan Dou", "Hokin Deng", "Yining Zheng", "Tsung-Yi Ho", "Jun Zhao", "Xinchi Chen"]
year: 2026
doi: "10.48550/arxiv.2612.19990"
doi_type: arxiv-repository-doi
arxiv: "2612.19990v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19990"
latest_url: "https://arxiv.org/abs/2612.19990"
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
categories: ["cs.CV", "cs.AI", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292"
datacite_json_sha256: "23c024ee63a6d6d72f62c56cda27a4f6ae6c7e44817c13c9641865ec4cf99d80"
arxiv_abs_html_sha256: "6a7109adcaa23f7a63e2ef73f327644698a6a4eb5775ecdfd1dc0abbd477a3b4"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Can Video Generation Models Really Learn to Reason?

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

- `Digest: December 15`; ledger line 181; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Can Video Generation Models Really Learn to Reason?** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Evaluated on VideoGym across seven generalization levels with frame-by-frame verification, base video generation models score near zero on visual reasoning tasks, while SFT and RLVR post-training improve only on familiar patterns and drop near zero on unseen tasks and combined rules even when each rule is mastered alone. This boundary holds across tested backbones and training sets, indicating post-training yields visual pattern replay rather than generalizable reasoning. ([abstract](https://arxiv.org/abs/2612.19990))
- `Digest: December 15` relevance and boundary cell (verbatim): Establishes an informative generalization boundary for SFT and RLVR post-training on video world models, pointing to pretraining data rather than post-training alone for reasoning. Abstract-only: omits backbone names, parameter scales, exact numerical scores, training budgets, and task breakdowns in VideoGym. ([abstract](https://arxiv.org/abs/2612.19990))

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

- Current record page: https://arxiv.org/abs/2612.19990
- Versioned PDF: https://arxiv.org/pdf/2612.19990v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-04.xml` (SHA-256 `d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19990 (captured bytes SHA-256 `23c024ee63a6d6d72f62c56cda27a4f6ae6c7e44817c13c9641865ec4cf99d80`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19990.html` (SHA-256 `6a7109adcaa23f7a63e2ef73f327644698a6a4eb5775ecdfd1dc0abbd477a3b4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 181

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
