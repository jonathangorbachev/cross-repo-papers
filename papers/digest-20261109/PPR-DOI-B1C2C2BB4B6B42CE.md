---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B1C2C2BB4B6B42CE
title: "RoboFQE: Rollout-Free Evaluation of Visual Robot Policies from Offline Trajectories"
authors: ["Yunfu Deng", "Sangwoo Shin", "Brahma S. Pavse", "Josiah P. Hanna"]
year: 2026
doi: "10.48550/arxiv.2610.18699"
doi_type: arxiv-repository-doi
arxiv: "2610.18699v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.18699"
latest_url: "https://arxiv.org/abs/2610.18699"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce"
datacite_json_sha256: "23b015ad4168926075cd4211bb3de5c25209a916fa8d8cb292e190512cb47d26"
arxiv_abs_html_sha256: "b3b0d0e0f674b62029102b913087dcb8578afad6dd07eeb1d67cb6a0ff73da1c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# RoboFQE: Rollout-Free Evaluation of Visual Robot Policies from Offline Trajectories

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

- `Digest: November 9`; ledger line 272; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **RoboFQE: Rollout-Free Evaluation of Visual Robot Policies from Offline Trajectories** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior search
- `Digest: November 9` finding cell (verbatim): RoboFQE estimates the discounted expected return of a target policy from offline robot trajectories without estimating a behavior-policy density, combining fitted Q-evaluation with a pretrained vision foundation model and learned terminal success annotation. Controlled experiments across simulated and real-world manipulation tasks report accurate discounted-return estimates and preserved policy rankings, including on long-horizon tasks where video world-model evaluators are degraded by autoregressive prediction errors, and ablations find pretrained vision encoders substantially outperform from-scratch alternatives. ([abstract](https://arxiv.org/abs/2610.18699))
- `Digest: November 9` relevance and boundary cell (verbatim): A rollout-free return estimate would let 9D compare checkpoints and data without fresh execution, and its long-horizon behavior is an argument against world-model evaluators used as a cheap proxy. Abstract-only: no task count, trial count, return error or rank correlation is reported, and the abstract does not say whether the offline trajectories cover the target policy's state distribution. ([abstract](https://arxiv.org/abs/2610.18699))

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

- Current record page: https://arxiv.org/abs/2610.18699
- Versioned PDF: https://arxiv.org/pdf/2610.18699v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-10.xml` (SHA-256 `752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.18699 (captured bytes SHA-256 `23b015ad4168926075cd4211bb3de5c25209a916fa8d8cb292e190512cb47d26`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 272

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

