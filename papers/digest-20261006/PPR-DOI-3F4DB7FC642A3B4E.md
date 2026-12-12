---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3F4DB7FC642A3B4E
title: "What Is a Repeated Token Worth? The Scaling Geometry of Multi-Epoch Pretraining"
authors: ["Yekun Chai", "Haoyi Xiong"]
year: 2026
doi: "10.48550/arxiv.2610.05591"
doi_type: arxiv-repository-doi
arxiv: "2610.05591v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.05591"
latest_url: "https://arxiv.org/abs/2610.05591"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: October 6
digest_section: "Data learnability and training value"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6"
datacite_json_sha256: "859f17446be8bd953bf8fc812e5157b54288ca1d5e8bfb323ef88e9a13fd5829"
arxiv_abs_html_sha256: "50cad21ea883073c265eebb82c977965f5e3728c0312e58d63abeb073067935d"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# What Is a Repeated Token Worth? The Scaling Geometry of Multi-Epoch Pretraining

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

- Digest date: October 6; section: Data learnability and training value; priority: P1; review depth: abstract level by digest author
- Digest title: What Is a Repeated Token Worth? The Scaling Geometry of Multi-Epoch Pretraining
- Digest status/evidence cell: New; v1; abstract
- Digest finding: The paper separates repetition's value against one epoch on the same data from its opportunity cost against fresh data at equal compute. ([Repeated-token value](https://arxiv.org/abs/2610.05591)) At identical counts, consecutive shard replay can worsen loss by up to 0.46 bits per byte, concentrated repeats also hurt, and model-size trends depend on whether unique data are fixed or scale with the model. ([Repeated-token value](https://arxiv.org/abs/2610.05591))
- Digest relevance and boundary: Dose and ordering should therefore be explicit experimental axes rather than treating dataset cardinality as the training budget. ([Repeated-token value](https://arxiv.org/abs/2610.05591)) Abstract-only: the empirical critical-epoch relation does not yet establish a transferable per-example score or a robotics retention horizon; compare fresh versus repeated data under separately matched unique-data and compute constraints. ([Repeated-token value](https://arxiv.org/abs/2610.05591))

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

- Current record page: https://arxiv.org/abs/2610.05591
- Versioned PDF: https://arxiv.org/pdf/2610.05591v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-04.xml` (SHA-256 `97981db5581087734985854429ba20e199264dea17d2b436f2b7b383baa8f3e6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.05591 (captured bytes SHA-256 `859f17446be8bd953bf8fc812e5157b54288ca1d5e8bfb323ef88e9a13fd5829`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 106

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

