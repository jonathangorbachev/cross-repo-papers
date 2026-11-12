---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DF1D49311D44EC73
title: "Exploring Variational Regularization of Krylov Subspaces"
authors: ["Alexandre Perrin", "Jérémie Messud", "Sébastien Burdin", "Matthieu Saubanère"]
year: 2026
doi: "10.48550/arxiv.2611.09229"
doi_type: arxiv-repository-doi
arxiv: "2611.09229v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09229"
latest_url: "https://arxiv.org/abs/2611.09229"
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
categories: ["quant-ph", "cond-mat.str-el"]
primary_category: "quant-ph"
digest_date: 2026-11-09
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "703ab9cd5e5aea7f24cfe0e84d96bd7135f85288026482df665c1872c38dee7c"
arxiv_abs_html_sha256: "0f00de61532a06c59005dc0be31c97b0cae3e59f5302c5173c2e47d7fc95b8a1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Exploring Variational Regularization of Krylov Subspaces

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

- `Digest: November 9`; ledger line 223; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Exploring Variational Regularization of Krylov Subspaces** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): At lambda = 0.01 on the N = 4, U = 4 Anderson model, the Hamiltonian-inspired ansatz reaches relative energy error 1.5x10^-7 at n = 10 and 1.9x10^-10 at n = 32 with kappa(S) 10^6 and 10^11, against 1.4x10^-8 at n = 10 for exact Krylov, whose kappa(S) is 10^10 and exceeds 10^15 within about fifteen iterations; the shallow HEA stays at kappa(S) 2.9 but only reaches 7.6x10^-2. ([full text](https://arxiv.org/pdf/2611.09229v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is an 8-qubit exact-statevector study whose winning ansatz is a diagnostic that would need LCU or block-encoding primitives, so it establishes a trade-off, not a usable spectral read. For 9D it supplies the kappa(S) diagnostic and the warning that conditioning and relevance are different objectives, not evidence about a memory system. ([full text](https://arxiv.org/pdf/2611.09229v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Only the Hamiltonian-inspired ansatz approaches Krylov energy convergence while staying far better conditioned. — Table II at lambda = 0.01, N = 4, U = 4: at n = 10, relative energy error 1.5x10^-7 for H(theta), 1.2x10^-3 for VHA and 7.6x10^-2 for HEA against 1.4x10^-8 for exact Krylov, with kappa(S) 10^6, 10^10, 2.9 and 10^10 respectively; at n = 32 H(theta) reaches 1.9x10^-10 with kappa(S) = 10^11 and HEA 7.1x10^-2 with kappa(S) = 5.5. (p. 12): "Krylov (exact)
H(θ)
V HA(θ)
HEA(θ)

n = 10
1.4 × 10−8
1.5 × 10−7
1.2 × 10−3
7.6 × 10−2

n = 32
—
1.9 × 10−10
5.3 × 10−4
7.1 × 10−2

κ(S)
n = 10 n = 32
1010
—
106
1011
1010
1014
2.9
5.5"
- Stronger regularization costs convergence without buying conditioning. — At lambda = 10^-3 and 10^-2 the construction follows exact Krylov for the first ten iterations and then reaches relative error about 10^-9 and 10^-7 around n = 15; lambda = 1 departs after a few iterations. All three keep kappa(S) within one to two orders of magnitude of each other and several orders below the Krylov value. (p. 11): "For λ = 10−3 and 10−2 , the construction
follows the exact Krylov convergence over the first ten
iterations and then enters a much slower regime, reaching
ϵE ≃ 10−9 and 10−7 around n ≃ 15"
- The unregularized Krylov basis conditioning collapses exponentially. — Kappa(S) of the Krylov overlap matrix grows exponentially and exceeds 10^15 within about fifteen iterations (Section VI.A), which is why the classical algorithms reorthogonalize rather than solve in the monomial basis. (p. 11): "All three regularized constructions keep κ(S) several orders of magnitude below
the Krylov value, which grows exponentially and exceeds
1015 within about fifteen iterations."
- The overlap penalty is load-bearing for the shallow ansatz, whose unregularized recursion breaks down. — The VHA lambda = 0 curve terminates at n about 14, where the smallest eigenvalue of S drops below numerical resolution and the Cholesky factorization of the overlap matrix fails. (p. 12): "the generated states become nearly
linearly dependent within a few iterations, the smallest
eigenvalue of S drops below the numerical resolution, and
the Cholesky factorization of the overlap matrix fails,
which terminates the recursion at n ≃ 14."
- An enlarged variational subspace recaptures the fixed Lanczos reference space even when the states do not match. — With D_L = 16 the dimension-normalized principal-angle mismatch saturates around 10^-3, a mean squared principal-angle overlap of about 0.999, although the equal-dimensional subspaces are not identical. (p. 14): "the mismatch saturates around ∆D ≃ 10−3 , corresponding to a mean squared principal-angle overlap of
about 0.999."
- A literal coherent Lanczos step costs exponentially many initial-state preparations. — N(n+1) = 2N(n) + N(n-1) with N0 = N1 = 1 gives 1, 1, 3, 7, 17, 41, ... and N(n) = Theta((1+sqrt2)^n); factorizing the two branches containing the previous state reduces the base to the golden ratio Theta(phi^n) but not the exponential growth. (p. 5): "The first values are
1, 1, 3, 7, 17, 41, . . ."

- Boundary (search pipeline): Does not establish a scalable eigensolver or a practical circuit: the winning ansatz needs linear-combination-of-unitaries or block-encoding primitives, the benchmark is 8 qubits with exact arithmetic, and no shot noise, hardware noise or larger system is tested. It also does not show that a regularized Krylov-like basis preserves the spectral read that a 9D memory needs, or that its conditioning advantage survives finite sampling.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09229v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09229
- Versioned PDF: https://arxiv.org/pdf/2611.09229v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09229 (captured bytes SHA-256 `703ab9cd5e5aea7f24cfe0e84d96bd7135f85288026482df665c1872c38dee7c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 223

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

