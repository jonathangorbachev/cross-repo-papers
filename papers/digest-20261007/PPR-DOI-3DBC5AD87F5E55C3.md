---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3DBC5AD87F5E55C3
title: "Predicting kernel regression learning curves from only raw data statistics"
authors: ["Dhruva Karkada", "Joseph Turnbull", "Yuxi Liu", "James B. Simon"]
year: 2025
doi: "10.48550/arxiv.2510.14878"
doi_type: arxiv-repository-doi
arxiv: "2510.14878v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2510.14878"
latest_url: "https://arxiv.org/abs/2510.14878"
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
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "072effc2bb3bfbb7901b78a36367baf8924e0b06517196614e667fff4193a80b"
arxiv_abs_html_sha256: "01f3c76b5fd710487827708ea0a430b5dc95e48bf2d72f536e3c5e466d7ab3f6"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Predicting kernel regression learning curves from only raw data statistics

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

- `Digest: October 7`; ledger line 401; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Predicting kernel regression learning curves from only raw data statistics** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v3; targeted full text
- `Digest: October 7` finding cell (verbatim): Karkada et al. report that a Hermite eigenstructure ansatz built from only the data covariance and a Hermite decomposition of the target predicts KRR learning curves on CIFAR-5m, SVHN and ImageNet-32 without constructing or diagonalizing a kernel matrix, and that feature-learning MLPs learn Hermite-monomial targets in the same order as HEA-predicted eigenvalues (effective optimization time tracks the inverse square root of the predicted eigenvalue; MSE ≤ 0.1 stopping rule). ([full text](https://arxiv.org/pdf/2510.14878v3))
- `Digest: October 7` relevance and boundary cell (verbatim): A high-value test of the 9D premise that data-side statistics can predict what a learner will learn, but only for kernel regression on binarized image tasks: it does not select data, has no size-matched subset comparison, and its neural-network evidence is one order test (3 trials on headline cases, single trials elsewhere). ([full text](https://arxiv.org/pdf/2510.14878v3))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The HEA accurately predicts both kernel spectra and eigenfunctions across kernel/dataset combinations (Figure 2 shows four settings). — four kernel/dataset (p. 6): "The Hermite eigenstructure ansatz (HEA) accurately predicts the eigenvalues (top)
and eigenfunctions (bottom) of various kernel/dataset combinations."
- The HEA is proven for Gaussian data in two limits and found to hold empirically on real image data. — “Gaussian enough” (p. 1): "We prove the HEA for
Gaussian data, but we find that real image data is often “Gaussian enough” for the
HEA to hold well in practice, enabling us to predict learning curves by applying
prior results relating kernel eigenstructure to test risk."
- From only the covariance and a Hermite target decomposition, the framework predicts KRR sample complexity including constant prefactors on ImageNet. — constant prefactors (p. 2): "We are able to accurately predict
the KRR sample complexity, including constant prefactors, for learning polynomials of the ImageNet
dataset."
- Feature-learning MLPs learn multi-Hermite targets in the order predicted by HEA eigenvalues (steps to online loss threshold measured). — MSE ≤ 0.1 (p. 10): "We train MLPs online on multi-Hermite
polynomial target functions of Gaussian data and CIFAR-5m and count the number of steps niter
required to reach online loss MSE ≤ 0.1."
- Empirical condition for Laplace-kernel agreement: effective data dimension of at least about 20; agreement degrades below that, for narrow kernels, and for less Gaussian data. — deff ≥ 20 (p. 24): "We generally observed that
deff ≥ 20 is a reliable rule of thumb for obtaining good agreement with the HEA using the
Laplace kernel."
- HEA agreement degrades monotonically as datasets get simpler/less Gaussian (CIFAR-10 to SVHN to MNIST to tabular). — less Gaussian (p. 8): "As we make the
dataset simpler (CIFAR → SVHN → MNIST → tabular), these marginals become less Gaussian,
and HEA agreement degrades (Figures 16 and 17)."

- Boundary (search pipeline): Does not establish that these statistics support data selection, curation or per-datapoint valuation: no subset-selection experiment, no size-matched comparison, no retraining test. The proven learner is KRR; the MLP check is a qualitative order test, not predicted learning curves. Real-data validity is limited to binarized balanced image tasks with engineered preprocessing and few or single seeds; nothing here speaks to VLAs, LLMs, or deployment endpoints.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2510.14878v3` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2510.14878
- Versioned PDF: https://arxiv.org/pdf/2510.14878v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2510.14878 (captured bytes SHA-256 `072effc2bb3bfbb7901b78a36367baf8924e0b06517196614e667fff4193a80b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 401

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

