---
type: paper
provenance: external-literature
paper_id: PPR-DOI-06AC3075DC787E9F
title: "PotentialEP: Backprop-Free Training of CIFAR-Scale Generative Models via Equilibrium Propagation"
authors: ["Alex Gower"]
year: 2026
doi: "10.48550/arxiv.2610.14409"
doi_type: arxiv-repository-doi
arxiv: "2610.14409v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2610.14409"
latest_url: "https://arxiv.org/abs/2610.14409"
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
categories: ["cs.LG", "cs.ET", "cs.NE"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45"
datacite_json_sha256: "4e8f84a3931168ff2a779b54d99dc4cdcf98c15da048f5e5f95903863dce15de"
arxiv_abs_html_sha256: "bfd988f8bff6516a106a8ab2a54d26fba532491e84f62079b32cbe6251c93185"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# PotentialEP: Backprop-Free Training of CIFAR-Scale Generative Models via Equilibrium Propagation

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

- `Digest: December 9`; ledger line 253; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **PotentialEP: Backprop-Free Training of CIFAR-Scale Generative Models via Equilibrium Propagation** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): PotentialEP adds a single linear injection term to a predictive coding network so Energy Matching sampling reduces to physical relaxation, matching backprop-trained models' FID to within 0.04 at CIFAR-10 and ImageNet-32 scale. Trained end to end with Equilibrium Propagation, it reproduces backpropagation's parameter updates to a cosine similarity of 0.9998 and reaches an FID of 3.33 on unconditional CIFAR-10, on par with backpropagation's 3.54 (and 3.51 for a backprop-trained architecture of only convolutions and pointwise nonlinearities). ([abstract](https://arxiv.org/abs/2610.14409))
- `Digest: December 9` relevance and boundary cell (verbatim): Relevant to model dynamics and backpropagation-free training, demonstrating Equilibrium Propagation can reach competitive generative quality on CIFAR-10 while a backpropagation-trained architecture without group normalization or attention remains competitive. Abstract-only: omits step counts, seed counts, ImageNet-32 EP-trained FID, and hardware wall-clock or energy measurements. ([abstract](https://arxiv.org/abs/2610.14409))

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

- Current record page: https://arxiv.org/abs/2610.14409
- Versioned PDF: https://arxiv.org/pdf/2610.14409v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-00.xml` (SHA-256 `2f56099e173e0b33c382e5e56c15dd4029f65cce57984d47bed83e2f477c0f45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.14409 (captured bytes SHA-256 `4e8f84a3931168ff2a779b54d99dc4cdcf98c15da048f5e5f95903863dce15de`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2610.14409.html` (SHA-256 `bfd988f8bff6516a106a8ab2a54d26fba532491e84f62079b32cbe6251c93185`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 253

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
