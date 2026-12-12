---
type: paper
provenance: external-literature
paper_id: PPR-DOI-860961FEFD5E295D
title: "Safe Multi-Objective Reinforcement Learning: Zero Constraint Violation and Primal-Averaging Convergence"
authors: ["Chenxi Li", "Yao Shu", "Siyang Gao", "Shuang Qiu", "Guangxin Jiang"]
year: 2026
doi: "10.48550/arxiv.2610.39409"
doi_type: arxiv-repository-doi
arxiv: "2610.39409v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.39409"
latest_url: "https://arxiv.org/abs/2610.39409"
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
categories: ["cs.LG", "cs.AI", "math.OC", "stat.ML"]
primary_category: "cs.LG"
sweep_id: sweep-20261211-saferl
sweep_track: "Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "bccfe56e0ae7e56a7922ba79dea463ad5a102f8d105533a0f9e645ecd1bbe6ac"
arxiv_abs_html_sha256: "8c406295f65a82e9b6ac304194a632d3b675f6861c4f9491a7e6fd13eee61d84"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe Multi-Objective Reinforcement Learning: Zero Constraint Violation and Primal-Averaging Convergence

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2610.39409v1` (published 2026-10-29, updated 2026-10-29; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Many applications of multi-objective reinforcement learning (MORL) require policies that balance conflicting objectives while satisfying safety constraints. We study safe MORL with zero constraint violation throughout learning, covering both cumulative and stepwise constraints. A key challenge is to explore sufficiently under unknown dynamics and constraint costs without violating the constraints. For a given preference over objectives, we develop an algorithm to learn a safe Pareto optimal policy by combining optimistic reward estimates with pessimistic cost bounds. With high probability, every policy executed over $T$ episodes incurs zero constraint violation. The algorithm returns a safe Markov policy induced by the averaged occupancy measure and achieves an $\widetilde{O}(1/\sqrt{T})$ suboptimality gap under smooth Tchebycheff scalarization. We further develop a preference-free algorithm that first explores safely without a prespecified preference and then computes a safe policy for any given preference without further interaction. Over $T$ exploration episodes and $K$ planning iterations, it retains the same safety guarantee and achieves an $\widetilde{O}(1/\sqrt{T}+1/\sqrt{K})$ suboptimality gap. Both algorithms require knowledge of a policy that strictly satisfies the constraints and its costs. We then relax these requirements, incurring at most constant cumulative violation. To our knowledge, we provide the first sample-efficient MORL algorithms that guarantee safety for every executed policy.

## Triage summary (abstract-level; NOT full-text audited)

- Safe Multi-Objective RL guaranteeing zero constraint violation for cumulative and stepwise constraints.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
