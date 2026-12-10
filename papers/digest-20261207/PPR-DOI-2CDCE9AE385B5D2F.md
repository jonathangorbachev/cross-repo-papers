---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2CDCE9AE385B5D2F
title: "Point-to-set correlations and masked diffusions"
authors: ["Brice Huang", "Rupert Li", "Andrea Montanari"]
year: 2026
doi: "10.48550/arxiv.2612.06473"
doi_type: arxiv-repository-doi
arxiv: "2612.06473v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06473"
latest_url: "https://arxiv.org/abs/2612.06473"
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
categories: ["math.PR", "stat.ML"]
primary_category: "math.PR"
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "d527e2cc33f990047a08f2e0506ad5eed774befd894065418b9669d2facf31ca"
arxiv_abs_html_sha256: "d67b70553e2cb1e68493a6d2f833d905840c5631123a6cfae00fb652e7068cb9"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Point-to-set correlations and masked diffusions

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

- `Digest: December 7`; ledger line 253; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Point-to-set correlations and masked diffusions** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): For discrete masked diffusions on [q]^N with window radius ℓ, Huang et al. prove that uniform decay of the point-to-set correlation I_N(ℓ, t; μ) across all t ∈ [0, 1] implies per-coordinate KL divergence under random unmasking order falls below any ε > 0 once ℓ ≥ ℓ0(ε) as N → ∞, and that on sparse Erdős–Rényi random graphs G(N, γ/N) satisfying Condition 1, I_N(ℓ, t; μ) converges in probability to the Poisson(γ) tree correlation I_∞(ℓ, t). Under additional soft-interaction (ψ(x, y) > 0) and spectral (⟨v, ψv⟩ < 0 for nonzero v orthogonal to 1) conditions, they prove the converse: if lim_{ℓ→∞} I_∞(ℓ, t) ≥ I0 > 0 on a non-empty open interval (t0 − ε, t0 + ε) ⊆ (0, 1), every finite-window sampler (ℓ ≥ 0) incurs lim inf_{N→∞} (1/N) E D(μ∥μ̂^(ℓ)) ≥ c0 for some c0 > 0. ([full text](https://arxiv.org/pdf/2612.06473v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Establishes an exact information-theoretic boundary (tied to statistical-physics shattering transitions and belief propagation) showing when local-window attention or bounded-context masked diffusions can capture target entropy without global context. Its guarantees are asymptotic (allowing o(N) KL error in Theorem 1), restricted to exchangeable sparse Erdős–Rényi pairwise Gibbs models rather than structured text/image distributions, and exclude hard-constraint models (ψ(x, y) = 0) from the Theorem 2 converse. ([full text](https://arxiv.org/pdf/2612.06473v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Point-to-set correlation decay implies arbitrarily small per-coordinate KL error for sufficiently large finite window radius under random unmasking order. — ε > 0 for ℓ ≥ ℓ0(ε) (p. 3): "In particular, if µ satisfies point-to-set correlation decay, then the above holds for every ε > 0."
- Persistence of positive tree point-to-set correlation over an open interval of pinning fractions causes finite-window masked diffusion to fail at any fixed radius ℓ ≥ 0. — c0 > 0 lower bound on (1/N) E D(μ∥μ̂^(ℓ)) (p. 5): "limℓ→∞ I∞ (ℓ, t) ≥ I0 > 0 for every t ∈ (t0 − ε, t0 + ε) ⊆ (0, 1), then window-ℓ masked diffusion fails,"
- Tree belief propagation computes the finite-window marginals at most vertices in parallel with linear edge complexity. — O(ℓq^2 |E(G)|) (p. 11): "The algorithm can be also implemented in parallel with total complexity O(ℓq 2 |E(G)|) [MM09]."

- Boundary (search pipeline): Purely theoretical and asymptotic (N → ∞) with no empirical experiments on neural masked diffusions; relies on Condition 1 second-moment concentration; Theorem 3's proof was generated by GPT-6.1 and revised by the authors; pages 14–31 containing detailed proofs of Theorems 1–3 are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06473v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06473
- Versioned PDF: https://arxiv.org/pdf/2612.06473v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06473 (captured bytes SHA-256 `d527e2cc33f990047a08f2e0506ad5eed774befd894065418b9669d2facf31ca`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.06473.html` (SHA-256 `d67b70553e2cb1e68493a6d2f833d905840c5631123a6cfae00fb652e7068cb9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 253

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
