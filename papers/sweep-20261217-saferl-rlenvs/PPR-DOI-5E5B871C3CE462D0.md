---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5E5B871C3CE462D0
title: "Q-Learning for Reachability in MEC-Free MDPs"
authors: ["Lu-Chin Chang", "Suguman Bansal"]
year: 2026
doi: "10.48550/arxiv.2610.01781"
doi_type: arxiv-repository-doi
arxiv: "2610.01781v3"
arxiv_id: "2610.01781"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2610.01781"
latest_url: "https://arxiv.org/abs/2610.01781"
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
categories: ["cs.AI", "cs.LG", "cs.LO"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Formal-Reachability-RL"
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

# Q-Learning for Reachability in MEC-Free MDPs

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2610.01781v3`, published `2026-10-01T14:32:10Z`, updated `2026-12-15T22:56:37Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.LG, cs.LO`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Formal-Reachability-RL` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Presents Quasar (online Quasar-Naive, Algorithm 1, and episodic backward-replay Quasar-BR), the first model-free Q-learning algorithm with almost-sure asymptotic convergence for undiscounted (gamma = 1) reachability in unknown finite MDPs without non-terminal maximal end components (Assumption 1, no-EC), cutting space complexity from O(|S|^2 |A|) for model-based methods to O(|S| |A|) (Theorem 1). Recovers contraction of the undiscounted reachability Bellman operator H without reducing to discounted rewards or stochastic shortest path by weighting the maximum norm by worst-case expected hitting time to termination w(s,a) := T_s < infinity (Property 1), proving contraction factor beta = 1 - 1/max_{s in S_nt} T_s in [0, 1) (Property 2), and combining with asynchronous stochastic approximation under Robbins–Monro step sizes (Assumption 2) to establish almost-sure value convergence Q_t -> Q* for Quasar-Naive (Theorem 2) and Quasar-BR (Theorem 4), eventually exact greedy-policy optimality V^{pi_t}(i_0) = V*(i_0) (Corollary 3), and one-pass exactness of Quasar-BR when Q* == 1 (Theorem 5)—depending on no unknown numerical MDP parameter. Across 15 seeds (36 h timeout, uniform epsilon = 1, alpha_t = 1/N(s,a)) on all nine Quantitative Verification Benchmark Set models (|S_nt| from 4 to 1013, BFS goal depth d from 2 to 76), Quasar-BR sustains initial-state error < 10^-2 on all nine benchmarks and every seed—reaching exact error 0 in medians of 3 to 215 samples on all six V*(i_0) = 1 instances (e.g., 3 on ij.3, 10 on rabin.3, and 215 on firewire with d = 76 where Quasar-Naive stays at error 1.0 after 5.4x10^9 samples), 6.8x10^4 samples on pacman (final error 2.8x10^-4), and 3.2x10^7 on csma (final error 7.8x10^-4)—whereas model-based Staged-PAC sustains < 10^-2 error on only two of nine (ij.3 in 2.8x10^7 and rabin.3 in 9.3x10^8 samples) and times out on the other seven with final error 2.0x10^-2 to 1.2x10^-1.
- **Relevance & boundary:** Directly important for specification-guided SafeRL because optimal reachability is the core primitive to which LTL and omega-regular safety/liveness specifications reduce on product MDPs, and Quasar eliminates O(|S|^2 |A|) transition-model estimation without uncertifiable reward-shaping thresholds. Bounded to finite tabular MDPs with simulator reset access and asymptotic (not finite-sample PAC) guarantees, and strictly requires the no-EC assumption: the three benchmarks with non-terminal MECs (philosophers.3, pacman, zeroconf) required precomputing the MEC quotient offline via Storm using the model, and Sup. mat. C proves that a non-terminal MEC with optimal value strictly in (0, 1) (such as V*(s) = 1/2) causes self-bootstrapping overestimation and a greedy policy with reachability probability 0. Additionally, Sup. mat. D reveals that on eight of nine benchmarks every policy is optimal at i_0, while on the sole policy-separating benchmark zeroconf (V*(i_0) = 2*10^-5, where the 10^-2 threshold is trivially crossed at 1 sample), Quasar-BR fails the full-table stopping rule q-err_max < 10^-3 on all 15 seeds even after 5.8x10^9 samples and yields an optimal greedy policy on 12 of 15 seeds (vs. 6 of 15 for Quasar-Naive).

### Verbatim anchors (checked against extracted PDF text)

> "Quasar-BR sustains initial-state error below 10−2 on all nine benchmarks and on every seed, and its margin over the model-based state of the art is decisive. On the six instances with V ∗ (i0 ) = 1 it reaches the exact value, error 0 on every seed, with the threshold crossed after a median of 3 to 215 samples"

> "In particular, StagedPAC sustains error below 10−2 on only two of the nine, and even there it spends 2.8×107 samples on ij.3 and 9.3×108 on rabin.3 where Quasar-BR needs 3 and 10."

## Author abstract (official arXiv API)

Reinforcement learning (RL) for reachability specifications is fundamental to sequential decision-making. Prior work establishes asymptotic convergence to optimal policies, but only through model-based methods that must explicitly estimate the transition probabilities of the underlying Markov Decision Process (MDP). We present Quasar, the first model-free algorithm with asymptotic guarantees for reachability on the fragment of MDPs free of non-terminal maximal end components (MECs), a building block to which every MDP reduces by the standard MEC quotient. Our algorithm follows the classical Q-learning approach, using temporal-difference updates to converge to an optimal policy without ever learning the transition probabilities. The resulting learner reduces the memory footprint from the O(|S|^2|A|) that model-based methods require to O(|S||A|). On the standardized Quantitative Verification Benchmark Set, our algorithm converges to the optimal policy with orders of magnitude fewer samples than the previous model-based state-of-the-art. Together these results are a concrete step toward the practical deployment of reachability learning and, with it, of specification-guided RL.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2610.01781
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2610.01781v3
- DataCite DOI: https://doi.org/10.48550/arxiv.2610.01781
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
