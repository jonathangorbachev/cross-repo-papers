---
type: paper
provenance: external-literature
paper_id: PPR-DOI-433D148E0CBBA101
title: "Geometry-aware similarity metrics for neural representations on Riemannian and statistical manifolds"
authors: ["N Alex Cayco-Gajic", "Arthur Pellegrino"]
year: 2026
doi: "10.48550/arxiv.2603.28764"
doi_type: arxiv-repository-doi
arxiv: "2603.28764v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2603.28764"
latest_url: "https://arxiv.org/abs/2603.28764"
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
categories: ["cs.LG", "cs.AI", "math.DG", "q-bio.NC"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d"
datacite_json_sha256: "d9c2fd4f76f481c1105ad4e8c433d5715313cd2079ec7c3613a951532bcec876"
arxiv_abs_html_sha256: "85d51a6e8dab2107f848946aae535d41168ca1c98477b7f56243339fc9733882"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Geometry-aware similarity metrics for neural representations on Riemannian and statistical manifolds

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

- `Digest: November 10`; ledger line 357; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Geometry-aware similarity metrics for neural representations on Riemannian and statistical manifolds** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper argues that CKA and RSA compare the extrinsic geometry of representations in state space and can therefore miss distinctions between different computations, and introduces metric similarity analysis (MSA), which uses Riemannian geometry to compare intrinsic geometry under the manifold hypothesis. It reports applying MSA to separate rich from lazy learning regimes in deep networks, to compare recurrent network and state-space-model dynamics, and to study statistical manifolds of diffusion models. ([abstract](https://arxiv.org/abs/2603.28764))
- `Digest: November 10` relevance and boundary cell (verbatim): Directly relevant to the representation-geometry strand: a checkpoint comparison invariant to extrinsic parameterization is what the program needs if representational change is to be used as a learning signal rather than a visualization. Abstract-only: no quantitative comparison against CKA or RSA, no datasets or model scales and no evidence that MSA differences predict behaviour are given, so its advantage over existing similarity measures is asserted rather than measured here. ([abstract](https://arxiv.org/abs/2603.28764))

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

- Current record page: https://arxiv.org/abs/2603.28764
- Versioned PDF: https://arxiv.org/pdf/2603.28764v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-02.xml` (SHA-256 `bbd20738d7378498f450b60188bf6261bb3ef3e02c87aa225ae6a66b30c5ef1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2603.28764 (captured bytes SHA-256 `d9c2fd4f76f481c1105ad4e8c433d5715313cd2079ec7c3613a951532bcec876`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 357

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

