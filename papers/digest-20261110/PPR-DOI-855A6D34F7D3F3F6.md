---
type: paper
provenance: external-literature
paper_id: PPR-DOI-855A6D34F7D3F3F6
title: "HolidayFactory 1.0: Simulating, Generating, and Evaluating Industrial Robot Tasks"
authors: ["Holiday Robotics", ":", "Jeongmin Lee", "Taehyeon Kim", "Dohyun Jang", "Minji Lee", "Seonghun Oh", "Dongwoo Park", "Geonhyup Lee", "Jaehyung Kim", "Jaemin Yoon", "Jinseop Bok", "Jungwoo Kim", "Minseok Yang", "Philsik Chang", "Soomin Lee"]
year: 2026
doi: "10.48550/arxiv.2611.11789"
doi_type: arxiv-repository-doi
arxiv: "2611.11789v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11789"
latest_url: "https://arxiv.org/abs/2611.11789"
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
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "f663c3ee59327f34e21106f41871d631c4a8a19304202f87d72ad7da57b1aa20"
arxiv_abs_html_sha256: "39c579af837fc8825832be40fdda12dbe91dd9993b6ef7889a4e422899b8d427"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# HolidayFactory 1.0: Simulating, Generating, and Evaluating Industrial Robot Tasks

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

- `Digest: November 10`; ledger line 267; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **HolidayFactory 1.0: Simulating, Generating, and Evaluating Industrial Robot Tasks** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): HolidayFactory 1.0 pairs a simulated workplace with a task-conditioned evaluation, extending Newton's SDF-based hydroelastic contact with additional constitutive laws and a semi-implicit primal-dual solver, coupling stateful actuator dynamics to articulated motion, and deriving tactile and joint observations from simulated states, while its 24/7-BENCH introduces seven industrial tasks in which jobs are evaluated without resetting the scene and scored on completed, failed and unfinished jobs, throughput, latency and motor energy. The authors report controlled studies of the contact, actuator and tactile models and of verification-guided world construction, and state that they examine job-level evaluations with scripted trajectories but have not yet compared policies over persistent runs. ([abstract](https://arxiv.org/abs/2611.11789))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a rare evaluation that refuses the reset, scoring jobs whose outcomes persist into later operations, the property 9D's World 3 evaluation is built around and that most robot benchmarks drop. Abstract-only: the authors say they have not compared policies over persistent runs, so no result here shows that persistent state changes a policy comparison, and no value is given for any metric. ([abstract](https://arxiv.org/abs/2611.11789))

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

- Current record page: https://arxiv.org/abs/2611.11789
- Versioned PDF: https://arxiv.org/pdf/2611.11789v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11789 (captured bytes SHA-256 `f663c3ee59327f34e21106f41871d631c4a8a19304202f87d72ad7da57b1aa20`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 267

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

