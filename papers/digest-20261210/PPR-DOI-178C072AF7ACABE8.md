---
type: paper
provenance: external-literature
paper_id: PPR-DOI-178C072AF7ACABE8
title: "The Implicit Bias of Normalized Momentum Mirror Descent for Separable Linear Classification"
authors: ["Yixuan Yang", "Gao Huang", "Xiangkun Wu", "Song Li"]
year: 2026
doi: "10.48550/arxiv.2612.14387"
doi_type: arxiv-repository-doi
arxiv: "2612.14387v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14387"
latest_url: "https://arxiv.org/abs/2612.14387"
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
categories: ["cs.LG", "math.OC"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "c796494145881bd262647cfe717915044e9831e507af686bdca0a8f9ca2a6fb3"
arxiv_abs_html_sha256: "0b3707d3bb4bbf488b86f17cbd89f785b61d352bfd9de23561dab75a4e6a47d2"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# The Implicit Bias of Normalized Momentum Mirror Descent for Separable Linear Classification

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

- `Digest: December 10`; ledger line 202; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **The Implicit Bias of Normalized Momentum Mirror Descent for Separable Linear Classification** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): For separable linear classification with exponentially tailed losses and smoothed L-homogeneous mirror potentials (L ≥ 2), the authors prove that NMMF (for every EMA time scale τ > 0) and NMMD (for every β ∈ [0, 1), including NMD at β = 0, with η_t = η_0 (t + t_0)^(-a)) converge to the mirror-induced maximum-margin direction at Bregman directional error rates Õ(t^(-1/(L-1))) in continuous time and Õ(t^(-(1-a)/(L-1))) for 0 < a < 1 in discrete time (logarithmic at a = 1), with margin gaps decaying at half the exponent and normalization-before-momentum yielding a sharper Bregman convergence upper bound than normalization-after-momentum for L = 2 and 0 < a < 1/2 (on logistic and exponential losses under an additional relative curvature condition). Experiments on separable Gaussian data confirm invariance of the selected direction across β = 0, 0.6, 0.9, 0.99 and faster decay for smaller a (matching CVXPY maximum-margin solutions in d = 50), and two-layer ReLU networks on 500-example-per-class binary MNIST (digits 4 and 7) and CIFAR-10 (airplane and automobile) consistently attain larger ψ_A-normalized margins at the final iteration when trained with ψ_A than with ψ_E or ψ_B. ([full text](https://arxiv.org/pdf/2612.14387v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Clarifies the geometry-versus-momentum separation behind optimizer-specific implicit biases such as Adam and Muon, showing that mirror geometry selects the limiting classifier while momentum only reshapes optimization speed and transients. Applies strictly to full-batch separable binary linear classification with exponentially tailed losses (plus an O(ε) smoothing gap outside cone-separated ℓ_p^p potentials), with minibatch, multiclass, nonseparable, and deep nonlinear regimes unproven. ([full text](https://arxiv.org/pdf/2612.14387v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Mirror potential ψ uniquely determines the maximum-margin direction u and convergence rates, whereas momentum β < 1 leaves both invariant while altering only trajectories and bound constants. — Invariance across all β ∈ [0, 1) (p. 5): "These results show that the mirror potential ψ determines u and hence the implicit bias. Momentum does not alter either u or the resulting convergence rates, although it may still affect the optimization trajectory and the constants appearing in the bounds."
- Normalizing gradients before applying EMA momentum achieves a strictly faster Bregman convergence rate than applying momentum before normalization in the quadratic, slower-decay regime. — Faster Bregman rate for L = 2, 0 < a < 1/2 (p. 5): "For L = 2 and 0 < a < 1/2, (5) has a provably faster Bregman convergence rate than the variant in Theorem E.3."
- Two-layer ReLU networks trained on binary MNIST and CIFAR-10 achieve the largest ψ_A-normalized final margin when training geometry matches evaluation geometry. — ψ_A > ψ_E > ψ_B final margin ordering (p. 7): "At the final iteration, the normalized margin is consistently largest for ψA , intermediate for ψE , and smallest for ψB ."
- Directional and margin convergence extend to unsmoothed ℓ_p^p potentials (ε = 0) under a cone separation condition (with m(0) ∈ S_X for the flow). — Holds at ε = 0 under Assumption F.1 (p. 52): "Consequently, under the cone separation condition and the remaining assumptions of the respective theorems, the conclusions of Theorems 1, 2 and D.8 continue to hold for the ℓpp geometry at ε = 0; the flow result additionally requires m(0) ∈ SX ."

- Boundary (search pipeline): General homogeneous potentials require smoothing parameter ε > 0 (leaving an O(ε) margin gap in Corollary 2), while exact ε = 0 results in Appendix F cover only ℓ_p^p potentials under a cone separation assumption; middle appendices (pages 8–51) are omitted here, and the two-layer ReLU plots on MNIST and CIFAR-10 report only qualitative visual orderings without exact margin values, multi-seed error bars, or test generalization accuracy.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14387v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14387
- Versioned PDF: https://arxiv.org/pdf/2612.14387v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14387 (captured bytes SHA-256 `c796494145881bd262647cfe717915044e9831e507af686bdca0a8f9ca2a6fb3`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14387.html` (SHA-256 `0b3707d3bb4bbf488b86f17cbd89f785b61d352bfd9de23561dab75a4e6a47d2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 202

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
