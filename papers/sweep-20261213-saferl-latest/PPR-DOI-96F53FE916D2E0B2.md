---
type: paper
provenance: external-literature
paper_id: PPR-DOI-96F53FE916D2E0B2
title: "Distributed Natural Policy Gradient Primal-Dual Methods for Constrained Multi-Agent Reinforcement Learning"
authors: ["Chenhua Fan", "Xuanyu Cao", "Honghao Wei"]
year: 2026
doi: "10.48550/arxiv.2612.10422"
doi_type: arxiv-repository-doi
arxiv: "2612.10422v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10422"
latest_url: "https://arxiv.org/abs/2612.10422"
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
categories: ["cs.LG", "cs.MA"]
primary_category: "cs.LG"
arxiv_comment: "Submitted to IEEE Transactions on Networking"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Safe Multi-Agent RL (SafeMARL)"
reported_venue: "Dec 2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "0e0fb6a09c8f0196b384a3bc4e9cdd124fd958c8efb9ca4b4f200cf80c44d0d3"
arxiv_abs_html_sha256: "44ee94760fd749d080f8a0a4fa26583f09eeee247095877c5e4e3b1996275036"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# Distributed Natural Policy Gradient Primal-Dual Methods for Constrained Multi-Agent Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.10422v1` (published 2026-12-07, updated 2026-12-07; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Safe Multi-Agent RL (SafeMARL) (Dec 2026 preprint).
- **arXiv comment:** Submitted to IEEE Transactions on Networking
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Multi-agent systems arise in many real-world applications, including connected vehicles, robot teams, and wireless networks. Distributed reinforcement learning enables agents in these systems to learn coordinated policies using local observations and communication with their neighbors. In many applications, however, agents must also satisfy safety or resource constraints defined at the system level. Enforcing such constraints is challenging because no agent can evaluate the global cost from its local observations alone. Existing natural policy gradient primal-dual methods provide convergence guarantees for single-agent constrained Markov decision processes, whereas existing decentralized learning methods primarily address unconstrained objectives or agent-specific constraints. In this paper, we develop a distributed natural policy gradient primal-dual method for learning decentralized policies under a global cost constraint. Each agent updates its policy using the conditional advantages of the reward and constraint components affected by its actions and coordinates a Lagrange multiplier with its neighbors, without exchanging policy parameters or using gradient tracking. We further introduce an efficient event-triggered communication mechanism to reduce multiplier broadcasts. Under tabular softmax policies, self-local costs, and strict feasibility of a product policy, we establish $O(M^{-1/5})$ bounds for both the average squared primal Lagrangian stationarity residual and the constraint violation of the output mixture policy. Here, $M$ counts all rollouts under the specified conditional sampling oracle with a fixed batch size, excluding the cost of acquiring conditional initial states. Experiments on a cognitive-radio network illustrate the learning performance and communication savings of the proposed approach.

## Triage summary (abstract-level; NOT full-text audited)

- Distributed natural policy gradient primal-dual methods for networked constrained MARL.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
