---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F548ECCBE17616B4
title: "Evolving Robustness--Exploration Trade-off in Online Reinforcement Learning"
authors: ["Meichen Song", "Yuhao Wang", "Enlu Zhou"]
year: 2026
doi: "10.48550/arxiv.2605.24345"
doi_type: arxiv-repository-doi
arxiv: "2605.24345v2"
arxiv_id: "2605.24345"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.24345"
latest_url: "https://arxiv.org/abs/2605.24345"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Tail-Risk / Quantile SafeRL"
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

# Evolving Robustness--Exploration Trade-off in Online Reinforcement Learning

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2605.24345v2`, published `2026-05-23T02:12:00Z`, updated `2026-12-16T06:00:14Z`).
- Primary category: `cs.LG` | Categories: `cs.LG`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Tail-Risk / Quantile SafeRL` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Models epistemic transition uncertainty in infinite-horizon discounted tabular MDPs using an alpha-quantile Bayesian Risk MDP (BR-MDP) over independent Dirichlet posteriors, proving asymptotic normality of the value gap sqrt(N)*(I - gamma*P^c_pi)*(V^pi_{varphi,alpha} - V^pi) => N(lambda_pi, diag(sigma_pi^2)) with mean shift scaling as z_alpha/sqrt(N) (Theorem 1, showing alpha < 0.5 induces pessimism/robustness and alpha > 0.5 induces exploration). Formalizes the evolving robustness–exploration trade-off via Bayesian regret (BR_T) and Robustness Cost of Exploration (RCE_T), establishing an Omega(sqrt(S*A*T)) Bayesian-regret lower bound (Proposition 3: (sqrt(3)*gamma / (256*e*(1+gamma)^3))*sqrt(S*A*T)), a Pareto-type RCE lower bound >= c_{alpha_bar,gamma} * min{B_T, floor((T+1)/2)/B_T} for policies with Bayesian-regret budget B_T (Proposition 4, implying Omega_tilde(sqrt(T)) RCE when B_T = O_tilde(sqrt(T))), and a high-probability concentration bound on the robust-vs-true value gap scaling with max_{s,a} 1/sqrt(N_t(s,a)+1) (Lemma 1). Proposes AQ-BRMDP (Algorithm 1), combining geometric pseudo-episodes (L ~ Geom(1 - gamma)) with an adaptive state-action quantile schedule alpha_k(s,a) = max{1 - delta*r_k(s,a)*ln(2k)/sqrt(k), alpha_bar}, proving matching near-minimax-optimal O_tilde(sqrt(T)) upper bounds on both Bayesian regret (Theorem 2: O_tilde(sqrt(S*A*T*ln(e/(1-alpha_bar)))/(1-gamma)^2 + delta*S*A*sqrt(T)/(1-gamma)^2 + S*A/(1-gamma)^3) under uniform Dirichlet priors) and RCE (Theorem 3: O_tilde(sqrt(S*A*T*ln(1/min{1-alpha_bar, alpha_bar}))/(1-gamma)^2 + S*A/(1-gamma)^3)), plus worst-case product-prior bounds. Over 100 independent runs, AQ-BRMDP achieves the lowest mean cumulative true regret in RiverSwim-6 at T = 1500 (261.41, SD 59.00 vs. BEB 265.85, BOSS 338.16, BOLT 472.26, BRPS-RL 1089.29, TOP 1108.58, and beats Continuing PSRL and fixed BRMDP-0.1/0.3/0.5 on RiverSwim-6/10) and the lowest mean on both true regret (442.55, SD 182.25) and RCE at alpha_bar = 0.2 (15.10, SD 3.24) in risky-branch 4x4 FrozenLake (theta = 0.7, T = 4500) vs. BRPS-RL (482.70 / 28.53), BOLT (486.49 / 62.91), BEB (514.14 / 73.19), TOP (584.31 / 275.88), and BOSS (619.86 / 131.65), and outperforms continuous-state PSRL in a neural fitted-Q FrozenLake extension on [0, 4]^2.
- **Relevance & boundary:** Foundational for online robust and safe RL by rigorously characterizing the Pareto frontier between exploration regret and robustness cost during online interaction, showing that adaptive posterior-quantile scheduling achieves near-minimax-optimal O_tilde(sqrt(T)) rates on both criteria without additive exploration bonuses that undermine early robustness. Explicitly addresses epistemic model uncertainty rather than aleatory/intrinsic safety constraints (such as chance or CVaR constraints on cumulative costs in CMDPs), and its theoretical bounds assume finite state/action spaces, known deterministic rewards, product priors, and exact quantile-BRMDP planning (ignoring Monte Carlo empirical-quantile approximation error). The continuous-state neural fitted-Q extension (Appendix EC.8.6) lacks theoretical guarantees, relies on a known parametric transition family with observed latent primitives and discrete actions, and increases mean RTX 4090 runtime per run to 21.2 minutes vs. 5.5 minutes for Continuing PSRL due to repeated posterior sampling (capped at 2048 tabular and 800 continuous samples per state-action pair).

### Verbatim anchors (checked against extracted PDF text)

> "Together, these bounds show that AQ-BRMDP is nearly minimax optimal in 𝑇 for Bayesian regret among all online policies and for RCE among policies in G𝑇 (𝐵𝑇 )."

> "AQ-BRMDP and BRPS-RL incur smaller RCE than the optimistic Bayesian methods, while AQ-BRMDP has the smallest reported means under both criteria."

## Author abstract (official arXiv API)

In online reinforcement learning (RL), the robustness--exploration trade-off evolves over the course of learning. Early on, data scarcity induces high epistemic uncertainty, making robustness crucial: policies optimized under unreliable model estimates can perform poorly in the true environment. At the same time, sufficient exploration is necessary to learn the optimal policy. This creates an intrinsic and time-varying trade-off between robustness and exploration. To capture and exploit this evolution, we model epistemic uncertainty using the $α$-quantile Bayesian risk Markov decision process (BR-MDP), where the quantile level $α$ controls the risk attitude and can be adjusted to induce pessimistic or optimistic policy evaluation. We then introduce both Bayesian regret and the robustness cost of exploration (RCE) as complementary performance criteria. While Bayesian regret measures the efficiency of exploration and exploitation in learning the true-environment optimal policy, RCE measures the loss in robust performance from executing the learning policy rather than the robust-optimal policy. We establish a Pareto-type lower bound relating these two criteria and a concentration bound on the difference between the corresponding true and robust value gaps. Together, these results characterize the robustness--exploration trade-off and explain how the role of robustness in policy learning changes as data accumulate. We establish a sublinear Bayesian regret bound relative to the true optimal value and a sublinear bound on RCE relative to the optimal BR-MDP robust value. Numerical experiments demonstrate strong performance in both exploration-demanding and exploration-costly environments.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2605.24345
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2605.24345v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2605.24345
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
