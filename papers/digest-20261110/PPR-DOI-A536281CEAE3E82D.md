---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A536281CEAE3E82D
title: "Geometric Entropy: When Trajectory Diversity Helps and Hurts in Imitation Learning"
authors: ["Qian Luo", "Ruizhe Liu", "Pei Zhou", "Xunzhe Zhou", "Yanchao Yang"]
year: 2026
doi: "10.48550/arxiv.2606.20871"
doi_type: arxiv-repository-doi
arxiv: "2606.20871v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.20871"
latest_url: "https://arxiv.org/abs/2606.20871"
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
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846"
datacite_json_sha256: "b154cd61466843e03f3a4c6c4a648d5af72bf17a74ac145f99a336ca93e174e1"
arxiv_abs_html_sha256: "ec1e9bc3f97c29367877fa31268273c5cbe43e8f42020442164a6703329c8adc"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Geometric Entropy: When Trajectory Diversity Helps and Hurts in Imitation Learning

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

- `Digest: November 10`; ledger line 283; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Geometric Entropy: When Trajectory Diversity Helps and Hurts in Imitation Learning** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Introduces a task-agnostic geometric entropy that quantifies the intrinsic diversity of transit trajectories after normalizing away goal pose and workspace scale by target-frame alignment, and reports a consistent inverted-U relation between success and this entropy across imitation-learning architectures and both simulated and real contact-rich manipulation tasks. The authors further report that the optimal entropy shifts toward lower values as task mastery increases through more data, easier tasks or stronger priors, becoming effectively monotonic decreasing for a pretrained vision-language-action model, and propose the metric as a fast pre-training audit of demonstration datasets. ([abstract](https://arxiv.org/abs/2606.20871))
- `Digest: November 10` relevance and boundary cell (verbatim): Gives demonstration curation a measurable dataset-side property whose optimum moves with the learner's mastery, which is the learner-relative framing the data programme argues for instead of a fixed diversity target. Abstract-only: the abstract reports no effect sizes, no per-task sample counts and no comparison against size-matched random subsets, so it does not establish that selecting to the metric improves a policy trained later. ([abstract](https://arxiv.org/abs/2606.20871))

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

- Current record page: https://arxiv.org/abs/2606.20871
- Versioned PDF: https://arxiv.org/pdf/2606.20871v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-06.xml` (SHA-256 `27f339e87da7e60d07c18f7040da098a155b524c4852a619b89dfce9d9be3846`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.20871 (captured bytes SHA-256 `b154cd61466843e03f3a4c6c4a648d5af72bf17a74ac145f99a336ca93e174e1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 283

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

