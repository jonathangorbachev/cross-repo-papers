---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F451C1FD1F031BCB
title: "Safe Meta-Reinforcement Learning via Information Space Reachability"
authors: ["Zeyang Li", "Sunbochen Tang", "Navid Azizan"]
year: 2026
doi: "10.48550/arxiv.2609.15915"
doi_type: arxiv-repository-doi
arxiv: "2609.15915v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.15915"
latest_url: "https://arxiv.org/abs/2609.15915"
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
categories: ["cs.LG", "eess.SY"]
primary_category: "cs.LG"
sweep_id: sweep-20261211-saferl
sweep_track: "Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "e819765d93bd4dbaa82d4338828f96ba04c7acbbc81e2df73d6441bb550bdc9a"
arxiv_abs_html_sha256: "aa863f041c94aff65f98013620b21d896c81f5168fc6ee7eb1e7410ccde11b47"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Safe Meta-Reinforcement Learning via Information Space Reachability

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2609.15915v1` (published 2026-09-14, updated 2026-09-14; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Track F (2026): Safe In-Context RL, Meta-RL & Constraint Inference (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Meta-reinforcement learning (meta-RL) enables agents to adapt to unseen tasks with limited experience. Despite its promise, the application of meta-RL in real-world tasks is hindered by safety requirements, which have been underexplored in prior work. In this paper, we propose a safe meta-RL framework that explicitly accounts for safety during adaptation. Our key insight is to reason about safety in the information space, which captures both the physical state and the agent's belief over the underlying task. Within this space, we introduce a safety value function that measures the probability of the agent avoiding unsafe regions indefinitely. We show that this function satisfies a self-consistency condition and a Bellman equation, which make it learnable via meta-RL. Based on this formulation, we develop a safe meta-RL algorithm that learns the safety value function and leverages it for safety filtering and constrained policy optimization. Experiments on meta-RL benchmarks demonstrate the effectiveness of the proposed method.

## Triage summary (abstract-level; NOT full-text audited)

- Safe Meta-RL via information-space reachability jointly reasoning over physical states and task beliefs.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
