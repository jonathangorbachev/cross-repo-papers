---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F098517B9EBC64D9
title: "Identifiable World Models from Pretrained Diffusion Representations"
authors: ["Ruchi Sandilya", "Conor Liston", "Logan Grosenick"]
year: 2026
doi: "10.48550/arxiv.2610.07028"
doi_type: arxiv-repository-doi
arxiv: "2610.07028v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07028"
latest_url: "https://arxiv.org/abs/2610.07028"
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
digest_date: October 7
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "223dc7284732a6366b06a547fe296471a9b7d8da7c3fa69c6a7e65c99df4aab0"
arxiv_abs_html_sha256: "bcd39b22e57f64def872b46111ec1d6e9a08e3a0cfc7af65b853a59daa88eb32"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Identifiable World Models from Pretrained Diffusion Representations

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

- `Digest: October 7`; ledger line 351; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Identifiable World Models from Pretrained Diffusion Representations** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): ConDA learns only a lightweight alignment map on top of frozen diffusion latents while transferring auxiliary-variable nonlinear ICA guarantees: under stated TCL/GCL assumptions the aligned representation identifies latent dynamical states up to permutation and componentwise invertible transformations, preserves the latent dynamic structural causal model, and reduces lagged graph recovery to transition-Jacobian sparsity. The authors report that TCL- and GCL-based ConDA achieve near-perfect blockwise state recovery and competitive lagged graph recovery against TDRL, CaRiNG, IDOL, temporal SuaVE, and iVAE on physical and robotic video systems, including exact recovery in a simulated falling-body system and control-perturbation response structure in a simulated bipedal robot. ([abstract](https://arxiv.org/abs/2610.07028))
- `Digest: October 7` relevance and boundary cell (verbatim): It matters for whether latent world-model coordinates are identifiable and intervention-relevant, an evaluation question for HFN-style latent transitions. Abstract-only: the TCL/GCL assumptions, comparator budgets, and any real-system validation are not detailed, so identifiability beyond the simulated settings and under weaker assumptions is not established. ([abstract](https://arxiv.org/abs/2610.07028))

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

- Current record page: https://arxiv.org/abs/2610.07028
- Versioned PDF: https://arxiv.org/pdf/2610.07028v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07028 (captured bytes SHA-256 `223dc7284732a6366b06a547fe296471a9b7d8da7c3fa69c6a7e65c99df4aab0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 351

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

