---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3791BEA0D4A9B617
title: "EgoLAP: Learning from Egocentric Human Data through Language-Action Reasoning"
authors: ["Lihan Zha", "Shresth Grover", "Tenny Yin", "Samuel M. Bateman", "Hengkai Pan", "Mengchao Zhang", "Aykut Onol", "Allen Z. Ren", "Dhruv Shah", "Anirudha Majumdar"]
year: 2026
doi: "10.48550/arxiv.2610.08726"
doi_type: arxiv-repository-doi
arxiv: "2610.08726v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08726"
latest_url: "https://arxiv.org/abs/2610.08726"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8"
datacite_json_sha256: "6bcf13c4673f5dbba15504d3fcbe0863fb1551f6581fe4f4ed7d577cd3ee0623"
arxiv_abs_html_sha256: "83aaaa4fee388953ab0252c51516456e0f5543f1089f79b170ebb8d79dbd92fb"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# EgoLAP: Learning from Egocentric Human Data through Language-Action Reasoning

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

- `Digest: October 7`; ledger line 393; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **EgoLAP: Learning from Egocentric Human Data through Language-Action Reasoning** · P2
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces EgoLAP, a VLA pre-training framework that jointly learns from human and robot trajectories through a shared language-based action chain-of-thought, expressing motion intent as structured, temporally abstracted language actions paired with motion-level reasoning grounded in scene geometry, physics, and object affordances. Across real-world and simulated experiments the authors report EgoLAP transfers human experience to robot control more effectively than alternative action representations, reaching 80.1% mean real-world task progress - a 2.3x gain over alternative action representations - and that motion-level reasoning outperforms a composite subtask/object-box/visual-trace reasoning format. ([abstract](https://arxiv.org/abs/2610.08726))
- `Digest: October 7` relevance and boundary cell (verbatim): Relevant to the 9D robot-data program as an alternative action representation for absorbing human data into VLA training, complementary to demonstration-curation questions. Abstract-only: no platform, task list, seed counts, or matched-data controls are reported, and the alternative representations behind the 2.3x comparison are unnamed. ([abstract](https://arxiv.org/abs/2610.08726))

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

- Current record page: https://arxiv.org/abs/2610.08726
- Versioned PDF: https://arxiv.org/pdf/2610.08726v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-08.xml` (SHA-256 `eabed87f673deb654fcd50dc75759cbcddef1a448587d8e70a6d424f820120f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08726 (captured bytes SHA-256 `6bcf13c4673f5dbba15504d3fcbe0863fb1551f6581fe4f4ed7d577cd3ee0623`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 393

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

