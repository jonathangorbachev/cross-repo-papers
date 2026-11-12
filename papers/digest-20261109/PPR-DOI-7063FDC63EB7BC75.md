---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7063FDC63EB7BC75
title: "LAPLEX: The FFT of Learnable Laplace Kernels"
authors: ["Łukasz Struski", "Hanna Blazhko", "Piotr Kubaty", "Jacek Tabor"]
year: 2026
doi: "10.48550/arxiv.2605.24584"
doi_type: arxiv-repository-doi
arxiv: "2605.24584v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.24584"
latest_url: "https://arxiv.org/abs/2605.24584"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "3bf82c09d9c01ebd6eaf21b6923ac7726206697aaad8e474490b5280c1109d8b"
arxiv_abs_html_sha256: "96be88ede317012c863131dc9903077d25a79f9631e18446c72e99bd5a45f962"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# LAPLEX: The FFT of Learnable Laplace Kernels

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

- `Digest: November 9`; ledger line 221; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **LAPLEX: The FFT of Learnable Laplace Kernels** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing; prior search
- `Digest: November 9` finding cell (verbatim): LAPLEX introduces exact trainable Laplace-kernel operators in which a typically full-rank dense matrix is defined implicitly by learnable coordinate anchors with FFT-like scaling, supporting trainable matrix-vector operations at vector dimensions up to 10^9 on modern GPUs. The same primitive serves as an efficient Gram operator for high-dimensional covariance models on flattened images of dimension 3 · 10^6, so a dense geometry is learned without storing a dense matrix. ([abstract](https://arxiv.org/abs/2605.24584))
- `Digest: November 9` relevance and boundary cell (verbatim): Offers a trainable operator family with FFT-like scaling that could act as an alternative to Chebyshev or Krylov reads in the CELL memory, since it keeps a dense geometry without storing a dense matrix. Abstract-only: no memory, retrieval or associative task is evaluated, so its fit to read/write geometry and its cost against matched spectral approximations remain unestablished. ([abstract](https://arxiv.org/abs/2605.24584))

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

- Current record page: https://arxiv.org/abs/2605.24584
- Versioned PDF: https://arxiv.org/pdf/2605.24584v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.24584 (captured bytes SHA-256 `3bf82c09d9c01ebd6eaf21b6923ac7726206697aaad8e474490b5280c1109d8b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 221

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

