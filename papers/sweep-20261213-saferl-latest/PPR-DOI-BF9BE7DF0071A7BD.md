---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BF9BE7DF0071A7BD
title: "Predictive Dual Ascent for Safe Reinforcement Learning"
authors: ["Ayoub Belouadah", "Sylvain Kubler", "Yves Le Traon"]
year: 2026
doi: "10.48550/arxiv.2612.17100"
doi_type: arxiv-repository-doi
arxiv: "2612.17100v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17100"
latest_url: "https://arxiv.org/abs/2612.17100"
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
arxiv_comment: "Accepted for publication at the Association for the Advancement of Artificial Intelligence (AAAI) 2027"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Primal-Dual / CMDP Optimization"
reported_venue: "AAAI 2027 (Dec 2026)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "42391aaec7412bde5a871798771b0358c6a3c436cfe7d71a9648a3c7a0d15e42"
arxiv_abs_html_sha256: "eed3e456c5c0782bad229336a3cf6da269accbe5e767948656c70d445c3a8a84"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# Predictive Dual Ascent for Safe Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.17100v1` (published 2026-12-10, updated 2026-12-10; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Primal-Dual / CMDP Optimization (AAAI 2027 (Dec 2026)).
- **arXiv comment:** Accepted for publication at the Association for the Advancement of Artificial Intelligence (AAAI) 2027
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Primal-dual methods are widely used for safe reinforcement learning (RL), but their reactive multiplier updates respond to constraint violations only after they occur, producing oscillatory dynamics and poor safety-reward trade-offs. In this paper, we revisit primal-dual safe RL through the lens of Variational Inequalities (VI) and trace this behavior to a structural degeneracy, where the symmetric part of the primal-dual operator's Jacobian has a vanishing multiplier block, so the dual direction receives no direct curvature. To address this, we propose Predictive Dual Ascent (PDA), a lower-triangular preconditioning that injects curvature into the multiplier direction while provably preserving the solution set of the constrained problem and, under local conditions, yielding a locally stable update. Its coefficient is set by the primal step size rather than tuned, and it admits a predictive interpretation in which the multiplier ascends on a first-order estimate of the post-update constraint value, anticipating the policy step's effect on future feasibility rather than reacting only to current violations. Experiments on 8 Safety Gymnasium benchmarks show that PDA achieves the highest feasible return on 6 tasks, reduces cumulative cost regret by 34.3% on average relative to the Lagrangian baselines, and lowers average next constraint value prediction error by 13.4%.

## Triage summary (abstract-level; NOT full-text audited)

- Predictive dual ascent replacing reactive multiplier updates to damp primal-dual oscillations and prevent overshoot.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
