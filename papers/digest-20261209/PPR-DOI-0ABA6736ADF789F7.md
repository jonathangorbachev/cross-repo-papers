---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0ABA6736ADF789F7
title: "Central Limit Theorem and Gaussian Fluctuations for Mean-Field Transformer Dynamics"
authors: ["Andrej Srakar"]
year: 2026
doi: "10.48550/arxiv.2612.11871"
doi_type: arxiv-repository-doi
arxiv: "2612.11871v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11871"
latest_url: "https://arxiv.org/abs/2612.11871"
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
categories: ["math.PR", "cs.AI", "cs.LG", "math.FA"]
primary_category: "math.PR"
digest_date: 2026-12-09
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "861a120d77761db4ea9e494e7df192f055a6b01a98f44983527d09b84227f2b1"
arxiv_abs_html_sha256: "2506533636af9054ae26ff786369697ceee8160151fd5cdef507c3a46f508555"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Central Limit Theorem and Gaussian Fluctuations for Mean-Field Transformer Dynamics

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

- `Digest: December 9`; ledger line 236; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 9` paper/priority cell (verbatim): **Central Limit Theorem and Gaussian Fluctuations for Mean-Field Transformer Dynamics** · P2 †
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): For an idealized continuous-depth, single-head self-attention particle system on the unit sphere S^{d-1} (d >= 2) with deterministic bounded matrices Q_t, K_t, V_t on [0, T] and i.i.d. initial embeddings, the author proves a functional central limit theorem for eta_t^N = sqrt(N)(mu_t^N - mu_t) in C([0, T]; H^{-(r+1)}(S^{d-1})) for every integer r > (d - 1)/2 + 1. Because global H^{-r} Lipschitz stability keeps empirical errors at O_P(N^{-1/2}) and the Taylor remainder is quadratic, eta^N converges to the unique centered Gaussian solution of a deterministic linear nonlocal transport equation whose covariance is inherited solely from the initial empirical measure without temporal white noise. ([full text](https://arxiv.org/pdf/2612.11871v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Provides an exact mean-field fluctuation equation and backward-propagator covariance formula for finite-context N^{-1/2} token-sampling error, establishing that the softmax denominator correction is indispensable for centering the nonlocal operator and that a nonlocal global-value-average response term persists even when attention scores are constant (beta = 0). Sharp boundary: purely theoretical analysis of deterministic single-head attention on a fixed finite horizon [0, T] with no empirical experiments, random weights, multi-head/MLP blocks, causal masking, or depth-uniform bounds. ([full text](https://arxiv.org/pdf/2612.11871v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Randomness in the finite-N self-attention particle system arises solely from the i.i.d. initial token sample, with deterministic subsequent evolution. — Deterministic dynamics conditional on i.i.d. initial sample (p. 1): "The finite system is deterministic conditional on its initial token embeddings; its randomness is generated by an i.i.d. initial sample."
- Global Lipschitz stability in H^{-r} holds uniformly in initial measures without small-neighborhood localization. — sup_{t<=T} ||mu_t^1 - mu_t^2||_{-r} <= C_T ||mu_0^1 - mu_0^2||_{-r} (p. 5): "The following estimate is the analytic core of the paper. It is global, uniform in the initial data, and requires no neighbourhood of µ0 ."
- The limiting fluctuation field eta is a unique centered Gaussian process conserving zero total mass over [0, T]. — Functional CLT limit in C([0, T]; H^{-(r+1)}(S^{d-1})) (p. 12): "In particular η is a centered Gaussian process with zero total mass at every time."
- The analyzed model is restricted to single-head continuous-depth attention on the sphere with deterministic bounded weight matrices. — Single-head continuous-depth spherical idealization (p. 14): "The model isolates a single-head, continuous-depth self-attention mechanism with a spherical state constraint and deterministic bounded matrices."

- Boundary (search pipeline): No numerical simulations or empirical experiments are included to test the N^{-1/2} asymptotic rate at realistic LLM context lengths, and the projection onto S^{d-1} only crudely approximates practical LayerNorm/RMSNorm; moreover, as noted by the author, long-time stationary covariance requires unproved spectral decay assumptions on B_t.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11871v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11871
- Versioned PDF: https://arxiv.org/pdf/2612.11871v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11871 (captured bytes SHA-256 `861a120d77761db4ea9e494e7df192f055a6b01a98f44983527d09b84227f2b1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11871.html` (SHA-256 `2506533636af9054ae26ff786369697ceee8160151fd5cdef507c3a46f508555`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 236

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
