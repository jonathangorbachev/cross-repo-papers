---
type: paper
provenance: external-literature
paper_id: PPR-DOI-09F52A37ECBF1095
title: "Energy-Constrained 3D UAV Trajectory Optimization over Multi-Access Channels via Penalty Barrier Hybrid Action Deep RL"
authors: ["Gülfem Akpınar", "Elif Tuğçe Ceran", "Melda Yuksel"]
year: 2026
doi: "10.48550/arxiv.2612.25228"
doi_type: arxiv-repository-doi
arxiv: "2612.25228v1"
arxiv_id: "2612.25228"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25228"
latest_url: "https://arxiv.org/abs/2612.25228"
github_repo: null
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
categories: ["eess.SY", "cs.IT", "cs.LG"]
primary_category: "eess.SY"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "CMDP-Penalty-Barrier"
digest_listing_type: "cross"
digest_priority: P3
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, saferl, full-text-triage-in-memory]
---

# Energy-Constrained 3D UAV Trajectory Optimization over Multi-Access Channels via Penalty Barrier Hybrid Action Deep RL

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25228v1`, published `2026-10-19T13:46:31Z`, updated `2026-10-19T13:46:31Z`).
- Primary category: `eess.SY` | Categories: `eess.SY, cs.IT, cs.LG`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `CMDP-Penalty-Barrier` | **Priority:** `P3` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Formulates energy-constrained 3D UAV IoT data collection over two-user Gaussian multiple-access channels (MAC) as an episodic CMDP minimizing sum Age of Information (AoI) Lambda(pi) subject to a 3D multi-rotor propulsion/hovering battery constraint E_total(T_{N+1}) <= Gamma and return-to-depot condition, proposing PBHPO (Algorithm 1) by combining Hybrid PPO (separate discrete visiting-order and continuous 3D hovering-location actor heads), Permeable Penalty Barrier-based Policy Optimization (softplus penalty loss L_C = softplus(phi^{pi'}_{C_n}, omega) with omega = 100, dual reward/cost critics, GAE gamma = 0.95, loss weights lambda_1 = 0.5, lambda_2 = 0.01, lambda_3 = 0.001), and constrained two-sensor k-means clustering. In a custom OpenAI Gym 3D simulation (X = 2000 m, B = 200 kHz, W = 20 N, V_parallel = 15 m/s, V_perp_a = 6 m/s, V_perp_d = 3 m/s, packet lengths tau in {16, 32, 48, 64} kbits; offline training converges in approximately 2000 episodes or about 1 hour on an NVIDIA RTX 4090 GPU with fewer than 2x10^5 FLOPs and approximately 0.1 ms one-shot inference), PBHPO improves sum AoI and energy consumption over non-RL DP/optimization benchmarks (Single-User DP, MAC-Optimal, Path-Length-Optimal, time-sharing variants, and 2D line-segment Exhaustive Search), with k-means recovering optimal pairings from suboptimal initial groupings and 3D motion outperforming 2D. In a hybrid-action ablation at tau = 32 kbits and tight energy constraint Gamma = 55 kJ (within the 55 kJ to 77.5 kJ range), PBHPO attains approximately 438 s sum AoI vs. 560 s for continuous-action discretization (div = 4000) and 584 s for discrete-action continuous relaxation (21.8% and 25.0% reductions, respectively), and preserves a similar feasible region and AoI saturation plateau when retrained without prior sensor-location observations.
- **Relevance & boundary:** Provides a concrete applied CMDP demonstration integrating dual-critic softplus penalty-barrier PPO (P2BPO) with hybrid discrete–continuous action spaces for energy-constrained aerial data collection. Explicit boundaries and limitations: purely empirical single-domain simulation study with no theoretical convergence or constraint-satisfaction guarantees and no empirical comparison against any other SafeRL/CMDP methods (such as Lagrangian or trust-region constrained RL); reports no random-seed count, variance/confidence intervals, or constraint-violation rates across trials; and assumes a single UAV, idealized capacity-achieving two-user Gaussian MAC links without fading or obstacles, uniform packet lengths tau_{i,j} = tau, and open-loop one-shot trajectory execution without online replanning.

### Verbatim anchors (checked against extracted PDF text)

> "At Γ = 55 kJ, PBHPO achieves approximately 438 s AoI, versus 560 s and 584 s for the discretization- and continuous-relaxation-based variants, respectively (21.8% and 25.0% reduction)."

> "The min and max values are 40 kJ and 47.5 kJ for τ = 16 kbits; 55 kJ and 77.5 kJ for τ = 32 kbits; and 65 kJ and 89 kJ for 48 kbits; and 84.5 kJ and 95.5 kJ for 64 kbits."

## Author abstract (official arXiv API)

This paper aims to optimize the trajectory of a UAV for timely data collection from sensor groups randomly scattered across a designated area. The UAV collects data from each sensor group over a multiple access channel (MAC). It starts from and returns to the data center, navigating in three-dimensional (3D) space. The goal is to minimize the age of information (AoI) while accounting for the UAV's energy consumption. To achieve this, the UAV interacts with its environment to efficiently prioritize sensor groups, selecting the optimal sequence of visits and its subsequent locations. The problem is formulated as a constrained Markov decision process (CMDP) that incorporates states, hybrid actions (both discrete and continuous), transition probabilities, and rewards reflecting both utility and energy costs. Given the complexity of the problem and the uncertainty in transition probabilities, the framework employs a deep reinforcement learning (DRL) approach utilizing a penalty-based policy gradient optimization. Specifically, we propose a novel penalty barrier-based hybrid action policy optimization (PBHPO) policy with hybrid action spaces and a penalty-based optimization strategy. This scheme is also enhanced by $k$-means sensor grouping. This work significantly improves the efficiency of UAV-assisted data collection systems by integrating multi-access communication techniques with cutting-edge DRL algorithms, ensuring timely delivery of critical information in IoT applications.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25228
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25228v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25228
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
