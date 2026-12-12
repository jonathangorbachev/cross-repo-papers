---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9E8BFC4CECE8ABC2
title: "GeniWorld: A Generalizable Interactive World Model for Robotic Manipulation via Visual Actions"
authors: ["Chenghao Gu", "Hanyang Yu", "Jingbo Zhang", "Haitao Lin", "Wenyao Zhang", "Jinghe Wang", "Hanglei Jin", "Shuzhao Xie", "Jingyan Jiang", "Zhi Wang"]
year: 2026
doi: "10.48550/arxiv.2608.06332"
doi_type: arxiv-repository-doi
arxiv: "2608.06332v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.06332"
latest_url: "https://arxiv.org/abs/2608.06332"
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
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3"
datacite_json_sha256: "9e15b2c3a4ea160abba690eaabf4ee91118777fcde6566e610b22d9b006f8f14"
arxiv_abs_html_sha256: "79210b195505b28849f87381655b3bf4db796656f83447ab51f4daef25f1c7ee"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# GeniWorld: A Generalizable Interactive World Model for Robotic Manipulation via Visual Actions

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

- `Digest: October 7–8`; ledger line 340; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **GeniWorld: A Generalizable Interactive World Model for Robotic Manipulation via Visual Actions** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): GeniWorld is an interactive world model that uses URDF-based rendering to turn numerical actions into visual action representations and explicitly decouples embodiment kinematics from environmental dynamics, built as an autoregressive video prediction model integrated with high-frequency robot kinematic control. Trained solely on limited fixed-scene data, the authors report superior in-domain performance and robust zero-shot generalization to randomized unseen environments, and its use as a policy evaluator and trajectory generator improves downstream policy performance. ([abstract](https://arxiv.org/abs/2608.06332))
- `Digest: October 7–8` relevance and boundary cell (verbatim): An action-conditioned video world model for policy evaluation and synthetic-data generation is adjacent to 9D's world-model and robot-data programs. Abstract-only: no success rates, sample sizes, or matched comparisons are given, so the generalization and downstream gains are unquantified. ([abstract](https://arxiv.org/abs/2608.06332))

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

- Current record page: https://arxiv.org/abs/2608.06332
- Versioned PDF: https://arxiv.org/pdf/2608.06332v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-10.xml` (SHA-256 `956b177031592817cb7784254e43c565b773d973a5a3a0f81f84b4229a1eacd3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.06332 (captured bytes SHA-256 `9e15b2c3a4ea160abba690eaabf4ee91118777fcde6566e610b22d9b006f8f14`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 340

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

