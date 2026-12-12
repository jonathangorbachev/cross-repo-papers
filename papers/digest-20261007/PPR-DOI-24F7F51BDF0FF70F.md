---
type: paper
provenance: external-literature
paper_id: PPR-DOI-24F7F51BDF0FF70F
title: "Exact-Solution Volume and Length Generalization in Transformers"
authors: ["Yijia Jessica Zhu", "David Chiang"]
year: 2026
doi: "10.48550/arxiv.2610.07676"
doi_type: arxiv-repository-doi
arxiv: "2610.07676v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07676"
latest_url: "https://arxiv.org/abs/2610.07676"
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
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "edf9db5f0e335b1129593f751f468315c8db0aa4344f4cf2b4979b1ef9e3ddea"
arxiv_abs_html_sha256: "97c33410313a9ee5bb75a5e34aac50248b4d7d1c3e5203ce9583a3bfe3d5f350"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Exact-Solution Volume and Length Generalization in Transformers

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

- `Digest: October 7`; ledger line 517; section: Safety, alignment, and other standing foundations; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Exact-Solution Volume and Length Generalization in Transformers** · P3 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces normalized exact-solution volume (NESV), the fraction of a bounded parameter region that achieves an exact solution on every input of length n, and establishes asymptotic bounds for fixed-width, single-layer transformers with log n-scaled attention: Θ(1) for FIRST, Θ(1/(n log n)) for MAJORITY, Θ(1/n³) for INDEX, and 0 for PARITY. The authors report consistency with previous empirical results — the faster the exact-solution volume decays with input length, the harder it is to length-generalize on that task — and for INDEX a structurally modified model improves the theoretical bound to Θ(n⁻¹) and achieves 85% accuracy at 10 times the training length versus 60% for the original model. ([abstract](https://arxiv.org/abs/2610.07676))
- `Digest: October 7` relevance and boundary cell (verbatim): Peripheral for the 9D programs: transformer expressivity theory about task-level length generalization with no data-value, memory, or robot component. Abstract-only: whether NESV predicts training outcomes beyond these four tasks and transfers to realistic architectures and objectives is not established. ([abstract](https://arxiv.org/abs/2610.07676))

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

- Current record page: https://arxiv.org/abs/2610.07676
- Versioned PDF: https://arxiv.org/pdf/2610.07676v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07676 (captured bytes SHA-256 `edf9db5f0e335b1129593f751f468315c8db0aa4344f4cf2b4979b1ef9e3ddea`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 517

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

