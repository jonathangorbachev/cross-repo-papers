---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3334CDD05659D3DC
title: "When Does LeJEPA Learn a World Model?"
authors: ["David Klindt", "Yann LeCun", "Randall Balestriero"]
year: 2026
doi: "10.48550/arxiv.2605.26379"
doi_type: arxiv-repository-doi
arxiv: "2605.26379v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.26379"
latest_url: "https://arxiv.org/abs/2605.26379"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-11-10
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "074353133569d2f84d2ac2616bd9f68410e7ae1efd68e1611f0273bac12f8342"
arxiv_abs_html_sha256: "f0e301cdbd7bfc9c711fc2086d6367f4ecbf6a0e024ceb454e5da083c0c6a8f3"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# When Does LeJEPA Learn a World Model?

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

- `Digest: November 10`; ledger line 206; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **When Does LeJEPA Learn a World Model?** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Proves that LeJEPA, alignment plus Gaussian regularization, linearly recovers the world's latent variables from nonlinear observations in worlds where latents evolve under stationary additive-noise transitions, and that among such worlds the Gaussian is the unique latent distribution for which the guarantee holds. The authors further prove an approximate identifiability result, show that linear orthogonal identifiability enables optimal latent-space planning, and validate the theory from 2D examples to 4096-dimensional latents, including ablations, pixel-based robotic control and natural images. ([abstract](https://arxiv.org/abs/2605.26379))
- `Digest: November 10` relevance and boundary cell (verbatim): A guarantee that a latent world model recovers the true degrees of freedom of its world, which is the property the structured-latent-transition programme assumes whenever it plans in latent space instead of observation space. Abstract-only: the guarantee is restricted to stationary additive-noise transitions, and the abstract does not say how far the approximate result degrades or whether the recovered linear map stays usable for control outside the tested settings. ([abstract](https://arxiv.org/abs/2605.26379))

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

- Current record page: https://arxiv.org/abs/2605.26379
- Versioned PDF: https://arxiv.org/pdf/2605.26379v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.26379 (captured bytes SHA-256 `074353133569d2f84d2ac2616bd9f68410e7ae1efd68e1611f0273bac12f8342`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 206

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

