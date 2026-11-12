---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9BCC5CBE63DECC57
title: "ROSE: Risk-Aware Orthogonal Subspace Navigation for Lifelong Knowledge Editing in Multimodal Large Language Models"
authors: ["Lingyun Song", "Ziyao Chen", "Kang Pan", "Xiaolin Han", "Yifei Zhang", "Xiaoqi Wang", "Yudai Pan", "Xuequn Shang"]
year: 2026
doi: "10.48550/arxiv.2611.09770"
doi_type: arxiv-repository-doi
arxiv: "2611.09770v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09770"
latest_url: "https://arxiv.org/abs/2611.09770"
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
categories: ["cs.CL", "cs.AI", "cs.CV"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922"
datacite_json_sha256: "24d2cb132c18f27fe6afb012ba8dcc972415c65cd5b882e8cf029999b981bfba"
arxiv_abs_html_sha256: "c2e51f6298209980c16f8917759e954c6cd320c0ceb663aecf5f0c85df43e8b0"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# ROSE: Risk-Aware Orthogonal Subspace Navigation for Lifelong Knowledge Editing in Multimodal Large Language Models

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

- `Digest: November 9`; ledger line 225; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **ROSE: Risk-Aware Orthogonal Subspace Navigation for Lifelong Knowledge Editing in Multimodal Large Language Models** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): ROSE restricts parameter updates for lifelong multimodal knowledge editing to the orthogonal complement of previously edited subspaces and adds a dynamically computed risk mask that safeguards factual subspaces deemed essential for model stability. The abstract reports competitive results with state-of-the-art approaches across five key metrics on two prominent multimodal benchmarks while maintaining stability over 1,000 sequential updates. ([abstract](https://arxiv.org/abs/2611.09770))
- `Digest: November 9` relevance and boundary cell (verbatim): Protecting prior writes by constraining where new ones land is a direct instance of the destructive-write problem in 9D memory, and the stability horizon matters more here than edit accuracy alone. Abstract-only: the abstract gives no metric values, no baseline names and no evidence about interference on unrelated queries, so the locality claim rests on the benchmark design rather than on a reported control. ([abstract](https://arxiv.org/abs/2611.09770))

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

- Current record page: https://arxiv.org/abs/2611.09770
- Versioned PDF: https://arxiv.org/pdf/2611.09770v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-17.xml` (SHA-256 `5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09770 (captured bytes SHA-256 `24d2cb132c18f27fe6afb012ba8dcc972415c65cd5b882e8cf029999b981bfba`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 225

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

