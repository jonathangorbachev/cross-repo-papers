---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EEF65ACF0A5C02AA
title: "Learnable Hodge-Laplacian Driven Mixture of Experts for Steady-PDE Surrogates on Coarse Unstructured Meshes"
authors: ["Stavros Nousias", "Akis Nousias", "Konstantinos Gkrispanis"]
year: 2026
doi: "10.48550/arxiv.2610.20585"
doi_type: arxiv-repository-doi
arxiv: "2610.20585v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2610.20585"
latest_url: "https://arxiv.org/abs/2610.20585"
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
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce"
datacite_json_sha256: "c278b7e8248db8d361495ee43676f0d52049683f0126865aded06e63f7f85237"
arxiv_abs_html_sha256: "f832df536ee7ff7b38270e9e69053464321bfe7ad58c7d08a9b76bf8a25d88ff"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Learnable Hodge-Laplacian Driven Mixture of Experts for Steady-PDE Surrogates on Coarse Unstructured Meshes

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

- `Digest: November 9`; ledger line 250; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Learnable Hodge-Laplacian Driven Mixture of Experts for Steady-PDE Surrogates on Coarse Unstructured Meshes** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v4; targeted full text; Mon listing; prior digest; prior search
- `Digest: November 9` finding cell (verbatim): On the AirFRANS 800/200 split with about 4.9k-vertex working meshes, the Hodge-routed MoE reports 0.0300 rel-L2 against 0.0436 for Transolver at 3.02M versus 6.00M parameters, but worse surface error (0.00164 versus 0.00143) and lift error (0.0225 versus 0.0103). ([full text](https://arxiv.org/pdf/2610.20585v4))
- `Digest: November 9` relevance and boundary cell (verbatim): The relevant mechanism is the learned Hodge Laplacian as a router and multiscale target decomposer, not the reported error: a steady surrogate on one airfoil dataset does not test whether Hodge-structured transitions help a latent world model. Checkpoints were chosen on test-set error while baselines used validation, so the 0.0300-versus-0.0436 gap is not a clean architecture comparison. ([full text](https://arxiv.org/pdf/2610.20585v4))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The proposed model has the lowest aggregate relative L2 and interior MSE of the five compared models — 31% and 47% below Transolver at 3.02M against 6.00M parameters (rel-L2 0.0300 vs 0.0436) (p. 8): "Our model has the lowest relative L2 error and the lowest interior mean squared error of the five, 31% and 47% below Transolver at half its parameter count."
- Transolver is better on the two wall quantities — 1.14 times lower surface error and 2.2 times lower lift-coefficient error (p. 8): "Transolver has the lower error on the two wall quantities, by a factor of 1.14 on the surface error and 2.2 on the lift coefficient."
- The gain is concentrated in three of the four fields, with the largest difference on turbulent viscosity — lowest relative L2 on three fields and second lowest on uy; largest difference on the eddy viscosity (p. 8): "Specifically, the proposed method demonstrates the lowest relative L2 error on three of the four fields and the second lowest on uy , and the largest difference is on the eddy viscosity."
- The model ordering separates more on turbulent viscosity than on pressure — mean relative L2 over the 200 test cases: 0.063, 0.116, 0.144 and 0.155 on nu_t for (a)-(d), against 0.026, 0.030, 0.066 and 0.085 on p (p. 8): "the mean relative L2 over the 200 test cases is 0.063, 0.116, 0.144 and 0.155 on νt for (a)–(d), against 0.026, 0.030, 0.066 and 0.085 on p."

- Boundary (search pipeline): Does not establish that Hodge-structured routing helps latent world-model transitions, or that the gain survives at the original CFD resolution or on another dataset. The comparison is not compute- or selection-matched, and no run is replicated.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.20585v4` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.20585
- Versioned PDF: https://arxiv.org/pdf/2610.20585v4
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-10.xml` (SHA-256 `752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.20585 (captured bytes SHA-256 `c278b7e8248db8d361495ee43676f0d52049683f0126865aded06e63f7f85237`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 250

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

