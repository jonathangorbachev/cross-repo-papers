---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1D32F1F57EF15A81
title: "Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair"
authors: ["Chenyu Zhou", "Qiliang Jiang", "Shuning Wu", "Xu Zhou"]
year: 2026
doi: "10.48550/arxiv.2611.35651"
doi_type: arxiv-repository-doi
arxiv: "2611.35651v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.35651"
latest_url: "https://arxiv.org/abs/2611.35651"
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
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36"
datacite_json_sha256: "2e1b96efe6d1735da55da4729807cc4205fe9a1cdc7bd9325775901248bb7ae4"
arxiv_abs_html_sha256: "f32e050345022ac97c5e6696bd608a8a82026440f0b775bfaee80878ebb7f9cc"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair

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

- `Digest: November 30–December 3`; ledger line 193; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Failed Rollouts Still Teach: Teacher-Free Supervision for Code Repair** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Addressing the fact that over three quarters of GRPO updates on HumanEval+ repair have uniform rewards and no reward gradient, repair witnesses supervise failed proposals with the nearest verified program under canonical token edit distance (including self-bootstrapped banks), beating GRPO under equal online budgets across all 19 settings (five benchmarks, ten models, 1.7B to 32B) and repairing 73% to 82% of held-out HumanEval+ bugs at low temperature (37 to 58 points above GRPO). With a self-bootstrapped bank (construction included), Qwen3-14B reaches 94% on a hard repair task in 230 calls and matches GRPO's 1,600-call 68% accuracy in 6.5 times less training GPU time, while cold-start witnesses on functions beginning with a self-generated program repair 52% and 47% on MBPP+ and LiveCodeBench versus GRPO's 1% and 4% (78% against 7% on MBPP+ at 1,200 calls). ([abstract](https://arxiv.org/abs/2611.35651))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Standout RL post-training method for verifiable code repair that turns zero-gradient failed rollouts into dense edit-distance supervision without an external teacher or reference. Abstract-only: omits the remaining two benchmarks, exact bank-lookup overhead, and whether witness supervision transfers beyond unit-tested code repair. ([abstract](https://arxiv.org/abs/2611.35651))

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

- Current record page: https://arxiv.org/abs/2611.35651
- Versioned PDF: https://arxiv.org/pdf/2611.35651v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-08.xml` (SHA-256 `00122b4580e8bac519b140c9ea8e62c8dcaedbc4c7b46c6f1312f2d0c3c22e36`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.35651 (captured bytes SHA-256 `2e1b96efe6d1735da55da4729807cc4205fe9a1cdc7bd9325775901248bb7ae4`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.35651.html` (SHA-256 `f32e050345022ac97c5e6696bd608a8a82026440f0b775bfaee80878ebb7f9cc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 193

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
