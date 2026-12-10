---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3271E1E9E60D0CCB
title: "The Harm Audits Can't See: How Reward-Model Bias Reaches Users"
authors: ["Xiaoyang Wang", "Tianrui Wang", "Christopher C. Yang"]
year: 2026
doi: "10.48550/arxiv.2612.02240"
doi_type: arxiv-repository-doi
arxiv: "2612.02240v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02240"
latest_url: "https://arxiv.org/abs/2612.02240"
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
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "b26282a39d7833b64e3588aec3023c3b20659e897befb8aa95ecb564df7976ca"
arxiv_abs_html_sha256: "d9e17be6dc4b3ae5cd620d38ffb7b6b4da01e22c6bafe206cffb109e09c75f17"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Harm Audits Can't See: How Reward-Model Bias Reaches Users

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

- `Digest: November 30–December 3`; ledger line 222; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Harm Audits Can't See: How Reward-Model Bias Reaches Users** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Proposing PickGap to measure best-of-N response quality across group-specific question variants while swapping only the variant seen by the reward model, the authors find across three tasks and five reward models that AAVE speakers receive worse answers in all 15 settings—including 12 where score audits judge the reward model favorable to AAVE—while a published dialect audit across eight reward models is uncorrelated with this harm. Their label-free ranking distillation method SameSay, trained on a few hundred pairs, improves chosen answers in 13 of 15 settings where counterfactual data augmentation raises only the audit metric. ([abstract](https://arxiv.org/abs/2612.02240))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical post-training and safety-auditing finding showing scalar reward-score audits miss selection-level harm in best-of-N and RLHF pipelines. Abstract-only: omits reward-model and policy identities, exact PickGap effect sizes, task names, and whether SameSay degrades overall capability or calibration. ([abstract](https://arxiv.org/abs/2612.02240))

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

- Current record page: https://arxiv.org/abs/2612.02240
- Versioned PDF: https://arxiv.org/pdf/2612.02240v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02240 (captured bytes SHA-256 `b26282a39d7833b64e3588aec3023c3b20659e897befb8aa95ecb564df7976ca`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02240.html` (SHA-256 `d9e17be6dc4b3ae5cd620d38ffb7b6b4da01e22c6bafe206cffb109e09c75f17`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 222

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
