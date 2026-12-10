---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A5C6D4A84123F7D7
title: "Can Self-Play Keep Improving Itself? One Step of Memory Raises Its Error Tolerance"
authors: ["Yilin Jiang"]
year: 2026
doi: "10.48550/arxiv.2611.40652"
doi_type: arxiv-repository-doi
arxiv: "2611.40652v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40652"
latest_url: "https://arxiv.org/abs/2611.40652"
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
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "644ea60591256a28da873f8bcd272d55a463ef36181573e8248d83354c754cb6"
arxiv_abs_html_sha256: "c4c9cde4b5c3c67deb2618a3a046cdee01bdf5e322430dc6e02d6d94dae6c4f8"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Can Self-Play Keep Improving Itself? One Step of Memory Raises Its Error Tolerance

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

- `Digest: November 30–December 3`; ledger line 261; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Can Self-Play Keep Improving Itself? One Step of Memory Raises Its Error Tolerance** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Studies verifier-guided self-play theorem proving with forgetting on 3-regular trees with edges subdivided into paths of length L, proving that any memoryless local curriculum proposing within distance k (abstracting STP, R-Zero, and Absolute Zero) can stall at training error O(k^5/L^2). Storing one step of memory—each sample's parent—and proposing outward raises tolerable training error to 1-2^{-1/L} (about (ln 2)/L), a factor of order L gain at the oracle cost of a lazy random walk. ([abstract](https://arxiv.org/abs/2611.40652))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Clean theoretical characterization of post-training self-play curriculum dynamics, showing minimal directional memory prevents stalling under catastrophic forgetting. Abstract-only: is purely theoretical on subdivided trees without empirical theorem-proving evaluations, noisy verifiers, or general graph structures. ([abstract](https://arxiv.org/abs/2611.40652))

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

- Current record page: https://arxiv.org/abs/2611.40652
- Versioned PDF: https://arxiv.org/pdf/2611.40652v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40652 (captured bytes SHA-256 `644ea60591256a28da873f8bcd272d55a463ef36181573e8248d83354c754cb6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40652.html` (SHA-256 `c4c9cde4b5c3c67deb2618a3a046cdee01bdf5e322430dc6e02d6d94dae6c4f8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 261

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
