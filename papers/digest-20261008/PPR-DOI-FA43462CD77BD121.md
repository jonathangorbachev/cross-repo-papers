---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FA43462CD77BD121
title: "Memory by Design: Probabilistic Sequence Layers"
authors: ["Matthew Dowling", "Hyungju Jeon", "Cristina Savin", "Il Memming Park"]
year: 2026
doi: "10.48550/arxiv.2605.31163"
doi_type: arxiv-repository-doi
arxiv: "2605.31163v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2605.31163"
latest_url: "https://arxiv.org/abs/2605.31163"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: October 7–8
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5"
datacite_json_sha256: "39cb3f273281bec39d44b47e947253348f7aa813c83576e06e7d67e7454336f1"
arxiv_abs_html_sha256: "7d393e925a43be4a8d2e0ec1714603aa7f3b4b02468d08f6429e5dc928271d38"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Memory by Design: Probabilistic Sequence Layers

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

- `Digest: October 7–8`; ledger line 253; section: CELL and 9D memory architecture; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Memory by Design: Probabilistic Sequence Layers** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v4; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): In the design-model framework, a Bayesian Layer propagates both a mean and a covariance that tracks uncertainty over stored associations, steering writes toward uncertain directions and preserving confident memories; the authors show linear attention, GLA, and Mamba-2/SSD are exact filters under a latent-input design model while DeltaNet models are covariance-reset reductions. Restoring covariance improves robustness in controlled collision studies, learned associative recall, and the Zoology MQAR benchmark, and distilling Bayesian Layers into a pretrained 340M Gated DeltaNet improves RULER long-context retrieval over a matched-compute control at a 2.5–2.7% held-out perplexity cost. ([abstract](https://arxiv.org/abs/2605.31163))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A memory-design prior art that unifies several sub-quadratic recurrences and adds uncertainty-steered writes is directly comparable to 9D's CELL/9D memory design. Abstract-only: it reports no seed counts, and the linear-Gaussian assumptions may not hold in the memory regime 9D targets. ([abstract](https://arxiv.org/abs/2605.31163))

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

- Current record page: https://arxiv.org/abs/2605.31163
- Versioned PDF: https://arxiv.org/pdf/2605.31163v4
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-09.xml` (SHA-256 `82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.31163 (captured bytes SHA-256 `39cb3f273281bec39d44b47e947253348f7aa813c83576e06e7d67e7454336f1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 253

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

