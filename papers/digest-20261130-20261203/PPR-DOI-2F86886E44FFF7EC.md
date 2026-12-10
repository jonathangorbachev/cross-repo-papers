---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2F86886E44FFF7EC
title: "Attention Can Hold Tokens Apart: Stable Clusters Beyond the Value Spectrum in Causal Self-Attention"
authors: ["Jinran Yi"]
year: 2026
doi: "10.48550/arxiv.2611.39030"
doi_type: arxiv-repository-doi
arxiv: "2611.39030v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39030"
latest_url: "https://arxiv.org/abs/2611.39030"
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
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "e55b9ee007834b4abaeaf245fb5e446d5db31d7011a085122f9833db3e5e7476"
arxiv_abs_html_sha256: "f74586fefdd4497c471c2afd4626cba0394566be8522739590f3519020e0dd30"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Attention Can Hold Tokens Apart: Stable Clusters Beyond the Value Spectrum in Causal Self-Attention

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

- `Digest: November 30–December 3`; ledger line 494; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Attention Can Hold Tokens Apart: Stable Clusters Beyond the Value Spectrum in Causal Self-Attention** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): In the continuous-time causal self-attention flow on Sd−1 (extending to discrete normalized residual updates for every η > 0), the author disproves Karagodin et al.'s two-cluster conjecture by constructing hyperbolic off-eigenvector sinks for V = diag(8, 3)—attracting 38.05% of 20,000 random initializations with A0 for n = 2 and yielding 20.0% three-cluster convergence (2.0% to a sink pairwise at least 90◦ apart) across 20,000 runs for n = 3—and proving for diagonal score matrices diag(a, b) with a ≥ 0 that off-axis attractors exist for some value spectrum if and only if b − a > (1+a)/2 (sharp uniform gap 1/2, with at most 3 attracting destinations for any 2 × 2 score matrix). Conversely, when the top eigenvalue of V has multiplicity dim L ≥ 2 (turning the Theorem 3.1 sink into a saddle with expansion rate 10/3 for V = diag(8, 3, 8)), every non-consensus equilibrium is unstable for all n and A, and almost-sure single-cluster consensus holds when sequence length is at most dim L or L⊥ is one-dimensional. ([full text](https://arxiv.org/pdf/2611.39030v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Important correction for transformer representation-collapse and rank-collapse theory: proves that causal attention geometry (Q^T K score gaps) can override the value spectrum to maintain off-axis or multi-cluster equilibria, showing off-axis attractors appear for every gap m1 - m0 > 1/(2\beta) beyond Nguyen et al.'s block condition m1 < m0 + 1/(2\beta) (with exact planar threshold m1 - m0 > m0/2 + 1/(2\beta) for fixed m0 > 0). Idealized pure-attention spherical dynamics with fixed weights across depth and no MLPs or unnormalized residuals; general repeated-eigenvalue consensus beyond n <= dim L or one-dimensional complements remains open, and no trained-transformer measurements appear in the excerpt. ([full text](https://arxiv.org/pdf/2611.39030v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- In the full two-token planar system with V = diag(8, 3) and score matrix A0, floating-point simulations show a substantial basin for off-axis equilibria. — 38.05% of 20,000 random initializations (p. 5): "For the full two-token system with both tokens uniform, a numerical integration of 20,000 random initializations with A0 ended at an off-axis configuration in 38.05% of the runs (all runs converged; a floating-point diagnostic, not part of any proof)."
- For diagonal planar score matrices diag(a, b) with a ≥ 0, 1/2 is the sharp uniform score-gap threshold for positive-definite matrices to admit an off-axis attractor for some positive value spectrum. — (1/2, ∞) score-gap threshold (p. 7): "Consequently, the set of score gaps b − a for which some positive-definite diagonal A (with some V ) has an off-axis attractor is exactly (1/2, ∞), while no diagonal A with a ≥ 0 and b − a ≤ 1/2 has one for any V = diag(λ, µ), λ > µ > 0."
- For three planar tokens with V = diag(8, 3), a non-block-diagonal score matrix creates a hyperbolic sink with three distinct clusters pairwise at least 90 degrees apart, persisting under discrete normalized residual updates. — 3 clusters ≥ 90◦ apart for all η > 0 (p. 10): "Hence an open set of initializations converges to three distinct directions, pairwise at least 90◦ apart, although V has two distinct positive eigenvalues. The configuration is also an attracting fixed point of the normalized residual update for every η > 0."
- When the top eigenvalue of V has multiplicity at least two under hypothesis (H), every equilibrium outside the consensus set is unstable regardless of sequence length or score matrix. — positive Jacobian eigenvalue outside consensus for all n and A (p. 11): "Assume (H). For every n and every score matrix A, every equilibrium of (CSA) outside the consensus set C = {(ξ, . . . , ξ) : ξ ∈ L, ∥ξ∥ = 1} has a Jacobian eigenvalue with positive real part."

- Boundary (search pipeline): Pages 12–13 (containing full statements of Theorems 6.4–6.6 and Section 7) are omitted from the provided excerpt, though proofs are visible in Appendix B. No empirical experiments are performed on trained transformers to test whether the required score gaps and non-block Q⊤K structures occur in practical language models with MLPs and layer-varying parameters.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.39030v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.39030
- Versioned PDF: https://arxiv.org/pdf/2611.39030v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39030 (captured bytes SHA-256 `e55b9ee007834b4abaeaf245fb5e446d5db31d7011a085122f9833db3e5e7476`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39030.html` (SHA-256 `f74586fefdd4497c471c2afd4626cba0394566be8522739590f3519020e0dd30`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 494

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
