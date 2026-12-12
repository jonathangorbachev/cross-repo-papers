---
type: paper
provenance: external-literature
paper_id: PPR-DOI-189CA6A214FCE3D3
title: "Global Convergence for Average Reward Constrained MDPs with Primal-Dual Actor Critic Algorithm"
authors: ["Yang Xu", "Swetha Ganesh", "Washim Uddin Mondal", "Qinbo Bai", "Vaneet Aggarwal"]
year: 2025
doi: "10.48550/arxiv.2505.15138"
doi_type: arxiv-repository-doi
arxiv: "2505.15138v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2505.15138"
latest_url: "https://arxiv.org/abs/2505.15138"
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
arxiv_comment: "NeurIPS 2025"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF"
reported_venue: "NeurIPS 2025"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "ceee6324f55de2b36d4b9d54c26309addc65ab49c320cf2efe0ebcd9e22d531c"
arxiv_abs_html_sha256: "78dde61d3bd20ba82b414b353339a17b8f2850059279c4e7b108c95f99bccd38"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Global Convergence for Average Reward Constrained MDPs with Primal-Dual Actor Critic Algorithm

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2505.15138v2` (published 2025-05-21, updated 2025-12-09; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Foundations (2017–2025): Benchmarks, World Models, Offline, MARL & Safe-RLHF (NeurIPS 2025).
- **arXiv comment:** NeurIPS 2025
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This paper investigates infinite-horizon average reward Constrained Markov Decision Processes (CMDPs) with general parametrization. We propose a Primal-Dual Natural Actor-Critic algorithm that adeptly manages constraints while ensuring a high convergence rate. In particular, our algorithm achieves global convergence and constraint violation rates of $\tilde{\mathcal{O}}(1/\sqrt{T})$ over a horizon of length $T$ when the mixing time, $τ_{\mathrm{mix}}$, is known to the learner. In absence of knowledge of $τ_{\mathrm{mix}}$, the achievable rates change to $\tilde{\mathcal{O}}(1/T^{0.5-ε})$ provided that $T \geq \tilde{\mathcal{O}}\left(τ_{\mathrm{mix}}^{2/ε}\right)$. Our results match the theoretical lower bound for Markov Decision Processes and establish a new benchmark in the theoretical exploration of average reward CMDPs.

## Triage summary (abstract-level; NOT full-text audited)

- Global convergence for average-reward CMDPs with primal-dual actor-critic algorithms.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
