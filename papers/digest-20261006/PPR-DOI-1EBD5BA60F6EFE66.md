---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1EBD5BA60F6EFE66
title: "Aligning the Query Space: Greedy Information Projection for Language Model Data Selection"
authors: ["Victor Ye Dong", "Kuan-Yun Lee", "Jiamei Shuai", "Shengfei Liu", "Yi Liu", "Jian Jiao"]
year: 2026
doi: "10.48550/arxiv.2603.13790"
doi_type: arxiv-repository-doi
arxiv: "2603.13790v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2603.13790"
latest_url: "https://arxiv.org/abs/2603.13790"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: October 6
digest_section: "Data learnability and training value"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "17c739d217a417514a71f028a3cdc1dd57a074ca9dc2aeb0455f0fb6bff0f0a7"
arxiv_abs_html_sha256: "7bf989ef6c65b208b0439cf7606bc11cb787ee38d493996159892c444a70f6df"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Aligning the Query Space: Greedy Information Projection for Language Model Data Selection

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: Data learnability and training value; priority: P2; review depth: abstract level by digest author
- Digest title: Aligning the Query Space: Greedy Information Projection for Language Model Data Selection
- Digest status/evidence cell: Revision; v2; abstract
- Digest finding: GIP greedily selects embeddings whose span explains residual task/query scores, using a score signal from judgments, metadata, or intrinsic geometry. ([Greedy Information Projection](https://arxiv.org/abs/2603.13790)) The abstract reports small-subset fine-tuning matching or exceeding full data, with extensions to pretraining and RAG passage selection. ([Greedy Information Projection](https://arxiv.org/abs/2603.13790))
- Digest relevance and boundary: This supplies a structural, query-aligned selection comparator, but its Gaussian projection interpretation is not by itself evidence of causal training utility. ([Greedy Information Projection](https://arxiv.org/abs/2603.13790)) Abstract-only: separate externally supplied task knowledge and judgment costs from embedding computation, and do not merge passage-retrieval success with prospective weight-update value. ([Greedy Information Projection](https://arxiv.org/abs/2603.13790))

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2603.13790
- Versioned PDF: https://arxiv.org/pdf/2603.13790v2
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.13790 (captured bytes SHA-256 `17c739d217a417514a71f028a3cdc1dd57a074ca9dc2aeb0455f0fb6bff0f0a7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 108

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

