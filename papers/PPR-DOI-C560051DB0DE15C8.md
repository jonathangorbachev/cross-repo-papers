---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C560051DB0DE15C8
title: "A Survey of Safe Reinforcement Learning and Constrained MDPs: A Technical Survey on Single-Agent and Multi-Agent Safety"
authors: ["Ankita Kushwaha", "Kiran Ravish", "Preeti Lamba", "Pawan Kumar"]
year: 2025
doi: "10.48550/arxiv.2505.17342"
doi_type: arxiv-repository-doi
arxiv: "2505.17342v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2505.17342"
latest_url: "https://arxiv.org/abs/2505.17342"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-first-party-extraction
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
review_depth: full-text-extracted-in-memory-by-first-party-nomination
arxiv_api_bytes_sha256: "107788f00d165dcc8b13412d7a1b9958c05e946636d7bcd916d3fc6c0b459af1"
datacite_json_sha256: "fe79e7f166d4b4db2287e70d9f03808aab24fb3e48373da035f85688fb20f866"
arxiv_abs_html_sha256: "bacf12af1e755a8796e97fc5a6fdf7c93cf3de9cfbbe98b2dbcb3c9bad60d649"
pdf_bytes_sha256: "7a20b570bcfc5dbce032559f394eb248827ae50abfa5ff8ea2b765f912fa3466"
extracted_full_text_sha256: "7d1532d4941ed89c54da92859e14957cd75f3b543c2ca6dd6633a195a3d00ab9"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-20261211
tags: [paper, external-literature, user-nominated, safe-rl, cmdp, safe-marl, full-text-extracted]
---

# A Survey of Safe Reinforcement Learning and Constrained MDPs: A Technical Survey on Single-Agent and Multi-Agent Safety

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). Key structure and findings below were extracted via
> first-party in-memory `pdftotext` of `2505.17342v2` (`129,312` characters; no PDF stored on disk). This is a
> technical survey paper; cited theorems and external benchmarks were not independently re-proved or reproduced here,
> and repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2505.17342v2` (published 2025-05-22, updated 2026-04-29; live abs label `v2`; primary category `cs.LG`).
- **Canonical DOI:** `10.48550/arxiv.2505.17342` (exact match against DataCite JSON and arXiv API).
- **Affiliations (per v2 header):** International Institute of Information Technology, Hyderabad; Meta SuperIntelligence, USA.
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safe Reinforcement Learning (SafeRL) is the subfield of reinforcement learning that explicitly deals with safety constraints during the learning and deployment of agents. This survey provides a mathematically rigorous overview of SafeRL formulations based on Constrained Markov Decision Processes (CMDPs) and extensions to Multi-Agent Safe RL (SafeMARL). We review theoretical foundations of CMDPs, covering definitions, constrained optimization techniques, and fundamental theorems. We then summarize state-of-the-art algorithms in SafeRL for single agents, including policy gradient methods with safety guarantees and safe exploration strategies, as well as recent advances in SafeMARL for cooperative and competitive settings. Additionally, we propose five open research problems to advance the field, with three focusing on SafeMARL. Each problem is described with motivation, key challenges, and related prior work. This survey is intended as a technical guide for researchers interested in SafeRL and SafeMARL, highlighting key concepts, methods, and open future research directions.

## Survey structure & key content (first-party full-text extraction)

- **Foundations & Constraint Taxonomy (Section 3):** Formalizes MDPs and Constrained MDPs (CMDPs; Altman 1999) and organizes safety specifications along a strictness-vs-flexibility spectrum (Figure 8): instantaneous hard per-step limits `c(s_t, a_t) <= d`, expected cumulative cost bounds `J_c(pi) <= d`, failure-probability bounds `Pr[fail] <= delta`, tail-risk measures (`CVaR_alpha`, variance), and formal temporal logic (`LTL` via automata/shields).
- **Core CMDP Theoretical Results Reviewed (Section 3.4):** Summarizes stationary optimal policy existence (Theorem 3.3, Altman 1999), strong Lagrange duality `min_{lambda >= 0} max_pi L(pi, lambda) = max_pi min_{lambda >= 0} L(pi, lambda)` with active/slack multiplier interpretation (Theorem 3.4, Altman 1999), primal-dual constrained policy gradients (Proposition 3.5; Chow et al. 2018), and trust-region policy performance bounds (Proposition 3.6; Achiam et al. 2017).
- **Algorithmic Taxonomy (Section 4):** Surveys four methodological families across single-agent SafeRL and multi-agent SafeMARL: (4.1) Lagrangian & trust-region constrained policy optimization (e.g., CPO, primal-dual actor-critic), (4.2) safety shields and action correction, (4.3) risk-sensitive and distributional methods, and (4.4) SafeMARL (e.g., MACPO, multi-agent shielding) across cooperative and competitive settings.
- **Benchmarks & Libraries (Section 5, Table 2):** Catalogues open-source SafeRL and SafeMARL suites including Safety-Gymnasium (Ji et al., 2023), Safety Gym (Ray et al., 2019), AI Safety Gridworlds (Leike et al., 2017), SafeLife (Wainwright & Eckersley, 2021), SMARTS (Zhou et al., 2020), and Highway-Env (Leurent, 2018).
- **Five Proposed Open Research Problems (Section 6, Figure 14 — 2 single-agent, 3 multi-agent):**
  1. **P1 — Zero-Violation Safe Exploration:** Enforcing zero or provably bounded constraint violations throughout training without human intervention or overly conservative stagnation.
  2. **P2 — Safety Under Partial Observability:** Maintaining safety guarantees in POMDPs via belief-state constraints, chance constraints, or belief shielding.
  3. **P3 — Decentralized SafeMARL:** Guaranteeing global joint safety constraints using only local observations and limited communication without a central authority.
  4. **P4 — Competitive SafeMARL:** Extending safety constraints to general-sum/competitive or adversarial multi-agent games via constrained Nash/correlated equilibria and constrained mean-field games.
  5. **P5 — Non-Stationary Multi-Agent Safety:** Preserving safety continually when dynamics, rules, or agent populations shift over time (connecting robust safe RL and meta-learned safety critics).

## Boundaries and limitations (explicit)

- Survey/synthesis paper: introduces no new empirical algorithm or benchmark experiments of its own; empirical claims and theorem proofs belong to the cited primary works.
- Primarily anchored in classical control/RL CMDP formulations (robotics, autonomous driving, power grids, multi-agent fleets); LLM post-training / reward-hacking monitors and foundation-model alignment are largely outside its algorithmic coverage, though P2 (partial observability) and P5 (non-stationary continual safety) connect conceptually to recent enterprise world-model and continual-RL safety benchmarks.
- Extracted in memory from `2505.17342v2` (`pdf_bytes_sha256` recorded in frontmatter; no PDF stored in vault).

## Relevance to vault scope

- **Topic lane:** AI safety and alignment / Post-training (SafeRL, CMDPs, SafeMARL).
- Provides a concise mathematical reference for CMDP duality, constraint taxonomies, shielding, and the five open problems (especially P1 zero-violation exploration, P2 safety under partial observability, and P5 non-stationary continual safety — adjacent to [[SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210]]).
