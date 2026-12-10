---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D7DEDB190786B9CE
title: "Efficiently Representing Algorithms With Chain-of-Thought Transformers"
authors: ["Yanhong Li", "Anej Svete", "Ashish Sabharwal", "William Merrill"]
year: 2026
doi: "10.48550/arxiv.2606.19697"
doi_type: arxiv-repository-doi
arxiv: "2606.19697v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.19697"
latest_url: "https://arxiv.org/abs/2606.19697"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb"
datacite_json_sha256: "6e0d42867797cff1959ea99c3d20540f5ed55b71a2db8a7e1aa69689f1282f89"
arxiv_abs_html_sha256: "fd1e6f6428a1c8e938ba3a04cc68d8b2b04ed2cd42a520edd85b689eb3fa2e17"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Efficiently Representing Algorithms With Chain-of-Thought Transformers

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

- `Digest: November 30–December 3`; ledger line 570; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Efficiently Representing Algorithms With Chain-of-Thought Transformers** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Proves that chain-of-thought transformers can simulate any Word RAM algorithm (with unit-cost operations on $O(\log n)$-bit words) up to poly-logarithmic overhead in $n$, contrasting with quadratic-overhead Turing-machine simulations. The result holds for fixed-precision poly-logarithmic-width rightmost unique hard-attention transformers, fixed-width log-precision continuous CoT, and transformer layers atop a linear RNN, tightening to log-square overhead for flat instructions and logarithmic overhead for multiplication-free flat instructions. ([abstract](https://arxiv.org/abs/2606.19697))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Advances theoretical understanding of reasoning-model expressivity and hybrid/continuous-CoT architecture dynamics under an algorithmic Word RAM cost model. Abstract-only: is purely an asymptotic worst-case construction with unstated constant factors, parameter counts, and gradient-based learnability guarantees. ([abstract](https://arxiv.org/abs/2606.19697))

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

- Current record page: https://arxiv.org/abs/2606.19697
- Versioned PDF: https://arxiv.org/pdf/2606.19697v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-03.xml` (SHA-256 `4c203adcbc73d3f55f417b8d2956e83a35401bcfac9966ce34f761a64b9121bb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.19697 (captured bytes SHA-256 `6e0d42867797cff1959ea99c3d20540f5ed55b71a2db8a7e1aa69689f1282f89`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2606.19697.html` (SHA-256 `fd1e6f6428a1c8e938ba3a04cc68d8b2b04ed2cd42a520edd85b689eb3fa2e17`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 570

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
