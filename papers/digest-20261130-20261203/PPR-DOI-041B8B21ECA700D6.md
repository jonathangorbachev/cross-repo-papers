---
type: paper
provenance: external-literature
paper_id: PPR-DOI-041B8B21ECA700D6
title: "Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning"
authors: ["Qianyi Chen", "Bo Li"]
year: 2026
doi: "10.48550/arxiv.2611.31065"
doi_type: arxiv-repository-doi
arxiv: "2611.31065v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.31065"
latest_url: "https://arxiv.org/abs/2611.31065"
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
categories: ["cs.AI", "stat.ME"]
primary_category: "cs.AI"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "c4c250eb903fe1153a861b4c27bbe315d03a8c3872c460041be29861317b993b"
arxiv_abs_html_sha256: "47e220158f356ba45f9a769186944523967d5674f3a17ed0573a81422dbd1005"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning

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

- `Digest: November 30–December 3`; ledger line 190; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Decoupling Solving from Abstention: Single-Rollout Conformal Risk Control for Hard-Budget LLM Reasoning** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Tail-CRC decouples candidate generation from submission control by adapting a solver to budget forcing with pure binary correctness rewards and then applying single-rollout conformal risk control to upper-tail token surprise in the answer span. Across Qwen3.5-4B and Qwen3-8B, 50 RL updates on 400 problems raise correct-submission rates over inference-only budget forcing by 15.0-29.6 points on DAPO and 4.3-12.8 points on out-of-domain Omni-MATH (with 3.5-12.6% lower generation cost), while on 8B Omni-MATH target-domain calibration cuts wrong submissions from 30.3% to 5.8% at 4K and 41.8% to 6.5% at 8K and 4K generation achieves 2.05x (4B) and 2.23x (8B) speedups over unforced 8K decoding in local amortized batch time. ([abstract](https://arxiv.org/abs/2611.31065))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Practical post-training and safety-reliability contribution providing finite-sample error control and exploration-preserving RL under hard inference token budgets. Abstract-only: omits RL-with-penalty baseline numbers, abstention rates at target risk levels, calibration-set sizes, and sensitivity to exchangeability shifts. ([abstract](https://arxiv.org/abs/2611.31065))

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

- Current record page: https://arxiv.org/abs/2611.31065
- Versioned PDF: https://arxiv.org/pdf/2611.31065v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.31065 (captured bytes SHA-256 `c4c250eb903fe1153a861b4c27bbe315d03a8c3872c460041be29861317b993b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.31065.html` (SHA-256 `47e220158f356ba45f9a769186944523967d5674f3a17ed0573a81422dbd1005`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 190

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
