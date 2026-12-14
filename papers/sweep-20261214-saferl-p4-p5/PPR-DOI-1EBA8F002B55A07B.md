---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1EBA8F002B55A07B
title: "Learning Adversarial MDPs with Stochastic Hard Constraints"
authors: ["Francesco Emanuele Stradi", "Matteo Castiglioni", "Alberto Marchesi", "Nicola Gatti"]
year: 2024
doi: "10.48550/arxiv.2403.03672"
doi_type: arxiv-repository-doi
arxiv: "2403.03672v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2403.03672"
latest_url: "https://arxiv.org/abs/2403.03672"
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
sweep_id: sweep-20261214-saferl-p4-p5
sweep_cluster: "P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts"
short_label: "Adversarial MDPs with Stochastic Hard Constraints"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b200a6d0149ca84039245767dabe4edca99b66aacc9fb4cba610edc7287a1beb"
datacite_json_sha256: "cd7dfdae836111ae2a64cee1969cd9b6f04b1c9b1e618bb40747d324115e3a0f"
arxiv_abs_html_sha256: "2217801bdd785a8b63257b1d6e57f2db2e85a8eed924e1a998585af6a4687093"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-saferl-p4-p5
tags: [paper, external-literature, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, saferl-p5-nonstationary, metadata-only]
---

# Learning Adversarial MDPs with Stochastic Hard Constraints

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2403.03672v3` (published 2024-03-06, updated 2025-02-07; live abs label `v3`; primary category `cs.LG`).
- **Sweep track:** P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts (`Adversarial MDPs with Stochastic Hard Constraints`).
- **Target survey open problem:** closes Section 6 gaps in [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2505.17342v2)]] (P4 Competitive SafeMARL / Constrained Markov Games and P5 Continual & Non-Stationary SafeRL / Dynamic SafeMARL).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We study online learning in constrained Markov decision processes (CMDPs) with adversarial losses and stochastic hard constraints, under bandit feedback. We consider three scenarios. In the first one, we address general CMDPs, where we design an algorithm attaining sublinear regret and cumulative positive constraints violation. In the second scenario, under the mild assumption that a policy strictly satisfying the constraints exists and is known to the learner, we design an algorithm that achieves sublinear regret while ensuring that constraints are satisfied at every episode with high probability. In the last scenario, we only assume the existence of a strictly feasible policy, which is not known to the learner, and we design an algorithm attaining sublinear regret and constant cumulative positive constraints violation. Finally, we show that in the last two scenarios, a dependence on the Slater's parameter is unavoidable. To the best of our knowledge, our work is the first to study CMDPs involving both adversarial losses and hard constraints. Thus, our algorithms can deal with general non-stationary environments subject to requirements much stricter than those manageable with existing ones, enabling their adoption in a much wider range of applications.

## Triage summary (abstract-level; NOT full-text audited)

- Bandit-feedback online learning algorithms for CMDPs with adversarial losses and stochastic hard constraints achieving sublinear regret and violation.
- **Collection index:** [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL P4 & P5 Targeted Sweep (2023–2026)]]
- **Sweep synthesis:** [[SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214]]
