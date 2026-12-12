---
type: paper
provenance: external-literature
paper_id: PPR-DOI-21A4E8D2C64F8F8A
title: "MobileVISTA: Generative Data Augmentation for Pose Generalization in Mobile Manipulation"
authors: ["Suzannah Wistreich", "Stephen Tian", "Isabella Huang", "Vitor Campagnolo Guizilini", "Sergey Zakharov", "Katherine Liu", "Jiajun Wu"]
year: 2026
doi: "10.48550/arxiv.2610.07511"
doi_type: arxiv-repository-doi
arxiv: "2610.07511v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07511"
latest_url: "https://arxiv.org/abs/2610.07511"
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
categories: ["cs.RO", "cs.CV", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938"
datacite_json_sha256: "87e7aba81a0854003ef3e6468333ba5c9a8bf448be20586083a391980ca236c3"
arxiv_abs_html_sha256: "28aec9b5a9d96e2664d3b17ff198955f3f3d85483cf7d93d3cb99b23edcb1ed5"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# MobileVISTA: Generative Data Augmentation for Pose Generalization in Mobile Manipulation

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

- `Digest: October 7`; ledger line 381; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **MobileVISTA: Generative Data Augmentation for Pose Generalization in Mobile Manipulation** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): MobileVISTA converts demonstrations captured at canonical poses into pose-perturbed training data by jointly augmenting egocentric visual observations and retargeting actions to compensate for base-pose changes, targeting egocentric platforms where the camera is influenced by and must observe the robot's kinematic chain. The authors report that policies trained on the augmented data show improved robustness to previously out-of-distribution poses at test time in simulated humanoid and bimanual tasks and on a real Galaxea R1 Pro, with the largest benefit on tested humanoids, without additional demonstration collection or a trained generative model. ([abstract](https://arxiv.org/abs/2610.07511))
- `Digest: October 7` relevance and boundary cell (verbatim): It is directly adjacent to 9D's robot demonstration curation program as a data-side intervention for pose generalization evaluated in simulation and on real hardware. Abstract-only: no success rates, trial counts, or size-matched comparisons are reported, so the magnitude of the robustness gain and its standing against matched-data alternatives cannot be judged. ([abstract](https://arxiv.org/abs/2610.07511))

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

- Current record page: https://arxiv.org/abs/2610.07511
- Versioned PDF: https://arxiv.org/pdf/2610.07511v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-04.xml` (SHA-256 `04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07511 (captured bytes SHA-256 `87e7aba81a0854003ef3e6468333ba5c9a8bf448be20586083a391980ca236c3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 381

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

