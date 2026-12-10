---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC47D499A19CD9E9
title: "Decision-Observable Reinforcement Learning: Priced Audits, Verified Outcomes, and Certified Memory"
authors: ["Rui Wang"]
year: 2026
doi: "10.48550/arxiv.2611.40092"
doi_type: arxiv-repository-doi
arxiv: "2611.40092v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40092"
latest_url: "https://arxiv.org/abs/2611.40092"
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
datacite_json_sha256: "399165f5747c67555c2d7a8ccbb7620c148ef90b1334ebbef454863cac1dafaf"
arxiv_abs_html_sha256: "37f427559d27c2e2f7b8f1462d1aff5778180fd9ec649416e3f009a9636bd3b2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Decision-Observable Reinforcement Learning: Priced Audits, Verified Outcomes, and Certified Memory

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

- `Digest: November 30–December 3`; ledger line 258; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Decision-Observable Reinforcement Learning: Priced Audits, Verified Outcomes, and Certified Memory** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Decision-Observable Reinforcement Learning (DORL) formalizes sequential decision-making with free biased proxies, priced mid-episode audits, and priced post-episode verifiers, proving that on a k-parity hidden-fact class outcome-only verification costs order gamma^{-2k} versus order gamma^{-2} for memory-supervising audits. DORL-PPO combines doubly-robust verified returns, audit replies as auxiliary memory targets, and anytime regret certificates, cutting regret from about 0.3 to below 0.07 on multi-event memory tasks where outcome-supervised baselines stay at the memory-free floor, while sparse verification prevents reward hacking in language-model fine-tuning. ([abstract](https://arxiv.org/abs/2611.40092))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Bridges RL theory, scalable oversight economics, and post-training reward-hacking mitigation by quantifying the exponential sample-cost gap between process/memory audits and terminal outcome verification. Abstract-only: omits exact audit-vs-verifier cost schedules, task specifications, language-model scale and benchmark details, and seed variance. ([abstract](https://arxiv.org/abs/2611.40092))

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

- Current record page: https://arxiv.org/abs/2611.40092
- Versioned PDF: https://arxiv.org/pdf/2611.40092v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40092 (captured bytes SHA-256 `399165f5747c67555c2d7a8ccbb7620c148ef90b1334ebbef454863cac1dafaf`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40092.html` (SHA-256 `37f427559d27c2e2f7b8f1462d1aff5778180fd9ec649416e3f009a9636bd3b2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 258

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
