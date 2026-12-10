---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FA30A1FB5D05A67D
title: "One-Step Feature Learning in Two-Layer Networks: Polynomial Features"
authors: ["Ethan Young", "Guido Montúfar", "Rishi Sonthalia"]
year: 2026
doi: "10.48550/arxiv.2612.15423"
doi_type: arxiv-repository-doi
arxiv: "2612.15423v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15423"
latest_url: "https://arxiv.org/abs/2612.15423"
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
categories: ["stat.ML", "cs.AI", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-12-10
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "3d419400a9f3f849c5c038b64cd072c6f59c46519542c3fc9e36149acfd67942"
arxiv_abs_html_sha256: "7b30605584e75ca8ef3985c9872b666317949fdabbc12c408970bbc03cde5c22"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# One-Step Feature Learning in Two-Layer Networks: Polynomial Features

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

- `Digest: December 10`; ledger line 198; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **One-Step Feature Learning in Two-Layer Networks: Polynomial Features** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): In the proportional regime (n/d -> ψ_1, m/d -> ψ_2) for two-layer networks after one gradient step on Gaussian inputs with bounded bulk (\|\|Σ_B\|\|_op = O(1)) and rank-one spike (0 <= ν < 1/2), the degree-L Hermite truncation F_1^(L,τ) matches the truncated bulk reference F_B^(L,τ) up to o(sqrt(n)) operator norm for κ > 1/2 and matches F_B^(L,τ) plus a low-rank polynomial correction of rank at most (ℓ_κ + 3 choose 3) (ℓ_κ = min{L, ⌊(2κ)^(-1)⌋}, at most 4, 10, 20, 35 directions for ℓ_κ = 1, 2, 3, 4) for 1 <= ℓ_κ <= L, while entrywise updates stay n^(-κ+o(1)) = o(1) and κ = 0 reaches the μP scale η ≍ m n^(-2ν) (mean-field) or η ≍ m^(1/2) n^(-2ν) (NTK). Bulk-gradient variance contractions generate a sqrt(n)-scale constant shift whose omission makes ordinary-power approximations (Moniri et al., 2025) diverge in synthetic mean-field tests (α = 0.32, 10 repetitions), while on balanced MNIST 3-versus-8 (α_B = 1.596) and Fashion-MNIST 0-versus-6 (α_B = 1.269) across 10 paired repetitions at D ∈ {2, 3, 5}, first-layer updates remain concentrated and task-aligned with lifted leading weight singular values visible at depths two and three. ([full text](https://arxiv.org/pdf/2612.15423v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Mathematically explains how input spikes, ill-conditioned bulk spectra, and network scaling jointly govern one-step polynomial feature emergence, lower the μP learning-rate threshold, and force variance-matched Hermite contractions that naive power expansions miss. Strictly characterizes a single full-batch step with fixed outer weights on Gaussian spiked inputs (requiring power-law bulk decay for full smooth activations), with multi-step coupled evolution and downstream generalization left untested here. ([full text](https://arxiv.org/pdf/2612.15423v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The polynomial hierarchy holds for arbitrary bounded bulk covariances without requiring well-conditioning or invertibility. — ∥ΣB ∥op = O(1), no lower eigenvalue bound (p. 11): "We only require ∥ΣB ∥op = O(1), with no lower bound on the smallest eigenvalue of ΣB . Hence, the bulk covariance can be anisotropic, ill-conditioned, or even singular."
- The critical threshold κ = 0 recovers mean-field μP scaling at ν = 0 and lowers the required step size by n^(2ν) when a spike is present. — η ≍ mn^(−2ν) (MF), η ≍ m^(1/2)n^(−2ν) (NTK) (p. 13): "We see that κ = 0 gives η ≍ mn−2ν under mean-field scaling and η ≍ m1/2 n−2ν under NTK scaling. When ν = 0, this recovers the usual mean-field µP learning rate η ≍ m. When ν > 0, the required step size is reduced by a factor of n2ν ."
- Empirical image covariances on balanced MNIST and Fashion-MNIST exhibit power-law spectral decay over ranks 10–200. — α_B = 1.596 (MNIST), α_B = 1.269 (Fashion-MNIST) (p. 123): "gives αB = 1.596 for MNIST and αB = 1.269 for Fashion-MNIST. Figure 6 displays the eigenvalues and fitted curves."
- In deeper networks (D ∈ {2, 3, 5}), one-step first-layer updates stay task-aligned and concentrated across all depths, though attenuation reduces visible spectral separation at depth five. — Lifted leading direction at depths 2 and 3; attenuated at depth 5 (p. 128): "A lifted leading direction is visible at depths two and three. At depth five, the complete weight spectrum is close to the initialization spectrum. The update itself remains concentrated and task aligned."

- Boundary (search pipeline): Middle pages (15–121, covering Sections 3.3–5 and proofs) are omitted in the provided text; extending the o(sqrt(n)) operator-norm bound from Hermite truncations to full non-polynomial activations remains unproven without power-law bulk spectral decay, and real-data/deeper-network experiments report only singular-value spectra and subspace alignments without downstream test error or multi-step training.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15423v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15423
- Versioned PDF: https://arxiv.org/pdf/2612.15423v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15423 (captured bytes SHA-256 `3d419400a9f3f849c5c038b64cd072c6f59c46519542c3fc9e36149acfd67942`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.15423.html` (SHA-256 `7b30605584e75ca8ef3985c9872b666317949fdabbc12c408970bbc03cde5c22`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 198

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
