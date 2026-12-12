---
type: synthesis
provenance: first-party-curation
synthesis_id: SYN-SAFERL-LANDSCAPE-20261211
title: "Safe Reinforcement Learning Landscape Sweep: 2017–2025 Foundations and 2026 Frontier (2026-12-11)"
created_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
recall_gate: RECALL_GATE_BLOCKED
positive_evidence_eligible: false
collection_readme: "[[papers/sweep-20261211-saferl/README]]"
coverage_receipt: "generated/sweep-20261211-saferl-coverage.json"
tags: [synthesis, sweep-20261211-saferl, safe-rl, cmdp, safe-marl, safe-rlhf, shielding, cbf]
---

# Safe Reinforcement Learning Landscape Sweep: 2017–2025 Foundations and 2026 Frontier (2026-12-11)

> **Verification & scope boundary:** User-requested multi-angle arXiv sweep across 11 orthogonal SafeRL queries (not restricted to 'SafeRL' in titles), curating **76 arXiv-verified papers** (76 new canonical notes in `papers/sweep-20261211-saferl/`: 76 `PPR-DOI-*`, 0 `PPR-ARXIV-*`; 0 pre-existing reused). All newly added notes are **metadata/abstract-level** (`positive_evidence_eligible: false`; no full-text audit or experiment reproduction). Recall gate: `RECALL_GATE_BLOCKED`.

## Thematic Structure of the 2026 SafeRL Frontier

1. **Foundations (2017–2025) Filled Into Vault:** Adds the missing SafeRL canon — CPO (`1705.10528`), Shielding (`1708.08611`), Lyapunov SafeRL (`1805.07708`), RCPO (`1805.11074`), FOCOPS (`2002.06506`), PCPO (`2010.03152`), CUP (`2209.07089`), TPAMI Review (`2205.10330`), MACPO (`2110.02793`), OmniSafe (`2305.09304`), DSRL (`2306.09303`), SafeDreamer (`2307.07176`), Safe RLHF (`2310.12773`), Safe RLHF-V (`2503.17682`), plus key 2024–2025 ICLR/ICML/NeurIPS/AAAI works (`2401.14758`, `2405.11718`, `2405.13863`, `2406.16782`, `2503.07671`, `2503.08241`, `2505.15138`, `2508.02159`) — complementing pre-existing vault anchors [[PPR-DOI-C560051DB0DE15C8|Survey of SafeRL & CMDPs]], [[PPR-ARXIV-2310.12567|Safety-Gymnasium]], [[PPR-ARXIV-2404.16879|CBF-RL Survey]], [[PPR-DOI-66EDAFF3542DDB36|Shields for Safe RL]], and [[PPR-ARXIV-2503.03480|SafeVLA]].
2. **Track A — Expected-Cost CMDPs to Last-Iterate, Multi-Constraint & Massive Parallelism (11 papers):** NeurIPS/ICML/ICLR 2026 closes major CMDP deployment gaps via last-iterate augmented Lagrangians (`2605.11694`), Löwdin-orthogonalized multi-constraint updates (`LOCU`, `2610.26256`), history-consistent Subprocess-CMDPs (`2611.21471`), low-rank representation learning (`2610.30756`), massively parallel short-rollout SafeRL (`2611.08273`), constraint-sensitive updates (`CSPO`, `2606.14415`), adversarial linear CMDPs (`2605.11535`), factored minimax strict feasibility (`2612.09261`), and non-stationary parametric resonance analysis (`2610.23788`).
3. **Track B — Zero-Violation Safe Exploration, Tail-Risk Certificates & Shift Generalization (10 papers):** Shifts beyond mean episodic cost (`J_c <= d`) toward chance-constrained Bellman certificates (`2609.30856`), Stein discrepancy tail safety (`SteinGate`, `2607.13175`), extreme-value policy optimization (`2601.12008`), tail-controllability theory (`2610.09508`), sharpness-aware (`SHAPO`, `2606.10228`) and constrained optimistic exploration (`2603.23889`), zero-violation MORL (`2610.39409`), kernel barrier exploration (`2605.22207`), distribution-shift clinical benchmarking (`2601.21094`), and recovery-speed safety constraints (`2607.21646`).
4. **Track C — Generative Policies, World Models & Formal Safety Filters (10+ papers):** Unites expressive generative policies with formal reachability/barriers — `Safe Score Matching` (`2609.33337`, diffusion + HJ reachability), `EpiFlow` (`2602.08054`, offline epigraph flow matching), `BarrierFormer` (`2609.23896`, predictive transformer barriers), `SafeDojo` (`2606.20698`, VLA world-model SafeRL), `SRL-MPC` (`2608.21175`), Control Barrier-Value Functions (`2612.06244`), recoverability-constrained reach-avoid (`2612.00249`), GP recovery shielding (`2602.12444`), offline safety unlearning (`Safe-RULE`, `2606.09559`), and multi-task offline diffusion (`CDCP`, `2607.03903`).
5. **Track D — Safe Multi-Agent RL (10 papers):** Tackles decentralized & coupled multi-agent safety via continuous-time epigraph MARL (`2602.17078`), coordination graphs (`2606.02337`), contract-based compositional shields (`2606.14130`, `2612.00538`), world-model imagination (`CA-MAMBA`, `2610.21319`), constraint credit assignment (`SafeDiSTL` `2610.13737`, `CARGO` `2611.09139`), Lagrangian-vs-Lyapunov comparisons (`2608.01745`), epistemic typestates (`2611.27631`), and decentralized predictive shielding (`2609.07618`).
6. **Tracks E & F — Convergence of Classical SafeRL with LLM/VLM Alignment & Adaptation (12 papers):** Ports CMDP machinery directly into LLM/VLM post-training and test-time control: `Constrained GRPO` (`2602.05863`), last-iterate optimistic primal-dual LLM alignment (`2602.22146`), spectral-risk Safe-RLHF (`2603.10938`), primal-dual Safe-RLHF (`2604.19024`), inference-time Lagrangian decoding (`2607.02781`), zeroth-order safe RLHF exploration (`2611.07561`), worst-case constrained reasoning distillation (`2610.00332`), offline multi-oracle RLHF (`2604.00200`), `Safe In-Context RL` (`2509.25582`), preference-based constraint inference (`2603.23565`), information-space Safe Meta-RL (`2609.15915`), and `OSIL` (`2602.11018`).

## Links & Artifacts

- Collection index: [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- Coverage receipt: `generated/sweep-20261211-saferl-coverage.json`
- Related vault syntheses: [[SYN-ROBOT-SAFETY-LITERATURE-PLAN-20260903]], [[SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210]]
