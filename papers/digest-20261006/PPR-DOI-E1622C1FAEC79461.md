---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E1622C1FAEC79461
title: "Replay in the Silent Degrees of Freedom: Continual Learning Without an Offline Phase"
authors: ["Yanhai Zhang", "Jie Zhang", "Chi Xu"]
year: 2026
doi: "10.48550/arxiv.2609.31630"
doi_type: arxiv-repository-doi
arxiv: "2609.31630v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.31630"
latest_url: "https://arxiv.org/abs/2609.31630"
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
categories: ["cs.LG", "cs.NE", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 6
digest_section: "Memory and continual learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "e8f9df1c61c17fd6315c16bbc35c398c531187407a9cf10951c093648c9fc4c0"
arxiv_abs_html_sha256: "59a4df304af58284fe5bb042153f29d7b1a27f5b30a03874a28c972f60bd39e2"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Replay in the Silent Degrees of Freedom: Continual Learning Without an Offline Phase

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

- Digest date: October 6; section: Memory and continual learning; priority: P1; review depth: targeted full text by digest author
- Digest title: Replay in the Silent Degrees of Freedom: Continual Learning Without an Offline Phase
- Digest status/evidence cell: Revision; v2; targeted full text
- Digest finding: Silent-synapse replay protects the current hidden computation, while refractory rotation accounts for most of the accuracy benefit and the plastic readout still permits prediction changes. [Replay in the Silent Degrees of Freedom](https://arxiv.org/html/2609.31630v2) Under matched micro-batch schedules DER++ leads by 1.5 points with five epochs, the proposed system leads by 1.6 in a single pass, and ER-ACE/DER++ remain stronger on raw split CIFAR-10 with five epochs. [Replay in the Silent Degrees of Freedom](https://arxiv.org/html/2609.31630v2)
- Digest relevance and boundary: The operational benefit is concurrent consolidation, not free computation: the headline schedule uses 2.2 times the offline replay samples, 35 times the updates, and 8.8 versus 1.4 CPU minutes in single timing runs. [Replay in the Silent Degrees of Freedom](https://arxiv.org/html/2609.31630v2) Main comparisons use held-out training tenths after development on official test sets, with six seeds for headline cells and 9% sample overlap between the two headline evaluation splits; neither closed-loop control nor large-model transfer is established. [Replay in the Silent Degrees of Freedom](https://arxiv.org/html/2609.31630v2)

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

- Current record page: https://arxiv.org/abs/2609.31630
- Versioned PDF: https://arxiv.org/pdf/2609.31630v2
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.31630 (captured bytes SHA-256 `e8f9df1c61c17fd6315c16bbc35c398c531187407a9cf10951c093648c9fc4c0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 186

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

