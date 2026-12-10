---
type: paper
provenance: external-literature
paper_id: PPR-DOI-02EEB0F0419B373D
title: "Same Answer, Different Evidence: Visual Dependence Rewards for Test-Time Reinforcement Learning"
authors: ["Zhen Zhang", "Wenfang Sun", "Cheng Li", "Le Wu", "Hefei Xu", "Yingjun Du", "Min Hou", "Cees G. M. Snoek"]
year: 2026
doi: "10.48550/arxiv.2611.40308"
doi_type: arxiv-repository-doi
arxiv: "2611.40308v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.40308"
latest_url: "https://arxiv.org/abs/2611.40308"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb"
datacite_json_sha256: "73d95780d334d874fabbb14d8e5feeae63bc8a7ab0f9433ed13a5caa3b6850cd"
arxiv_abs_html_sha256: "e36764af83e5a190f1345f2373d4f894d87711d6c25b66618ccfc534b0826ff6"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Same Answer, Different Evidence: Visual Dependence Rewards for Test-Time Reinforcement Learning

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

- `Digest: November 30–December 3`; ledger line 260; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Same Answer, Different Evidence: Visual Dependence Rewards for Test-Time Reinforcement Learning** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Proposes Visual-Dependence Reward (ViDeR) for label-free test-time reinforcement learning in VLMs, using each response's reasoning-token attention to selectively occlude corresponding image regions and modulating its answer-frequency reward with a score measuring the attention-weighted decrease in token likelihood. Across eight benchmarks and six backbones, ViDeR achieves the highest average benchmark score on each backbone among the evaluated methods. ([abstract](https://arxiv.org/abs/2611.40308))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Useful post-training and test-time RL reward design that penalizes language-prior shortcuts by tying credit assignment to response-specific visual sensitivity. Abstract-only: omits benchmark and backbone identities, numeric score margins over consensus baselines, occlusion hyperparameters, and test-time compute overhead. ([abstract](https://arxiv.org/abs/2611.40308))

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

- Current record page: https://arxiv.org/abs/2611.40308
- Versioned PDF: https://arxiv.org/pdf/2611.40308v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40308 (captured bytes SHA-256 `73d95780d334d874fabbb14d8e5feeae63bc8a7ab0f9433ed13a5caa3b6850cd`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40308.html` (SHA-256 `e36764af83e5a190f1345f2373d4f894d87711d6c25b66618ccfc534b0826ff6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
