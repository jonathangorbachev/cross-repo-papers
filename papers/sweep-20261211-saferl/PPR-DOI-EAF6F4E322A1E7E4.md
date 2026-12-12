---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EAF6F4E322A1E7E4
title: "Safe on Average, Unsafe in the Tail: When Is the Episodic-Cost Tail Controllable?"
authors: ["Samuel Tetteh", "Cody Fleming"]
year: 2026
doi: "10.48550/arxiv.2610.09508"
doi_type: arxiv-repository-doi
arxiv: "2610.09508v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09508"
latest_url: "https://arxiv.org/abs/2610.09508"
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
sweep_id: sweep-20261211-saferl
sweep_track: "Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "565414151fc7ff8e69c7aaddbeddf345b8d8ea35824e14f08cee83257d65c8a6"
arxiv_abs_html_sha256: "880dd9ec8c246975d65efde342d77737e0efc25d9c163a63e03f1466c37af7a9"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe on Average, Unsafe in the Tail: When Is the Episodic-Cost Tail Controllable?

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2610.09508v1` (published 2026-10-07, updated 2026-10-07; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe reinforcement learning seeks policies that maximize return while satisfying constraints on cumulative cost. Most methods impose these constraints on expected episodic cost. Consequently, standard evaluations report mean episodic cost without characterizing how cost is distributed across episodes. A policy that satisfies the mean-cost criterion may therefore remain unsafe in its worst episodes. Mean-cost reporting neither identifies this tail violation nor shows whether it can be brought within budget while preserving return. In this work, we measure the episodic-cost tail using $\mathrm{CVaR}_{0.1}$, the average cost of the worst $10\%$ of episodes. We classify a policy as tail-safe when $\mathrm{CVaR}_{0.1}$ is within the safety budget. This allows us first to identify policies that are safe on average but unsafe in the tail and then to study whether their tail violations can be controlled while preserving return. To identify tail-unsafe policies, we evaluate five standard algorithms on three Safety-Gymnasium navigation tasks. We then examine four constraint families on dense-hazard navigation and assess tail control across four navigation and four locomotion tasks.

## Triage summary (abstract-level; NOT full-text audited)

- Characterizing when mean-safe CMDP policies hide heavy episodic-cost tails and when tails are controllable.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
