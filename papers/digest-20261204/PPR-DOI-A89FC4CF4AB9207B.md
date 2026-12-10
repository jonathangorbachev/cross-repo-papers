---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A89FC4CF4AB9207B
title: "A dynamical systems theory of reward-modulated learning in linear recurrent networks"
authors: ["Dimitra Maoutsa"]
year: 2026
doi: "10.48550/arxiv.2612.06281"
doi_type: arxiv-repository-doi
arxiv: "2612.06281v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06281"
latest_url: "https://arxiv.org/abs/2612.06281"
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
categories: ["q-bio.NC", "cond-mat.dis-nn", "cond-mat.stat-mech", "cs.LG", "math.DS"]
primary_category: "q-bio.NC"
digest_date: 2026-12-04
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4"
datacite_json_sha256: "d7d2d327a384b8c94ee7b698c333c468b42f0b0f0cae61db4508dcfa9a3a31c9"
arxiv_abs_html_sha256: "6ad51cbe26c92729e01a883e73532d8956a24dc220648f83c14d272866f1ad95"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# A dynamical systems theory of reward-modulated learning in linear recurrent networks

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

- `Digest: December 4`; ledger line 261; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **A dynamical systems theory of reward-modulated learning in linear recurrent networks** · P2
- `Digest: December 4` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Studying linear recurrent networks trained with a linearised REINFORCE rule in a high-dimensional teacher-student setting, the author casts sparse-reward availability as a Gaussian persistence problem governed by student-teacher temporal response alignment. Using the dominant eigenvalue of a transfer operator, the theory shows reward probability decays exponentially with episode length, recurrence can raise or lower reward availability depending on response alignment, and plateau-escape times grow exponentially with episode length in the reward-limited regime. ([abstract](https://arxiv.org/abs/2612.06281))
- `Digest: December 4` relevance and boundary cell (verbatim): Analytical contribution to model and RL learning dynamics, linking recurrent temporal correlations to sparse-reward plateau escape. Abstract-only: purely theoretical linearised-REINFORCE analysis in linear networks with no empirical simulations, finite-size checks, or validation on nonlinear RNNs or transformers. ([abstract](https://arxiv.org/abs/2612.06281))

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

- Current record page: https://arxiv.org/abs/2612.06281
- Versioned PDF: https://arxiv.org/pdf/2612.06281v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-03.xml` (SHA-256 `39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06281 (captured bytes SHA-256 `d7d2d327a384b8c94ee7b698c333c468b42f0b0f0cae61db4508dcfa9a3a31c9`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.06281.html` (SHA-256 `6ad51cbe26c92729e01a883e73532d8956a24dc220648f83c14d272866f1ad95`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 261

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
