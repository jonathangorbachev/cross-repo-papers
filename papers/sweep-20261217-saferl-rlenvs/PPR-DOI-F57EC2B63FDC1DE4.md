---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F57EC2B63FDC1DE4
title: "Distributionally robust chance constrained Markov decision process with Kullback-Leibler divergence"
authors: ["Tian Xia", "Jia Liu", "Abdel Lisser"]
year: 2023
doi: "10.48550/arxiv.2305.02167"
doi_type: arxiv-repository-doi
arxiv: "2305.02167v3"
arxiv_id: "2305.02167"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2305.02167"
latest_url: "https://arxiv.org/abs/2305.02167"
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
categories: ["math.OC"]
primary_category: "math.OC"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Tail-Risk / Chance-Constrained CMDP"
digest_listing_type: "replace"
digest_priority: P2
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, saferl, full-text-triage-in-memory]
---

# Distributionally robust chance constrained Markov decision process with Kullback-Leibler divergence

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2305.02167v3`, published `2023-05-03T14:59:31Z`, updated `2026-12-16T03:09:27Z`).
- Primary category: `math.OC` | Categories: `math.OC`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Tail-Risk / Chance-Constrained CMDP` | **Priority:** `P2` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Formulates infinite-horizon discounted individual and joint distributionally robust chance-constrained MDPs (K-L I-DRCCMDP and K-L J-DRCCMDP) with known transition probabilities and ambiguous random rewards inside Kullback-Leibler divergence balls centered at elliptical and finite elliptical-mixture reference distributions, deriving exact deterministic occupation-measure reformulations (Theorems 1–3; convex for the individual case when all adjusted satisfaction levels satisfy epsilon_tilde_k in [1/2, 1]) and distribution-specific objective constants c0 for Gaussian (sqrt(2*delta_0)), Kotz-type, and Mixtures of multivariate skew-normal references (Proposition 1). For the nonconvex joint formulation, Algorithm 1 alternates sequential convex approximation (solved via GUROBI) with binary search inversion of chi_k(y_k), guaranteeing monotonically non-increasing objective iterates V^(n+1) <= V^n (Remark 4). On a machine replacement benchmark (beta = 0.9, xi_1 = xi_2 = -40, epsilon_hat = 0.8), out-of-sample violations across 100 perturbed Gaussian test distribution pairs drop from 46 of 100 at delta = 0 to 30, 25, and 3 at delta = 0.05, 0.1, and 0.5, while all 100 pairs meet the target at delta = 0.7 and 1.1; at delta = 0.5 under Gaussian testing, non-Gaussian elliptical mixtures (Mixture 1 and Mixture 2) raise mean joint satisfaction from 0.900 to 0.978 and 0.979 (at mean cost CVaR_0.99 of 4.267 and 4.299 vs. 4.136); and at S = 2000 states (6 runs), Algorithm 1 achieves median CPU time 1.0156 s (mean objective 1.5328) vs. 303.79 s (1.5338) for MATLAB fmincon (Interior-Point) and 1379.6 s (1.5345) for fmincon (SQP).
- **Relevance & boundary:** Advances CMDP and distributionally robust SafeRL by delivering exact deterministic reformulations and a fast solver for joint chance constraints under non-Gaussian heavy-tailed elliptical and finite elliptical-mixture reward uncertainty. Explicit boundaries from the paper include finite state/action spaces with known transition probabilities, mutually independent constraint reward vectors under a product ambiguity set (Assumption 3), and reference distributions with finite exponential moments (Assumption 2(i)); moreover, Algorithm 1 has no global optimality convergence guarantee (Remark 4), its extension to general Theorem 3 mixtures is left for future analysis (Remark 6), and numerical validation is simulation-only on a single synthetic machine replacement problem with two constraints and diagonal covariance matrices.

### Verbatim anchors (checked against extracted PDF text)

> "For the non-robust model (δ “ 0), 46 of the 100 test distribution pairs yield probabilities below this target. This number decreases to 30, 25, and 3 for δ “ 0.05, 0.1, and 0.5, respectively. At δ “ 0.7 and 1.1, all 100 pairs meet the target."

> "At 2000 states, median CPU time of Algorithm 1 is 1.0156 seconds, compared with 303.79 seconds for fmincon (Interior-Point) and 1379.6 seconds for fmincon (SQP). Its mean objective value is also slightly lower, at 1.5328 compared with 1.5338 and 1.5345, respectively."

## Author abstract (official arXiv API)

In many practical sequential decision-making problems, it is often required to balance long-term performance with probabilistic requirements despite imperfectly known reward distributions. This paper studies the distributionally robust chance-constrained Markov decision process (MDP) with random reward and ambiguous reward distribution. We consider both individual and joint chance constraint cases with Kullback-Leibler (K-L) divergence based ambiguity sets centered at elliptical distributions, which accommodate non-Gaussian features. We further extend the joint formulation to elliptical mixture refer- ence distributions to accommodate more flexible distributional shapes. We derive tractable reformulations of the distributionally robust individual and joint chance-constrained MDP problems, and design a new hybrid algorithm based on the sequential convex approx- imation and binary search method for the joint chance-constrained case. Numerical experiments on a machine replacement problem validate the advantages of the studied MDP models, the elliptical reference distributions, and the proposed algorithms.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2305.02167
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2305.02167v3
- DataCite DOI: https://doi.org/10.48550/arxiv.2305.02167
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
