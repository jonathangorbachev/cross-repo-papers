---
type: paper
provenance: external-literature
paper_id: PPR-DOI-732A957BC80B8DE4
title: "Decentralized Safe Multi-Agent Reinforcement Learning via Predictive Shielding"
authors: ["Yacine El Yamani", "Hanna Krasowski", "Elena Vanneaux"]
year: 2026
doi: "10.48550/arxiv.2609.07618"
doi_type: arxiv-repository-doi
arxiv: "2609.07618v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.07618"
latest_url: "https://arxiv.org/abs/2609.07618"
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
categories: ["eess.SY", "cs.AI", "cs.MA", "cs.RO"]
primary_category: "eess.SY"
sweep_id: sweep-20261211-saferl
sweep_track: "Track D (2026): Safe Multi-Agent RL (SafeMARL)"
reported_venue: "2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7cfdd38b1450d1e48092aeb0f18a52c76e6acb3ced328dcb6532f153758746de"
datacite_json_sha256: "d7e7372b0a3314e33d68fdcc7af3944caeecf0f4c0f685b0942e9aa7e22e75d8"
arxiv_abs_html_sha256: "ebd3fd9d79e44da66353a73bb780d09e9d329c830234c32785755b8b1675a687"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Decentralized Safe Multi-Agent Reinforcement Learning via Predictive Shielding

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2609.07618v1` (published 2026-09-07, updated 2026-09-07; live abs label `v1`; primary category `eess.SY`).
- **Sweep track:** Track D (2026): Safe Multi-Agent RL (SafeMARL) (2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Environments are increasingly populated by multiple robots performing independent tasks with limited prior knowledge of each other. Deploying such multi-agent systems presents significant challenges. Specifically, shifts in deployment states compared to training data can lead to poor policy performance and compromised safety. While safety shields exist to mitigate these risks, they are typically reactive, which degrades performance near unseen obstacles,and centralized, limiting their scalability. To address this, we propose a decentralized framework that integrates predictive shielding with model-based finite horizon Q-learning. This approach allows agents to safely adapt their pre-trained policies during deployment. Furthermore, to mitigate livelocks in symmetric scenarios, we introduce a communication- free protocol for conflict resolution

## Triage summary (abstract-level; NOT full-text audited)

- Decentralized SafeMARL via predictive shielding under deployment shift.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
