---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4ACB17D42609E55E
title: "f-GRPO and Beyond: Divergence-Based Reinforcement Learning Algorithms for General LLM Alignment"
authors: ["Rajdeep Haldar", "Lantao Mei", "Guang Lin", "Yue Xing", "Qifan Song"]
year: 2026
doi: "10.48550/arxiv.2602.05946"
doi_type: arxiv-repository-doi
arxiv: "2602.05946v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2602.05946"
latest_url: "https://arxiv.org/abs/2602.05946"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "2aeee7f38b7b02bfdc6b0d6aa22edfc996a71ad1c023585ad33b3b19e6c93ff5"
arxiv_abs_html_sha256: "9657ef9f45b6a2728901de8cd614d92ae8a7a292ce5ad2df1b501caa18ff8d7c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# f-GRPO and Beyond: Divergence-Based Reinforcement Learning Algorithms for General LLM Alignment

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

- `Digest: December 9`; ledger line 182; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **f-GRPO and Beyond: Divergence-Based Reinforcement Learning Algorithms for General LLM Alignment** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v4; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Extends divergence-based alignment to scalar-reward RLVR via f-GRPO and combines on-policy reward optimization with off-policy preference supervision in f-HAL, proving expected reward improvement via f-divergence estimation between above- and below-average reward distributions. Reports that f-GRPO outperforms GRPO on math-reasoning RLVR tasks and f-HAL mitigates reward hacking in on-policy safety alignment with learned reward models. ([abstract](https://arxiv.org/abs/2602.05946))
- `Digest: December 9` relevance and boundary cell (verbatim): Connects post-training RLVR and safety alignment through a unified f-divergence formulation over scalar rewards and preference pairs. Abstract-only: omits specific f-divergences, benchmarks, effect sizes, reward-hacking metrics, and compute or seed controls. ([abstract](https://arxiv.org/abs/2602.05946))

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

- Current record page: https://arxiv.org/abs/2602.05946
- Versioned PDF: https://arxiv.org/pdf/2602.05946v4
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.05946 (captured bytes SHA-256 `2aeee7f38b7b02bfdc6b0d6aa22edfc996a71ad1c023585ad33b3b19e6c93ff5`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2602.05946.html` (SHA-256 `9657ef9f45b6a2728901de8cd614d92ae8a7a292ce5ad2df1b501caa18ff8d7c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 182

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
