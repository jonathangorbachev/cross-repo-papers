---
type: paper
provenance: external-literature
paper_id: PPR-DOI-601277B36EDDE1D2
title: "Parametric Resonance in Primal-Dual Learning for Slowly Non-Stationary Constrained MDPs"
authors: ["Maxime Baelde"]
year: 2026
doi: "10.48550/arxiv.2610.23788"
doi_type: arxiv-repository-doi
arxiv: "2610.23788v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.23788"
latest_url: "https://arxiv.org/abs/2610.23788"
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
categories: ["stat.ML", "cs.LG", "eess.SY", "math.OC"]
primary_category: "stat.ML"
arxiv_comment: "33 pages, 3 figures. Code: https://github.com/mbaelde/dualdynamics-code"
sweep_id: sweep-20261211-saferl
sweep_track: "Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "6af4198fb18a3fc82283679cc1493898695df53181a4d8cacef21f691a6eaefb"
arxiv_abs_html_sha256: "43be0557c183d893773fa06f18a2461a2fc8fcd35d6050bf754ba54e4928d1bb"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Parametric Resonance in Primal-Dual Learning for Slowly Non-Stationary Constrained MDPs

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2610.23788v1` (published 2026-10-16, updated 2026-10-16; live abs label `v1`; primary category `stat.ML`).
- **Sweep track:** Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism (2026 preprint).
- **arXiv comment:** 33 pages, 3 figures. Code: https://github.com/mbaelde/dualdynamics-code
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Primal-dual methods for constrained Markov decision processes are analyzed under a two-timescale assumption, with non-stationarity entering through two channels. In the additive channel, where the constraint level oscillates, the dual oscillation saturates at a floor set by the moving optimum and is amplified linearly by the timescale ratio. In the parametric channel, where the constraint sensitivity oscillates, a coherent modulation carries no resonant forcing at any depth: the dual update's stiffness modulation cancels the primal update's damping modulation. Instability instead comes from a mismatch between the constraint estimate used by the primal update and the measurement used by the dual update, producing a parametric resonance at twice the pair's natural frequency. The tolerated mismatch grows with the square root of the forcing bandwidth and collapses with the square root of the dual-to-primal step-size ratio. These results hold on the tangent linear-quadratic reduction around an active saddle, for one constraint and for $K$ constraints under a common modulation and an isotropy condition. Driving both updates from the same estimate removes the resonant forcing but introduces a stationary offset equal to the estimator's bias. In a Lagrangian soft actor-critic agent, the multiplier locks onto the sub-harmonic at the timescale ratios its identified linear loop predicts and a coherent cost critic suppresses the lock-in, while a proportional (PID) term, predicted to leave the lock-in in place, suppresses most of it through the projection of the multiplier.

## Triage summary (abstract-level; NOT full-text audited)

- Parametric resonance analysis of two-timescale primal-dual learning in slowly non-stationary CMDPs.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
