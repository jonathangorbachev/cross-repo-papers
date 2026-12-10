---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D814A5D2FF386F2E
title: "From Local Scores to Local Laws: Limits and Guarantees of Temporal Locality in Video Diffusion"
authors: ["Junwei Su", "Xingyu Xia", "Shan Wu"]
year: 2026
doi: "10.48550/arxiv.2612.14941"
doi_type: arxiv-repository-doi
arxiv: "2612.14941v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14941"
latest_url: "https://arxiv.org/abs/2612.14941"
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
categories: ["cs.AI", "cs.IT", "cs.LG"]
primary_category: "cs.AI"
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
datacite_json_sha256: "6852b638455b7d7f8495506bfd28f2c04ccd7b136060677a13341329e68690da"
arxiv_abs_html_sha256: "e4898ae98ba280d40dce3f7028dada69cb346e3f0a35c04e781b40c390144ac1"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# From Local Scores to Local Laws: Limits and Guarantees of Temporal Locality in Video Diffusion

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

- `Digest: December 10`; ledger line 197; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **From Local Scores to Local Laws: Limits and Guarantees of Temporal Locality in Video Diffusion** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Su et al. prove via an exact Gaussian VP counterexample that zero observed-coordinate score residual yields positive output-marginal TV from hidden-coordinate feedback, then prove continuous-time and Gaussian-innovation Euler buffered bounds (truncating at hop distance q >= N for N steps) with no explicit clip-length factor L when constants are uniform, and an end-to-end length-uniform worst-window rate scaling as sqrt(m_w d_f)(a_1^2 + rho^R + T^-1) for m_w = 2w + 1 (vs. sqrt(L d_f) full-joint) for banded-precision Gaussian AR videos. In Appendix B nonlinear mixture-of-AR oracle checks (3 seeds, [0.02, 1]), 1,024-draw quadrature shows structural tail error dropping by a factor of 55 from r = 0 to 16 and total learned score error falling by a factor of 6.2 to a minimum at r = 4 before approximation error rises, while 64-step Euler chains under 0.25 exterior forcing show observed-window paired RMS displacement falling from .191 at b = 0 to 2.22 x 10^-6 at b = 12 for both L = 64 and L = 96. ([full text](https://arxiv.org/pdf/2612.14941v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Matters for long-video diffusion architectures and training objectives because it proves that zero local denoising error alone does not guarantee accurate local output marginals, isolating the missing buffered-propagation and training-to-rollout density-ratio controls needed to prevent hidden-frame error feedback from growing with clip length L. Sharp boundaries: this is a purely theoretical analysis with no real-video experiments or verification on pretrained video generators, the end-to-end length-uniform Euler rate holds only for an oracle symmetrically precision-truncated banded Gaussian AR class (not learned non-Gaussian models), fixed-window TV excludes clip-wide semantics and spatial dimension remains inside frame-block constants, and Appendix B's 3-seed nonlinear oracle checks stop at diffusion time 0.02 and measure paired RMS sensitivity (with b = 16 near float32 floor and single-buffer Euler steps not numerically converged) rather than TV at q_0. ([full text](https://arxiv.org/pdf/2612.14941v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Zero observed-coordinate score residual at all times and states does not prevent positive output-marginal TV in VP reverse diffusion. — Observed residual = 0 everywhere; output TV > 0 (p. 1): "First, an exact Gaussian VP counterexample has zero score residual on an observed coordinate at every time and state, yet a hidden-coordinate perturbation changes its output marginal."
- Row-hybrid coalescing control bounds observed-path TV by buffered interior residual energy plus Poisson-damped exterior energy, truncating at the finite Euler step cone. — Cutoff at q >= N steps; no explicit L factor under uniformity (p. 1): "A row-hybrid and coalescing-control argument bounds observed-path TV by residual energy inside a buffer plus a Poisson-tail propagation factor multiplying controlled exterior energy; the Euler factor truncates at its finite step cone."
- Nonlinear mixture-of-AR oracle checks expose the structural-tail versus approximation-error tradeoff across truncation radii. — T_r: .13277 (r=0) -> .00240 (r=16); G_r min: .02164 (r=4) (p. 26): "The structural tail falls by a factor of 55 from radius zero to 16. The learned total error falls by a factor of 6.2 from radius zero to its minimum at radius four and then rises as approximation error dominates."
- Coupled exterior forcing (0.25) produces buffer-decaying observed-window RMS displacement nearly identical at L = 64 and L = 96. — L=64: 1.911e-1 -> 2.219e-6; L=96: 1.908e-1 -> 2.224e-6 (b=0 to b=12) (p. 26): "The RMS displacement falls from .191 to 2.22 × 10−6 by b = 12, nearly five orders, and the length-64 and length-96 curves nearly coincide."

- Boundary (search pipeline): Pages 8-25 (proofs and Gaussian exact-calculation details) are omitted in the provided excerpt; general local-TV bounds remain conditional on unverified uniform finite-range influence, exterior energy control, and rollout-to-training density-ratio bounds (Lambda_p); and no empirical test is performed on any learned multi-frame video diffusion model.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14941v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14941
- Versioned PDF: https://arxiv.org/pdf/2612.14941v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14941 (captured bytes SHA-256 `6852b638455b7d7f8495506bfd28f2c04ccd7b136060677a13341329e68690da`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14941.html` (SHA-256 `e4898ae98ba280d40dce3f7028dada69cb346e3f0a35c04e781b40c390144ac1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 197

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
