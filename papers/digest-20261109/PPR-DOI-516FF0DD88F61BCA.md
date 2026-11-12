---
type: paper
provenance: external-literature
paper_id: PPR-DOI-516FF0DD88F61BCA
title: "Scout Before You Route: Predicting Task Success and Token Count from a Small LLM Prefill"
authors: ["Aristides Milios", "Christopher Pal"]
year: 2026
doi: "10.48550/arxiv.2611.09028"
doi_type: arxiv-repository-doi
arxiv: "2611.09028v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09028"
latest_url: "https://arxiv.org/abs/2611.09028"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "db4f2a6f611fc7de215bf75d6861d481e41ce99382c3ce86ec1b57347560637b"
arxiv_abs_html_sha256: "9d1c8973e00b0d76b9b73f3782a5df3dc524c61cb0c93b86db043d9a8c5d1148"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Scout Before You Route: Predicting Task Success and Token Count from a Small LLM Prefill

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

- `Digest: November 9`; ledger line 353; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Scout Before You Route: Predicting Task Success and Token Count from a Small LLM Prefill** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): The paper predicts both the success probability and the output length of candidate models from the prefill activations of a single small frozen LLM, and reports that with reasoning candidates perfect per-query cost knowledge would save 29-61% of spending on eight of nine datasets. Its predicted costs save 9-33% at matched accuracy against median-length pricing, up to 69% of the perfect-knowledge saving, with most of the saving retained from 20 labelled problems and no further gain above a 2B scout. ([abstract](https://arxiv.org/abs/2611.09028))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a clean case of a cheap internal measurement turned into a decision with a measured budget, which is the standard a 9D learnability probe should meet: it must beat an existing cost heuristic at matched accuracy, not only correlate with the outcome. Abstract-only: routing savings on reasoning benchmarks do not establish that a prefill probe predicts the value of a training datapoint for a learner, and label-free transfer is reported on four of seven benchmarks. ([abstract](https://arxiv.org/abs/2611.09028))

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

- Current record page: https://arxiv.org/abs/2611.09028
- Versioned PDF: https://arxiv.org/pdf/2611.09028v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09028 (captured bytes SHA-256 `db4f2a6f611fc7de215bf75d6861d481e41ce99382c3ce86ec1b57347560637b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 353

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

