---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C83C737325FE3F1A
title: "TestJack: Should you trust the results in coding benchmarks? Agentic Coding Benchmarks Auditing via Evaluator Evolution"
authors: ["Shuangjie Yao", "Hao Wang", "Koushik Sen", "Simin Chen", "Baishakhi Ray", "Dawn Song"]
year: 2026
doi: "10.48550/arxiv.2610.10619"
doi_type: arxiv-repository-doi
arxiv: "2610.10619v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10619"
latest_url: "https://arxiv.org/abs/2610.10619"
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
categories: ["cs.SE", "cs.AI"]
primary_category: "cs.SE"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "51f4a6a32420c95574f20d1cd29e5826f44b3a656c46dabbb1549b8c2e2afc5a"
arxiv_abs_html_sha256: "7e5c900a278dcf35d2a1c14009c949c22837831575f93ced4d446fcba61a85c0"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# TestJack: Should you trust the results in coding benchmarks? Agentic Coding Benchmarks Auditing via Evaluator Evolution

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

- `Digest: October 7–8`; ledger line 550; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **TestJack: Should you trust the results in coding benchmarks? Agentic Coding Benchmarks Auditing via Evaluator Evolution** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): Cross-list; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): TestJack generates tests targeting prompt requirements a patch may violate, retains only tests passed by the ground-truth patch, and re-examines any trial failures, with each confirmed failure supported by a replayable test. Across 6 frontier model backends and 5 benchmarks such as DeepSWE and SWE Marathon, the authors find about 34.4% of model trials currently judged correct violate the task requirements, lowering the overall resolution rate from 50.6% to 33.2%. ([abstract](https://arxiv.org/abs/2610.10619))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: it quantifies how a fixed evaluator overstates agent capability, bearing on the 9D safety program's reward-hacking concern and on the validity of any selection or curation experiment scored by such tests. Abstract-only: it is an LLM coding-agent audit and gives no datapoint-level, memory, or robot evidence. ([abstract](https://arxiv.org/abs/2610.10619))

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

- Current record page: https://arxiv.org/abs/2610.10619
- Versioned PDF: https://arxiv.org/pdf/2610.10619v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10619 (captured bytes SHA-256 `51f4a6a32420c95574f20d1cd29e5826f44b3a656c46dabbb1549b8c2e2afc5a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 550

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

