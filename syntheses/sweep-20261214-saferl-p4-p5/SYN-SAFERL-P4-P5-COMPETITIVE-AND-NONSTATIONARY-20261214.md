---
type: synthesis
provenance: first-party-curation
synthesis_id: SYN-SAFERL-P4-P5-COMPETITIVE-AND-NONSTATIONARY-20261214
title: "SafeRL Open Problems P4 & P5 Targeted Sweep: Competitive SafeMARL, Constrained Markov Games, and Non-Stationary / Dynamic-Population Safety (2026-12-14)"
created_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
recall_gate: RECALL_GATE_BLOCKED
positive_evidence_eligible: false
collection_readme: "[[papers/sweep-20261214-saferl-p4-p5/README]]"
coverage_receipt: "generated/sweep-20261214-saferl-p4-p5-coverage.json"
tags: [synthesis, sweep-20261214-saferl-p4-p5, safe-rl, safe-marl, constrained-markov-games, generalized-nash-equilibrium, mean-field-games, non-stationary-cmdp, continual-safe-rl]
---

# SafeRL Open Problems P4 & P5 Targeted Sweep: Competitive SafeMARL & Non-Stationary / Dynamic-Population Safety

> **Verification & scope boundary:** Targeted 2023–2026 arXiv sweep initiated directly from cross-referencing Section 6 Open Problems (P1–P5) of [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (arXiv:2505.17342v2)]] against the vault. Curates **56 official-API-verified arXiv identities** (56 new metadata/abstract notes in `papers/sweep-20261214-saferl-p4-p5/`: 56 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 pre-existing canonical notes reused, 0 duplicated) across 4 focused tracks closing **P4 (40 papers)** and **P5 (16 papers)**. All newly added paper notes are **metadata/abstract-level** (`positive_evidence_eligible: false`). Recall gate: `RECALL_GATE_BLOCKED`.

## Why This Sweep Was Needed (Cross-Reference Gap Closure)

Auditing all five Section 6 open problems of [[PPR-DOI-C560051DB0DE15C8|arXiv:2505.17342v2]] against [[SYN-SAFERL-LANDSCAPE-20261211]] and the rest of the vault showed strong existing coverage for **P1 (Zero-Violation Safe Exploration)**, **P2 (Partial Observability / Belief-Space Safety)**, and **P3 (Decentralized Cooperative SafeMARL)**, but sharp blind spots on **P4 (Competitive SafeMARL / Constrained Markov Games)** and **multi-agent P5 (Continual / Non-Stationary & Dynamic-Population SafeMARL)**. This sweep pulls 14 orthogonal `export.arxiv.org` queries (156 retrieved, 141 not in vault) down to the highest-signal 56 papers directly targeting those exact two gaps.

## Track-by-Track Synthesis (Abstract-Level Evidence Patterns)

### Track P4A — Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria (22 new)
- **Equilibrium foundations beyond cooperative CMDPs:** Moves from team-averaged constraints to strategic coupling constraints via Constrained Markov Games (`2503.10561` Lagrangian CMG, `2306.00212` zero-sum GLPO, `2410.16600` Convex Markov Games), Constrained Markov Potential Games (`2306.07749`, `2402.17885`, `2603.19188`), Constrained Correlated Equilibria (`2507.03502`), and polynomial-time Anytime-Constrained Equilibria (`2410.23637`).
- **Generalized Nash Equilibrium (GNE) seeking with hard safety & deadlines:** Couples GNE theory with control-theoretic guarantees—CBF-safe distributed GNE (`2608.24077`), prescribed-time deadline GNE (`2603.16865`), Rockafellar LGNE stability (`2605.07173`), playerwise-concave coupling existence (`2509.14032`), tube/SLS robust dynamic games (`2607.04213`, `2509.16826`), chance-constrained LQG games (`2503.06776`), and RL convergence to constrained Nash/GNE (`2606.18308` TRIDENT, `2411.15036`).
- **Applied competitive safety & regulation games:** Regenerative commons preservation (`2609.36478`), mixed-traffic AV GNE (`2607.21043`), rule/sportsmanship-constrained racing (`2508.20203`, `2503.03774`), and active voltage control CMGs (`2405.08443`).

### Track P4B — Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL (18 new)
- **Population-scale Constrained Mean-Field Games (CMFGs):** Formalizes many-agent safety where each agent solves a CMDP under population coupling (`2510.11843`), generalized Fritz-John/Lagrangian FBSDEs (`2408.06865`), Grushin dynamics (`2602.12807`), physics-informed neural operators for density-constrained MFGs (`2504.03209` PIONM), and ride-sourcing accessibility guarantees (`2503.24183`).
- **Stackelberg & bi-level SafeMARL:** Resolves agent coupling and strategic hierarchy via CSQ/CS-MADDPG (`2405.18209`), Topology-Conditioned Stackelberg Coordination (`2602.23896` TSC), implicit-critic Stackelberg neural safety synthesis (`2409.13867` MAGICS), and the Intelligent Disobedience Game (`2603.20994`) characterizing strategic safety traps.
- **Adversarial robustness, exploitability & pursuit-evasion:** Bridges SafeRL and Robust RL via two-player zero-sum constrained Markov games (`2309.06835` DRAC), general-sum constrained adversarial RL (`2510.09041`, `2601.01800` CARRL), minimax-optimal robust Markov games (`2412.19873`), inference-time SMARL vulnerability analysis (`2610.27293`), minimally exploitable safety-filtered robot policies (`2609.27312`), pursuit-evasion safety games (`2507.19516`, `2610.22198`), and the MatrixWorld benchmark (`2307.14854`).

### Track P5A — Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts (9 new)
- **Continual Online Safe RL (COSRL):** Anchored by the 2026 COSRL survey (`2601.05152`) alongside proactive context-forecasted constraints (`2609.08080`), adaptive-constraint continual SafeRL (`2605.18842` LILAC+, `2604.19737`), hidden-parameter dynamics adaptive shielding (`2506.11033`), and dynamic-parameter context-aware CMDPs (`2503.09391`).
- **Online non-stationary & adversarial CMDP theory:** Pairs pre-existing vault notes (`2605.11535`, `2610.23788`, `2607.21646`) with model-free non-stationary CMDPs (`2303.05733`), adversarial MDPs with stochastic hard constraints (`2403.03672`), and non-stationary rewards/constraints overcoming classical impossibility bounds (`2405.14372`).

### Track P5B — Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL (7 new)
- **Time-varying graphs & variable team sizes:** Graph-based SafeMARL with CBLF screening under time-varying sensing topologies (`2609.08802`), Continual Graph MARL across task sequences with changing dynamics and agent counts (`2610.10302` CGMARL/GRAFO/FROG), constraint-manifold hierarchical SafeMARL generalizing to variable agent/obstacle counts (`2606.24010`), and almost-surely feasible constrained MARL over stochastic time-varying ad-hoc networks (`2502.20462`).
- **Asynchronous, local-neighborhood & liveness-aware SafeMARL:** Infinite-horizon asynchronous collision avoidance under range-limited communication (`2510.06436` R3R), kappa-hop local-neighborhood coupled-policy primal-dual CMARL without global multipliers (`2511.15053` DSPD), and multi-agent diffusion planning with time-varying specifications and liveness CBFs (`2611.05524` MA-SafeDiffuser).

## Remaining Residual Gaps After This Sweep
1. **Unified zero-violation continual SafeMARL with adversarial opponents:** No paper simultaneously proves zero training-time violations under BOTH strategic general-sum adversaries (P4) AND dynamically joining/leaving agents with non-stationary constraints (P5).
2. **LLM/Agentic multi-agent safety under competitive incentives:** Almost all P4/P5 literature remains in robotics, traffic, power grids, or tabular/continuous control; constrained Markov games for multi-agent LLM ecosystems remain nascent.

## Thematic Track Counts (New Notes in This Sweep)

- **P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria:** 22 new notes (see [[papers/sweep-20261214-saferl-p4-p5/README#P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria|P4A: Constrained Markov Games, Constrained Nash / GNE & Correlated Equilibria]])
- **P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL:** 18 new notes (see [[papers/sweep-20261214-saferl-p4-p5/README#P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL|P4B: Constrained Mean-Field Games, Stackelberg & Competitive/Adversarial SafeMARL]])
- **P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts:** 9 new notes (see [[papers/sweep-20261214-saferl-p4-p5/README#P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts|P5A: Continual & Non-Stationary SafeRL (COSRL) & Dynamics Shifts]])
- **P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL:** 7 new notes (see [[papers/sweep-20261214-saferl-p4-p5/README#P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL|P5B: Non-Stationary, Time-Varying-Topology & Variable-Agent-Count SafeMARL]])

## Pre-Existing SafeRL & SafeMARL Vault Anchors Cross-Referenced

- [[PPR-DOI-C560051DB0DE15C8|Kushwaha et al. (2025/2026): Survey of SafeRL & CMDPs (source of Open Problems P1–P5)]] (`2505.17342`)
- [[PPR-DOI-045B6544B38D1D82|Primal-Dual Policy Optimization for Linear CMDPs with Adversarial Losses (ICLR 2026)]] (`2605.11535`)
- [[PPR-DOI-601277B36EDDE1D2|Parametric Resonance in Primal-Dual Learning for Slowly Non-Stationary CMDPs]] (`2610.23788`)
- [[PPR-DOI-89EC59A4F798BE29|Adjustment Speed as a Safety Constraint for Nonstationary RL]] (`2607.21646`)
- [[PPR-DOI-C61DCD0961377E74|Safety Generalization Under Distribution Shift in SafeRL (ICML 2026)]] (`2601.21094`)
- [[PPR-DOI-732A957BC80B8DE4|Decentralized SafeMARL via Predictive Shielding (under deployment shift)]] (`2609.07618`)
- [[PPR-DOI-0336746142BB6AF8|Coordination Graphs for Constrained MARL (RLC 2026)]] (`2606.02337`)
- [[PPR-DOI-75A9F5727B38DDF2|Contract-Based Compositional Shielding for SafeMARL (EUMAS 2026)]] (`2606.14130`)
- [[PPR-DOI-AC02B54B40F7D663|Contract-Enabled Communication for SafeMARL]] (`2612.00538`)
- [[PPR-DOI-BA58C6988DABEC75|Learning Inside Types: Epistemic Typestates for SafeMARL]] (`2611.27631`)
- [[PPR-DOI-1CB84A1869CC364A|SafeDiSTL: Decomposing Joint Constraints for SafeMARL]] (`2610.13737`)
- [[PPR-DOI-8014AE0684B6BC39|CARGO: Causal Attribution & Responsibility-Guided Preventive SafeMARL]] (`2611.09139`)
- [[PPR-DOI-0A87224506938194|Lagrangian or Lyapunov? MARL under Coupled Finite-Horizon Constraints]] (`2608.01745`)
- [[PPR-DOI-96F53FE916D2E0B2|Distributed Natural Policy Gradient Primal-Dual Methods for Constrained MARL]] (`2612.10422`)
- [[PPR-DOI-43E031C83025D6B8|Predictive Safety Filtering for Communication-Free Nonlinear Multi-Agent Systems]] (`2612.07311`)
- [[PPR-DOI-91CAD0990E88CE17|FSC-PPO: MARL on ORCA Feasible Velocity Sets for Safe Navigation]] (`2612.05478`)
- [[PPR-DOI-A2BB2CAEB7AC50FF|Safe In-Context Reinforcement Learning (ICML 2026)]] (`2509.25582`)
- [[PPR-DOI-F451C1FD1F031BCB|Safe Meta-RL via Information Space Reachability]] (`2609.15915`)
- [[PPR-DOI-FFB3595014FFFC1F|MACPO & MAPPO-Lagrangian (foundational cooperative SafeMARL baseline)]] (`2110.02793`)

## Links & Artifacts

- Collection index: [[papers/sweep-20261214-saferl-p4-p5/README|SafeRL Open Problems P4 & P5 Targeted Sweep (2023–2026)]]
- Coverage receipt: `generated/sweep-20261214-saferl-p4-p5-coverage.json`
- Source survey: [[PPR-DOI-C560051DB0DE15C8|A Survey of Safe Reinforcement Learning and Constrained MDPs (2505.17342v2)]]
- Companion SafeRL syntheses: [[SYN-SAFERL-LANDSCAPE-20261211]], [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
