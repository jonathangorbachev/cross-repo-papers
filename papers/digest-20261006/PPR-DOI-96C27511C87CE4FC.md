---
type: paper
provenance: external-literature
paper_id: PPR-DOI-96C27511C87CE4FC
title: "Storing Is Not Remembering: LSTM-UT and Bounded Gated Memory for Looped Transformers"
authors: ["Aras Kavuncu", "Muhammad Burhan Hafez"]
year: 2026
doi: "10.48550/arxiv.2609.19521"
doi_type: arxiv-repository-doi
arxiv: "2609.19521v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.19521"
latest_url: "https://arxiv.org/abs/2609.19521"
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
digest_date: October 6
digest_section: "Memory and continual learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "ed099bdbe98a8f99d404ccf7b7ea9ab429928d0474c50959136f00457869f61d"
arxiv_abs_html_sha256: "9aa8e98ace24164cc783ac4a4538eab7eb862c2412c2a67148231b848a2acec7"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Storing Is Not Remembering: LSTM-UT and Bounded Gated Memory for Looped Transformers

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

- Digest date: October 6; section: Memory and continual learning; priority: P2; review depth: abstract level by digest author
- Digest title: Storing Is Not Remembering: LSTM-UT and Bounded Gated Memory for Looped Transformers
- Digest status/evidence cell: Revision; v2; abstract
- Digest finding: On controlled Rule-30 tasks, caching all earlier states in CoTFormer does not ensure usable delayed recall, and retained history can pull a corrected trajectory back toward failure. [Storing Is Not Remembering](https://arxiv.org/abs/2609.19521) Bounded gated LSTM-UT improves depth extrapolation and recall, with additional OpenWebText2 comparisons whose quality/time tradeoff depends on width versus parameter matching. [Storing Is Not Remembering](https://arxiv.org/abs/2609.19521)
- Digest relevance and boundary: The decisive intervention is on whether stored history affects the answer correctly, not whether the target cache block exists. [Storing Is Not Remembering](https://arxiv.org/abs/2609.19521) The abstract's striking extrapolation result includes a single checkpoint at depth 1,000, so it should not be generalized to population-level long-context reliability. [Storing Is Not Remembering](https://arxiv.org/abs/2609.19521)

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

- Current record page: https://arxiv.org/abs/2609.19521
- Versioned PDF: https://arxiv.org/pdf/2609.19521v2
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.19521 (captured bytes SHA-256 `ed099bdbe98a8f99d404ccf7b7ea9ab429928d0474c50959136f00457869f61d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 194

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

