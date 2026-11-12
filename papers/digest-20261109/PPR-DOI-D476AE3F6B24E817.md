---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D476AE3F6B24E817
title: "TraCE: Trajectory-Aware Concepts for Explainable Video Understanding"
authors: ["Wooil Lee", "Junpyo Hong", "Jongseo Lee", "Tuomas Oikarinen", "Tsui-Wei Weng", "Jinwoo Choi"]
year: 2026
doi: "10.48550/arxiv.2611.07009"
doi_type: arxiv-repository-doi
arxiv: "2611.07009v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.07009"
latest_url: "https://arxiv.org/abs/2611.07009"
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
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "b8b8d5ba080e3365c9b1f61a3a23e2ac74eefd2e4669fb51bcec6a5619343d65"
arxiv_abs_html_sha256: "df80f4937e896fe668e1b16efcf2968d927a80c1df336a03e44b6e7259e151de"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# TraCE: Trajectory-Aware Concepts for Explainable Video Understanding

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

- `Digest: November 9`; ledger line 363; section: Representation-space visualization and mechanistic interpretation; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **TraCE: Trajectory-Aware Concepts for Explainable Video Understanding** · P3
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior search
- `Digest: November 9` finding cell (verbatim): TraCE discovers source-flexible motion concepts by clustering optical-flow trajectories from training videos, and combines them with object and scene concepts for action recognition and question-conditioned video question answering. Across five random seeds and six benchmarks it keeps competitive task performance, with an average accuracy drop of 1.0 point for action recognition and a nominal gain of 0.4 point for VQA relative to non-interpretable baselines. ([abstract](https://arxiv.org/abs/2611.07009))
- `Digest: November 9` relevance and boundary cell (verbatim): Concept interfaces that name motion sources are a template for making an explanation checkable, which is the standard 9D applies when it asks whether an internal measurement identifies the mechanism behind a prediction. Abstract-only: the faithfulness evidence is perturbation and concept-removal testing on the authors' benchmarks, with no reader study, no causal intervention on a downstream policy and no per-benchmark breakdown. ([abstract](https://arxiv.org/abs/2611.07009))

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

- Current record page: https://arxiv.org/abs/2611.07009
- Versioned PDF: https://arxiv.org/pdf/2611.07009v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.07009 (captured bytes SHA-256 `b8b8d5ba080e3365c9b1f61a3a23e2ac74eefd2e4669fb51bcec6a5619343d65`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 363

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

