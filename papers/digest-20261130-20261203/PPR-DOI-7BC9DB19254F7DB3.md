---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7BC9DB19254F7DB3
title: "The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals"
authors: ["Yunhe Li", "Yuke Wang", "Mengzhe Ruan", "Hao Shi", "Congliang Chen", "Linqi Song"]
year: 2026
doi: "10.48550/arxiv.2612.01277"
doi_type: arxiv-repository-doi
arxiv: "2612.01277v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.01277"
latest_url: "https://arxiv.org/abs/2612.01277"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d"
datacite_json_sha256: "b0649a56b50dc74b7818051bf9b68e03e36b57ba006aabb6e7864a7a1dbdc81e"
arxiv_abs_html_sha256: "fa2f4a952f386af353bbf8da394dcda169ceb7e7c4dda6a128daa3e218180e04"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals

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

- `Digest: November 30–December 3`; ledger line 264; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Price of Imperfect Process Rewards: Bias Floors and Finite-Budget Reversals** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Comparing policy learning from a fixed learned process reward model (PRM) against unbiased outcome feedback under equal rollout budgets, the authors establish matching minimax regret bounds showing a finite-budget reversal: process feedback achieves lower regret at small positive budgets before hitting an exact bias floor, whereas outcome feedback wins at large budgets, with a known-transition crossover scaling as Θ(H^2/b^2) for horizon H and largest process regret b. They also derive class-specific reward-loss bounds tighter than global STARC guarantees for finite tabular MDPs, show combined process-outcome regret bias is proportional to PRM weight, and study horizon and transition effects in tabular experiments. ([abstract](https://arxiv.org/abs/2612.01277))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Theoretical foundation for RL post-training reward design, rigorously characterizing when dense imperfect PRMs beat sparse outcome feedback under finite budgets versus asymptotically. Abstract-only: remains limited to theoretical and tabular MDP settings with no LLM experiments, quantitative tabular regret values, or practical estimators for the crossover budget. ([abstract](https://arxiv.org/abs/2612.01277))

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

- Current record page: https://arxiv.org/abs/2612.01277
- Versioned PDF: https://arxiv.org/pdf/2612.01277v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-18.xml` (SHA-256 `898f69b1eda75d968baf035c15d5ca67023bdf8553636355e51d4a2f4184166d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.01277 (captured bytes SHA-256 `b0649a56b50dc74b7818051bf9b68e03e36b57ba006aabb6e7864a7a1dbdc81e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.01277.html` (SHA-256 `fa2f4a952f386af353bbf8da394dcda169ceb7e7c4dda6a128daa3e218180e04`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 264

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
