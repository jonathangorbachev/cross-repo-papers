---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D7D9FCC6B6187AA2
title: "The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent"
authors: ["Adélie Benhaim", "Francis Bach", "Frederik Kunstner"]
year: 2026
doi: "10.48550/arxiv.2612.02334"
doi_type: arxiv-repository-doi
arxiv: "2612.02334v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02334"
latest_url: "https://arxiv.org/abs/2612.02334"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "56a6f02c3b4ea8906737496403c42e9afdc82dbcc8b2c6732f751f75973c3955"
arxiv_abs_html_sha256: "ff40962e5783300ce3d93239ef7c87eb0197b3cd87bf5013355a20268b8cd082"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent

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

- `Digest: November 30–December 3`; ledger line 148; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **The Cross-Entropy Gap: Scaling Laws for Sign Descent and Gradient Descent** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Studying gradient descent and sign descent on a linear bigram model with Zipfian token frequencies pi_k proportional to 1/k under cross-entropy loss via a two-stage reduction to decoupled exponential flow and a random-residual oscillation model, the authors prove that iterations to reach relative error epsilon scale as d^2 for gradient descent versus only logarithmically in vocabulary size d for sign descent. Synthetic and OpenWebText experiments verify these scaling laws, helping explain Adam-family optimizers' advantage on heavy-tailed language tasks. ([abstract](https://arxiv.org/abs/2612.02334))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Clean theoretical pretraining-dynamics result explaining why sign-based optimizers outperform gradient descent under Zipfian cross-entropy loss. Abstract-only: theory covers only a linear bigram model without full Adam momentum or preconditioning, and omits quantitative OpenWebText loss or runtime numbers. ([abstract](https://arxiv.org/abs/2612.02334))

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

- Current record page: https://arxiv.org/abs/2612.02334
- Versioned PDF: https://arxiv.org/pdf/2612.02334v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02334 (captured bytes SHA-256 `56a6f02c3b4ea8906737496403c42e9afdc82dbcc8b2c6732f751f75973c3955`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.02334.html` (SHA-256 `ff40962e5783300ce3d93239ef7c87eb0197b3cd87bf5013355a20268b8cd082`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 148

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
