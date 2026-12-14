---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC9E6252C4E731EA
title: "Stein-Bregman Transport: A Unified Theory of Diffusion, Inductive Moment Matching and Drifting"
authors: ["Rui Wang"]
year: 2026
doi: "10.48550/arxiv.2612.18959"
doi_type: arxiv-repository-doi
arxiv: "2612.18959v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18959"
latest_url: "https://arxiv.org/abs/2612.18959"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-14
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "d3ffbfe9f7f35bfd790293acd9f8bf887e7f0980717c2bc4d419fc9038ef3ba1"
arxiv_abs_html_sha256: "1089166d9c1505fe20ac5f896bdc433049354c182fcf3ab827e268246cae55f0"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Stein-Bregman Transport: A Unified Theory of Diffusion, Inductive Moment Matching and Drifting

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

- `Digest: December 14`; ledger line 169; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Stein-Bregman Transport: A Unified Theory of Diffusion, Inductive Moment Matching and Drifting** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Wang unifies diffusion, flow/consistency maps, IMM (α = 0), and drifting (α = 1) into a Stein–Bregman transport family, proving at the covariance-matched Gaussian state that raw-sample evaluation folds an order-k* mismatch into a degree ≤ 1 hidden-direction field (plus a radial part for α < 1) with a d^(−⌊k*/2⌋) local-SNR barrier (attained at σ ≍ d^(1/4)), while noise injection yields exact Wasserstein gradient flows for all α ∈ [0, 1] (in a 1-D check, plain drifting dissipates at −2.635 vs. −4.268 predicted by −E_{Q_0}\|V_1\|^2). Across matched benchmarks, restart sampling beats naive chaining by 3.1× FID and 21× KID on 16 × 16 digits with identical WBS weights, and across four CIFAR-10 campaigns (44 runs) two four-seed α = 1/2 confirmations cut FID by 25–30% and expand recall by 3.3–3.5× vs. legacy drifting, a matched four-seed α-control lowering α from 1 to 1/2 trades precision (−12.0%, 4/4 seeds) for recall (+9.3%, 4/4 seeds), and the calibrated α = 1 recipe reaches one-step FID 18.34 (compared with 28.9 for legacy drifting in a separate campaign). ([full text](https://arxiv.org/pdf/2612.18959v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Provides a unifying theory linking diffusion, MMD moment matching, and one-step drifting—explaining why raw-sample fields detect hidden moments, why aligned encoders can collapse mismatch order, and why restart sampling stabilizes few-step transport. However, hidden-structure barriers are proved only at the covariance-matched Gaussian state without analyzing end-to-end nonlinear training dynamics or Deng et al.'s column normalization, the α = 1 CIFAR-10 FID 18.34 vs. 28.9 comparison spans separate campaigns, and the inspected excerpt omits text after p. 12 (Sections 5–9 and most appendices, leaving only a partial proof of Theorem 6.11). ([full text](https://arxiv.org/pdf/2612.18959v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Calibrated feature-space update at α = 1 improves CIFAR-10 one-step FID over legacy drifting in a separate campaign and shows a precision–recall trade-off when lowered to α = 0.5 — FID 18.3 (α=1) vs. 28.9 (legacy drifting, separate campaign) (p. 1): "On CIFAR-10, the calibrated feature-space update reaches one-step FID 18.3 at α = 1, compared with 28.9 for legacy drifting in a separate campaign; a matched control shows a precision–recall trade-off when the exponent is lowered to α = 0.5."
- Restart sampling substantially improves generation metrics over naive chaining on identical WBS weights on 16 × 16 digits — 3.1× FID and 21× KID advantage (p. 3): "confirming a 3.1× FID and 21× KID advantage for restart over naive chaining on identical WBS weights"
- Detailed CIFAR-10 one-step metrics for the calibrated α = 1 recipe in a separate campaign from legacy drifting — FID 18.34, KID 8.70 × 10^-3, P 0.526, R 0.433 (p. 3): "At α = 1, this recipe reaches FID 18.34, Inception KID 8.70 × 10−3 , precision 0.526, and recall 0.433 in a separate campaign from legacy drifting"
- 1-D numerical test shows plain drifting dissipation differs from the naive raw-field Wasserstein gradient-flow prediction — −2.635 vs. −4.268 (p. 12): "In a one-dimensional example, the dissipation rate of plain drifting is −2.635, while the rate −EQ0 |V1 |2 that a gradient-flow reading would predict is −4.268 (Appendix F)."

- Boundary (search pipeline): Pages 13–56 (Sections 5–9) are omitted in the provided text excerpt, preventing direct inspection of full network architectures, hyperparameter tables, and per-seed CIFAR-10 distributions; additionally, the CIFAR-10 FID 18.34 vs. 28.9 legacy drifting comparison is explicitly across separate campaigns rather than a single matched run.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18959v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18959
- Versioned PDF: https://arxiv.org/pdf/2612.18959v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18959 (captured bytes SHA-256 `d3ffbfe9f7f35bfd790293acd9f8bf887e7f0980717c2bc4d419fc9038ef3ba1`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18959.html` (SHA-256 `1089166d9c1505fe20ac5f896bdc433049354c182fcf3ab827e268246cae55f0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 169

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
