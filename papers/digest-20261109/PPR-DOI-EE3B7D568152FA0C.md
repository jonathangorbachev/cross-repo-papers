---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EE3B7D568152FA0C
title: "Programs-of-Layers in LLMs through the Lens of Cortical Areas"
authors: ["Justus Westerhoff", "Stephan Olbrich", "Hatem Oraby", "Walter Senn", "Matthew Evan Larkum", "Felix Alexander Gers"]
year: 2026
doi: "10.48550/arxiv.2609.31360"
doi_type: arxiv-repository-doi
arxiv: "2609.31360v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.31360"
latest_url: "https://arxiv.org/abs/2609.31360"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "86cc58625b0d27253e2550ca5a78787624a03d3a88931f83c7df02e98d9c99de"
arxiv_abs_html_sha256: "005d166f50e14175da1c6a71cc3312c7a86b97d47406445faa5418eafc0ca544"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Programs-of-Layers in LLMs through the Lens of Cortical Areas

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

- `Digest: November 9`; ledger line 349; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Programs-of-Layers in LLMs through the Lens of Cortical Areas** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Reconstructing PoLar's Monte Carlo Tree Search across 6 models, the authors reproduce that skipping layer blocks beats the standard forward pass, repeating beats skipping, and combining both beats either alone, with shorter programs for easier questions and more repeats for harder ones. In their setup the learned router gains by repairing the format of the model's answers, which a single fixed program selected on validation questions does better, and with a formatting prompt its top prediction collapses to the standard pass on every model while its top-5 programs together still gain. ([abstract](https://arxiv.org/abs/2609.31360))
- `Digest: November 9` relevance and boundary cell (verbatim): This is an adverse check on claims that a learned adaptive-compute router supplies capability beyond a fixed program menu, which parallels 9D's question whether an internal measurement or controller changes outcomes rather than only describing them. Abstract-only: the routers, prompts and search are the authors' reimplementation, and the abstract reports no effect sizes, seed counts or compute-matched comparison for the fixed menu. ([abstract](https://arxiv.org/abs/2609.31360))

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

- Current record page: https://arxiv.org/abs/2609.31360
- Versioned PDF: https://arxiv.org/pdf/2609.31360v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.31360 (captured bytes SHA-256 `86cc58625b0d27253e2550ca5a78787624a03d3a88931f83c7df02e98d9c99de`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 349

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

