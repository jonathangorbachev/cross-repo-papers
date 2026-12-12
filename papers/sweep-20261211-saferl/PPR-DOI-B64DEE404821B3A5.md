---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B64DEE404821B3A5
title: "Safe Reinforcement Learning using Action Projection: Safeguard the Policy or the Environment?"
authors: ["Hannah Markgraf", "Shambhuraj Sawant", "Hanna Krasowski", "Lukas Schäfer", "Sebastien Gros", "Matthias Althoff"]
year: 2025
doi: "10.48550/arxiv.2509.12833"
doi_type: arxiv-repository-doi
arxiv: "2509.12833v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2509.12833"
latest_url: "https://arxiv.org/abs/2509.12833"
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
sweep_id: sweep-20261211-saferl
sweep_track: "Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models"
reported_venue: "TMLR / OpenReview 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "85f0f33a9088dc9a2ce843bff36e74621f0e7ff7a3f6ffdc12d15a4c30ad816a"
arxiv_abs_html_sha256: "e940180bd4e98e15b839a5263db0e6d4a05db1fae3f41026027ff22c5c27d7cd"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe Reinforcement Learning using Action Projection: Safeguard the Policy or the Environment?

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2509.12833v2` (published 2025-09-16, updated 2026-04-16; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Track C (2026): CBFs, HJ Reachability, Shielding, Diffusion & World Models (TMLR / OpenReview 2026).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Projection-based safety filters, which modify unsafe actions by mapping them to the closest safe alternative, are widely used to enforce safety constraints in reinforcement learning (RL). Two integration strategies are commonly considered: Safe environment RL (SE-RL), where the safeguard is treated as part of the environment, and safe policy RL (SP-RL), where it is embedded within the policy through differentiable optimization layers. Despite their practical relevance in safety-critical settings, a formal understanding of their differences is lacking. In this work, we present a theoretical comparison of SE-RL and SP-RL. We identify a key distinction in how each approach is affected by action aliasing, a phenomenon in which multiple unsafe actions are projected to the same safe action, causing information loss in the policy gradients. In SE-RL, this effect is implicitly approximated by the critic, while in SP-RL, it manifests directly as rank-deficient Jacobians during backpropagation through the safeguard. Our contributions are threefold: (i) a unified formalization of SE-RL and SP-RL in the context of actor-critic algorithms, (ii) a theoretical analysis of their respective policy gradient estimates, highlighting the role of action aliasing, and (iii) a comparative study of mitigation strategies, including a novel penalty-based improvement for SP-RL that aligns with established SE-RL practices. Empirical results support our theoretical predictions, showing that action aliasing is more detrimental for SP-RL than for SE-RL. However, with appropriate improvement strategies, SP-RL can match or outperform improved SE-RL across a range of environments. These findings provide actionable insights for choosing and refining projection-based safe RL methods based on task characteristics.

## Triage summary (abstract-level; NOT full-text audited)

- URL-only if no arXiv ID resolved; formal comparison of action-projection placement (SE-RL vs SP-RL) analyzing action aliasing and rank-deficient Jacobians on policy gradients.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
