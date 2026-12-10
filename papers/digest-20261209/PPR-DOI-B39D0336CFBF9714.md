---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B39D0336CFBF9714
title: "Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe"
authors: ["Richmond Sin Jing Xuan", "Peilin Feng", "Wenbin Wang", "Soujanya Poria"]
year: 2026
doi: "10.48550/arxiv.2611.32884"
doi_type: arxiv-repository-doi
arxiv: "2611.32884v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.32884"
latest_url: "https://arxiv.org/abs/2611.32884"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-09
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "08885a42f08ae0cbe0534a596d99c99d063488b768a76e775b1bef12a075c84e"
arxiv_abs_html_sha256: "a5b668f28c8c09a98d84553b8941f55d381ed0c07f20a084e9f44f24d8b80480"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe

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

- `Digest: December 9`; ledger line 173; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Lazy Agents Answer Against Their Own Beliefs: Reinforcement Learning with Verifiable Beliefs Teaches Them to Act on What They Believe** · P1
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): Reinforcement Learning with Verifiable Beliefs (RLVB) uses the training simulator's exact answer posterior to reward stepping while multiple answers remain plausible and committing once evidence suffices, improving three vision-language models across all nine settings by 17.1% on average under the standard budget where outcome-reward GRPO and PPO fall below base. At 150 moves, RLVB outperforms the belief-line base model and LLM-judged PPO across all nine settings by 21.4 and 16.5% on average, while on Pro-Worlds average accuracy rises from 30.2% with the standard budget to 50.6% with 150 moves and insufficient-evidence answers drop from 59 to 94% for the base model to 1 to 2%. ([abstract](https://arxiv.org/abs/2611.32884))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly relevant to post-training RL and agent calibration, isolating a posterior-based training signal that sharply reduces premature guessing without reward models or test-time posterior access. Abstract-only: does not name the three VLMs or the two non-Pro-Worlds benchmarks, nor report seed counts, standard move budget size, or training compute costs. ([abstract](https://arxiv.org/abs/2611.32884))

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

- Current record page: https://arxiv.org/abs/2611.32884
- Versioned PDF: https://arxiv.org/pdf/2611.32884v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.32884 (captured bytes SHA-256 `08885a42f08ae0cbe0534a596d99c99d063488b768a76e775b1bef12a075c84e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2611.32884.html` (SHA-256 `a5b668f28c8c09a98d84553b8941f55d381ed0c07f20a084e9f44f24d8b80480`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 173

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
