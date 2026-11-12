---
type: paper
provenance: external-literature
paper_id: PPR-DOI-820BE66FBDDCC1F3
title: "Learn the Task, Not the Schedule: Reducing Spurious Cross-Arm Coupling in Bimanual Imitation Learning"
authors: ["Shuyuan Hu", "Deng-Ke Wu", "Yifan Jin", "Qianhang Luo", "Mingchen Ju", "Kai Ye", "Bo Zhao"]
year: 2026
doi: "10.48550/arxiv.2610.26507"
doi_type: arxiv-repository-doi
arxiv: "2610.26507v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.26507"
latest_url: "https://arxiv.org/abs/2610.26507"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce"
datacite_json_sha256: "75a4e941a539c8fd0b4d205448a9e66e613a836d7c68186ae3f6885539868ca5"
arxiv_abs_html_sha256: "478a4591d902e8808281b781179aceb49139fa541a577c43a65877efa56cb347"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Learn the Task, Not the Schedule: Reducing Spurious Cross-Arm Coupling in Bimanual Imitation Learning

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

- `Digest: November 10`; ledger line 251; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Learn the Task, Not the Schedule: Reducing Spurious Cross-Arm Coupling in Bimanual Imitation Learning** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest; prior search
- `Digest: November 10` finding cell (verbatim): Constraint-preserving Temporal Recombination is a training-time data intervention that preserves recorded arm-local sensorimotor content while retiming the corresponding segments to admissible schedules that preserve task-required cross-arm constraints, and the authors train Diffusion Policy, Action Chunking with Transformers and pi0.5 with it on four simulated and four real-robot tasks. Across six real-robot bimanual progress-state initializations CTR raises worst-state success from 56% for the strongest non-CTR schedule mixture to 76%, and on real robots it violates task constraints in only 0-4% of trials versus 36-98% for narrow-schedule baselines. ([abstract](https://arxiv.org/abs/2610.26507))
- `Digest: November 10` relevance and boundary cell (verbatim): Retiming demonstrations to remove incidental schedule cues is a clean example of a data intervention whose value is defined against a specific spurious correlate, the shape 9D's curation experiments should take. Abstract-only: eight tasks carry the evidence, the abstract gives no per-task table, seed count or confidence interval, and the 4 s pause result is one task under pi0.5 where the transferred delay drops from 2.56 s to 0.25 s under CTR. ([abstract](https://arxiv.org/abs/2610.26507))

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

- Current record page: https://arxiv.org/abs/2610.26507
- Versioned PDF: https://arxiv.org/pdf/2610.26507v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-10.xml` (SHA-256 `752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.26507 (captured bytes SHA-256 `75a4e941a539c8fd0b4d205448a9e66e613a836d7c68186ae3f6885539868ca5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 251

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

