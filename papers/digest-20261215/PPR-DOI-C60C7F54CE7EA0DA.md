---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C60C7F54CE7EA0DA
title: "Marc: Preserving Adaptive Updates with Limited Optimizer State"
authors: ["Kai Hu", "Syed Sadaqat Ali Shah", "Hua Huang"]
year: 2026
doi: "10.48550/arxiv.2612.20521"
doi_type: arxiv-repository-doi
arxiv: "2612.20521v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20521"
latest_url: "https://arxiv.org/abs/2612.20521"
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
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "e55434d0c76c77ef4ee35767d11c0e2af0ae0ea1d7eeb5d7109414172b7bbae3"
arxiv_abs_html_sha256: "7cd89168bd81de0263d5ab9d5177a9f721743e6959b424a797b5296578f4a1b7"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Marc: Preserving Adaptive Updates with Limited Optimizer State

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

- `Digest: December 15`; ledger line 122; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Marc: Preserving Adaptive Updates with Limited Optimizer State** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): By retaining dense momentum and linearly compressing gradient-prediction squared errors, the authors derive matching local minimax error bounds governed by the first omitted eigenvalue and propose Marc, a row-and-column normalized adaptive optimizer using mn+m+n recurrent scalars per m x n matrix. Across 72 matrix-checkpoint pairs, residual compression cuts mean relative full-update error by 15.3% over direct scale compression; in three paired 105M GPT runs Marc outperforms an inverse-square baseline, and on Pythia-1B it cuts peak GPU memory by 22.0% (17.10 to 13.34 GiB) while matching AdamW validation perplexity (16.447 vs. 16.441). ([abstract](https://arxiv.org/abs/2612.20521))
- `Digest: December 15` relevance and boundary cell (verbatim): Directly relevant to pre-training efficiency, pairing minimax approximation theory with a memory-saving optimizer that matches AdamW perplexity at 1B scale. Abstract-only: omits 105M GPT validation loss numbers, training token budgets, step-time throughput overhead, and multi-seed variance on Pythia-1B. ([abstract](https://arxiv.org/abs/2612.20521))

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

- Current record page: https://arxiv.org/abs/2612.20521
- Versioned PDF: https://arxiv.org/pdf/2612.20521v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20521 (captured bytes SHA-256 `e55434d0c76c77ef4ee35767d11c0e2af0ae0ea1d7eeb5d7109414172b7bbae3`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20521.html` (SHA-256 `7cd89168bd81de0263d5ab9d5177a9f721743e6959b424a797b5296578f4a1b7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 122

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
