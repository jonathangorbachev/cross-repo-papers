---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F8BEB46668CC8C2E
title: "How I learned to stop worrying and love StopGrads: Stationarity, Convergence, and a case study on Flow Map Learning"
authors: ["Max W. Shen", "Mark Goldstein", "Zichu Wang", "Aahlad Puli", "Rajesh Ranganath"]
year: 2026
doi: "10.48550/arxiv.2609.16222"
doi_type: arxiv-repository-doi
arxiv: "2609.16222v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.16222"
latest_url: "https://arxiv.org/abs/2609.16222"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "646a73719117e48aef1203ed18fcd09c458622bd4ebef54dee661d557bbb19a9"
arxiv_abs_html_sha256: "d517f0d0b3ef95f3482ef1a81efa8c1671f564e5894521700ae00502859ca2e1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# How I learned to stop worrying and love StopGrads: Stationarity, Convergence, and a case study on Flow Map Learning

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

- `Digest: November 9`; ledger line 437; section: Safety, alignment, and other standing foundations; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **How I learned to stop worrying and love StopGrads: Stationarity, Convergence, and a case study on Flow Map Learning** · P3
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): The authors introduce a stopgrad regression principle: a general template for stopgrad objectives with a closed-form characterization of stationary points and their uniqueness, unifying stopgrad objectives for flow maps, reinforcement learning and diffusion samplers. For flow map objectives they show the unique stationary point is the true flow map, report positive convergence results for Eulerian and Lagrangian objectives including MeanFlow and improved MeanFlow, and report that modified stopgrad placements reduce training memory by 2x. ([abstract](https://arxiv.org/abs/2609.16222))
- `Digest: November 9` relevance and boundary cell (verbatim): Stopgrad placement changes the objective that training actually optimizes, which matters wherever 9D memory writes or target networks rely on semi-gradient targets whose stationary points are rarely characterized. Abstract-only: the claims are theoretical plus one memory figure, with no reported benchmark accuracy, seed replication or comparison against a non-stopgrad baseline. ([abstract](https://arxiv.org/abs/2609.16222))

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

- Current record page: https://arxiv.org/abs/2609.16222
- Versioned PDF: https://arxiv.org/pdf/2609.16222v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.16222 (captured bytes SHA-256 `646a73719117e48aef1203ed18fcd09c458622bd4ebef54dee661d557bbb19a9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 437

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

