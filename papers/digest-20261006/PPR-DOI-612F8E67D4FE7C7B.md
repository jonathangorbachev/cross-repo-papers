---
type: paper
provenance: external-literature
paper_id: PPR-DOI-612F8E67D4FE7C7B
title: "Traceprop: Training Data Attribution in a Single Pass"
authors: ["Amit Nautiyal"]
year: 2026
doi: "10.48550/arxiv.2609.32380"
doi_type: arxiv-repository-doi
arxiv: "2609.32380v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.32380"
latest_url: "https://arxiv.org/abs/2609.32380"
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
digest_section: "Data learnability and training value"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "63044b2480db3c06f19d95103c4e43bfff3bf3f8cd7e638ec5297013695d0fa0"
arxiv_abs_html_sha256: "a2d6c8ffde594b2c7ac6191b5c810941c8400d6a5999da5704d1554600253383"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Traceprop: Training Data Attribution in a Single Pass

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

- Digest date: October 6; section: Data learnability and training value; priority: P1; review depth: targeted full text by digest author
- Digest title: Traceprop: Training Data Attribution in a Single Pass
- Digest status/evidence cell: Revision; v2; targeted full text; prior coverage
- Digest finding: Inline projected gradients plus K-FAC statistics add 2.6% training time on Pythia-1B versus 10.7% for LogIX random-init, with ten timing repeats per arm; that strongest LogIX baseline is also single-pass. ([Traceprop](https://arxiv.org/html/2609.32380v2)) Attribution parity is supported by five-seed retraining-based LDS on a small from-scratch transformer, whereas pretrained Pythia-160M/SST-2 is noise-limited and planted-detection tasks show no advantage over gradient norm or representation similarity. ([Traceprop](https://arxiv.org/html/2609.32380v2))
- Digest relevance and boundary: The contribution is lower-cost attribution instrumentation, not a new estimator or demonstrated prospective selector; preserve the cheap controls and a measured retraining-signal ceiling. ([Traceprop](https://arxiv.org/html/2609.32380v2)) Do not extrapolate tiny-model causal-attribution quality to the 1B/6.9B timing models, confuse the 2-KB logging-only component with the full configuration, or repeat the abstract's unqualified one-pass-versus-two framing. ([Traceprop](https://arxiv.org/html/2609.32380v2))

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

- Current record page: https://arxiv.org/abs/2609.32380
- Versioned PDF: https://arxiv.org/pdf/2609.32380v2
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.32380 (captured bytes SHA-256 `63044b2480db3c06f19d95103c4e43bfff3bf3f8cd7e638ec5297013695d0fa0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 100

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

