---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6D8D6D0ECE6B91E9
title: "FearCaut-Qwen: Affective Steering in a Vision-Language Model Shifts the Decision Criterion for Hazard Assessment"
authors: ["Xiaoshan Zhou"]
year: 2026
doi: "10.48550/arxiv.2610.11986"
doi_type: arxiv-repository-doi
arxiv: "2610.11986v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11986"
latest_url: "https://arxiv.org/abs/2610.11986"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551"
datacite_json_sha256: "010e964087d34d6faa45d1db53523599398d42bb1751e5056991f0e0a39d6180"
arxiv_abs_html_sha256: "d642efa3f13e08d1d4c0c218dc2fb01891b13ae139bb23718bb11c566b189e1e"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# FearCaut-Qwen: Affective Steering in a Vision-Language Model Shifts the Decision Criterion for Hazard Assessment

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

- `Digest: October 7–8`; ledger line 477; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **FearCaut-Qwen: Affective Steering in a Vision-Language Model Shifts the Decision Criterion for Hazard Assessment** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Using signal detection theory on a two-stage SeisMLLM pipeline built on Qwen2.5-VL-7B-Instruct, the abstract reports the pipeline flags only 27.0% of genuinely unsafe buildings on the SeisMLLM-1K test split and never issues a false Red, a criterion of c = +1.354 despite adequate evidence quality (d' = 1.521). Injecting a causally localized fear direction raises Red recall to 75.7% (p<0.001) and subtracting the same direction suppresses Red predictions entirely, whereas norm-matched random and matched happiness directions show no significant effect, with the shift in criterion (c=-1.515) accompanied by no discrimination improvement (d'=-0.493). ([abstract](https://arxiv.org/abs/2610.11986))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Directly a mechanistic-interpretability causal-steering study separating decision criterion from discrimination, bearing on whether an internal direction causally controls behavior and matching 9D's representation-geometry/interpretability program. Abstract-only: the domain is structural hazard assessment and no transfer beyond this task is established. ([abstract](https://arxiv.org/abs/2610.11986))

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

- Current record page: https://arxiv.org/abs/2610.11986
- Versioned PDF: https://arxiv.org/pdf/2610.11986v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-20.xml` (SHA-256 `c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11986 (captured bytes SHA-256 `010e964087d34d6faa45d1db53523599398d42bb1751e5056991f0e0a39d6180`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 477

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

