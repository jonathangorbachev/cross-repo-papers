---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B2119C7D56D42AA2
title: "CO-GRAFT: Attributing Reinforcement Learning Gains in Search Agents via Role-Level Policy Grafting"
authors: ["Ramraj Chandradevan", "Sayontan Ghosh", "Vinoth Selvendran"]
year: 2026
doi: "10.48550/arxiv.2611.31185"
doi_type: arxiv-repository-doi
arxiv: "2611.31185v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.31185"
latest_url: "https://arxiv.org/abs/2611.31185"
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
categories: ["cs.IR", "cs.AI", "cs.CL"]
primary_category: "cs.IR"
digest_date: 2026-12-11
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879"
datacite_json_sha256: "7f4801fb22b9f71ba2420db9adc4055143848e3c8f27310ff2bbb708169a68be"
arxiv_abs_html_sha256: "371cbc7bb83e65ff3fc5d17092953ee3bfb9a6ce73dfd7f58729308a8ff04c36"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# CO-GRAFT: Attributing Reinforcement Learning Gains in Search Agents via Role-Level Policy Grafting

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

- `Digest: December 11`; ledger line 139; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **CO-GRAFT: Attributing Reinforcement Learning Gains in Search Agents via Role-Level Policy Grafting** · P1
- `Digest: December 11` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): CO-GRAFT attributes RL gains (up to 32 EM points over pre-RL initializations) by grafting RL and pre-RL policies across four roles—intermediate reasoning, search-or-answer decision, query generation, and answer extraction—and computing Shapley values and Möbius interactions over all 2^4=16 assignments under live retrieval. Across Search-R1 agents on Qwen2.5 and Llama-3.2 (two sizes, base/instruct, GRPO/PPO, NQ and HotpotQA), query generation never exceeds 15% of total gain, with credit shifting from reasoning-decision coupling in small base models toward answer extraction in larger or well-formatted checkpoints. ([abstract](https://arxiv.org/abs/2611.31185))
- `Digest: December 11` relevance and boundary cell (verbatim): Introduces an interventional credit-assignment framework for post-training RL in search agents, showing query generation never exceeds 15% of total gain while credit shifts from reasoning toward answer extraction in larger or well-formatted checkpoints and small base models rely on reasoning-decision coupling. Abstract-only: omits exact model parameter sizes, per-role Shapley decompositions across datasets and optimizers, and seed-level variance. ([abstract](https://arxiv.org/abs/2611.31185))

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

- Current record page: https://arxiv.org/abs/2611.31185
- Versioned PDF: https://arxiv.org/pdf/2611.31185v2
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-00.xml` (SHA-256 `d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.31185 (captured bytes SHA-256 `7f4801fb22b9f71ba2420db9adc4055143848e3c8f27310ff2bbb708169a68be`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2611.31185.html` (SHA-256 `371cbc7bb83e65ff3fc5d17092953ee3bfb9a6ce73dfd7f58729308a8ff04c36`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 139

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
