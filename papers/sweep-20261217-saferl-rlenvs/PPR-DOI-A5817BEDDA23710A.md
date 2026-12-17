---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A5817BEDDA23710A
title: "Mean-Variance Team Stochastic Games: Policy Optimization and Multi-Agent Reinforcement Learning"
authors: ["Junkai Hu", "Li Xia"]
year: 2025
doi: "10.48550/arxiv.2503.22779"
doi_type: arxiv-repository-doi
arxiv: "2503.22779v4"
arxiv_id: "2503.22779"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2503.22779"
latest_url: "https://arxiv.org/abs/2503.22779"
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
categories: ["cs.MA", "cs.GT", "cs.LG", "math.OC"]
primary_category: "cs.MA"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Risk-Sensitive SafeMARL"
digest_listing_type: "replace"
digest_priority: P1
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, saferl, full-text-triage-in-memory]
---

# Mean-Variance Team Stochastic Games: Policy Optimization and Multi-Agent Reinforcement Learning

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2503.22779v4`, published `2025-03-28T16:21:05Z`, updated `2026-12-16T14:11:34Z`).
- Primary category: `cs.MA` | Categories: `cs.MA, cs.GT, cs.LG, math.OC`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Risk-Sensitive SafeMARL` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Studies infinite-horizon ergodic finite-state, finite-action mean-variance team stochastic games (MV-TSGs) maximizing J^mu = eta^mu - beta*zeta^mu (beta > 0, steady-state average reward minus long-run variance of one-step rewards), proving every MV-TSG admits a deterministic optimal Nash policy (Theorem 1) and proposing sequential-update sensitivity-based policy iteration (MV-MAPI, Algorithm 1) with monotonic finite-iteration convergence to a first-order stationary point (Theorem 2). Proves a trichotomy showing first-order stationary points can be non-equilibrium MV-MAPI breakpoints (Proposition 1, Corollary 1), develops Modified MV-MAPI (Algorithm 2) to escape breakpoints via pathwise mean-variance invariance (Lemma 3) and provably converge to a local Nash equilibrium in the full stationary randomized policy space U (Theorem 3), and establishes that strict local NEs coincide with strict joint local maxima of J over U (Theorem 4, Corollary 2). For unknown dynamics, derives average-reward multi-agent mean-variance trust-region improvement lower bounds using Kemeny's constant kappa* and sequential per-agent KL divergence (Theorems 5–6) to construct MV-MATRPO (Algorithm 3, CTDE with neural actor-critic, GAE, and average value constraint). In simulated multi-microgrid energy management (six discretized states per facility, storage perturbation epsilon = 0.01), MV-MAPI on three microgrids confirms monotonic improvement and convergence to distinct strict local optima across four initial policies and random update orders at beta = 1.0, while MV-MATRPO (six random seeds, 2e7 training steps, episode length T = 1000) reproduces MV-MAPI on three microgrids (converged reward mean ranging from 0.97 to 1.56 across seeds at beta = 1.0) and scales to a five-microgrid scenario.
- **Relevance & boundary:** Highly relevant to risk-sensitive SafeMARL as the first policy-iteration and trust-region MARL framework with formal equilibrium and improvement guarantees for long-run mean-variance cooperative stochastic games, revealing that risk-neutral first-order stationarity does not imply local Nash equilibrium under variance penalties. Theoretical guarantees assume finite state/action spaces, full observability, and ergodicity under every stationary joint policy (Assumption 1, enforced experimentally via a synthetic epsilon = 0.01 full-support storage perturbation), guarantee only local NEs rather than global optima (with no polynomial worst-case iteration bound for MV-MAPI), and hold for the exact penalized trust-region update rather than the neural-network approximation. Empirical evaluation is simulation-only on a single simplified multi-microgrid domain (three and five microgrids, six random seeds) without head-to-head quantitative comparisons against other risk-sensitive MARL baselines such as RMIX or RiskQ.

### Verbatim anchors (checked against extracted PDF text)

> "Theorem 3 (Local Equilibrium Property of Modiﬁed MV-MAPI). Suppose Assumption 1 holds and β > 0. For the deterministic joint policy µ̃ and the sets {Diµ̃ }i=1,...,N obtained by Algorithm 2, we have (i) The policy µ̃ is a local NE in the full stationary randomized policy space U. (ii) If Diµ̃ = ∅ for all i ∈ N , then µ̃ is a strict local NE in U."

> "Theorem 4 (Strict Local Equilibrium and Joint Local Optimality). Suppose Assumption 1 holds and β > 0. A joint policy µ∗ ∈ U is a strict local NE if and only if it is a strict local maximum of J over U."

## Author abstract (official arXiv API)

We study long-run mean-variance team stochastic games (MV-TSGs), in which agents act independently while sharing a long-run mean-variance objective. Solving MV-TSGs poses two challenges: (1) the dependence of the variance-adjusted one-step reward on the long-run mean renders standard Bellman optimality equations inapplicable; and (2) simultaneous policy updates by all agents make it difficult to guarantee monotonic policy improvement. To address these challenges, we propose a mean-variance multi-agent policy iteration (MV-MAPI) algorithm that combines sensitivity-based optimization with sequential policy updates. We establish monotonic convergence of MV-MAPI to a first-order stationary point and characterize when such points are local Nash equilibria (NEs) or non-equilibrium breakpoints. We then develop a modified MV-MAPI algorithm that escapes breakpoints and provably converges to a local NE by exploiting a pathwise mean-variance invariance property. We also prove that strict local NEs coincide with strict joint local maxima. For large-scale MV-TSGs with unknown environment dynamics, we extend trust-region optimization to the multi-agent mean-variance setting and develop a reinforcement learning algorithm with a theoretical performance improvement lower bound for each joint policy update. Numerical experiments on cooperative energy management across multiple microgrids demonstrate the effectiveness of the proposed algorithms. To the best of our knowledge, this is the first work to develop algorithms with rigorous theoretical guarantees for MV-TSGs.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2503.22779
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2503.22779v4
- DataCite DOI: https://doi.org/10.48550/arxiv.2503.22779
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
