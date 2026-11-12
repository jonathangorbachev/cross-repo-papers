---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4FB3816A1363AB7A
title: "Worse Forces Can Lead to Better Structures: Trajectory-Level Fine-Tuning of Machine Learning Interatomic Potentials"
authors: ["Evan Dramko", "Yizhi Zhu", "Aleksandar Krivokapic", "Geoffroy Hautier", "Thomas Reps", "Christopher Jermaine", "Anastasios Kyrillidis"]
year: 2025
doi: "10.48550/arxiv.2512.01067"
doi_type: arxiv-repository-doi
arxiv: "2512.01067v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2512.01067"
latest_url: "https://arxiv.org/abs/2512.01067"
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
categories: ["cond-mat.mtrl-sci", "cs.AI", "cs.LG"]
primary_category: "cond-mat.mtrl-sci"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "f17351923df86a9c477404c9fffa281806b9d4137a178d52f961dc3d0df80db5"
arxiv_abs_html_sha256: "1d55779ea3e386852b0f848a29f39e586b41b1221307daeb3b202abf10895308"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Worse Forces Can Lead to Better Structures: Trajectory-Level Fine-Tuning of Machine Learning Interatomic Potentials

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

- `Digest: November 10`; ledger line 299; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Worse Forces Can Lead to Better Structures: Trajectory-Level Fine-Tuning of Machine Learning Interatomic Potentials** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Starting from pretrained machine-learning interatomic potentials, the authors differentiate through relaxation trajectories and optimize the final structures, reporting that this raises force-prediction errors while substantially reducing structural errors, an induced divergence between force accuracy and relaxation accuracy. They argue that conventional force metrics can give an incomplete assessment of downstream behavior and that such potentials can be trained as task-specific vector fields that guide relaxation rather than as approximations of first-principles forces. ([abstract](https://arxiv.org/abs/2512.01067))
- `Digest: November 10` relevance and boundary cell (verbatim): A clean demonstration that a local fidelity proxy can be optimized against the downstream quantity a program actually cares about, which is the objective-mismatch failure any datapoint-value or gradient-alignment score must rule out before it is trusted. Abstract-only: the potentials, datasets and error magnitudes are not stated, nor whether the relaxed-structure gain was measured against held-out first-principles references, so the size of the trade-off is unknown. ([abstract](https://arxiv.org/abs/2512.01067))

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

- Current record page: https://arxiv.org/abs/2512.01067
- Versioned PDF: https://arxiv.org/pdf/2512.01067v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2512.01067 (captured bytes SHA-256 `f17351923df86a9c477404c9fffa281806b9d4137a178d52f961dc3d0df80db5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 299

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

