---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0EDDD3D0B4C98551
title: "Safe but Not Certified: The Calibration Cost of a Risk-Controlled Stopping Policy"
authors: ["Yuexin Wu", "Vasile Rus"]
year: 2026
doi: "10.48550/arxiv.2612.26192"
doi_type: arxiv-repository-doi
arxiv: "2612.26192v1"
arxiv_id: "2612.26192"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26192"
latest_url: "https://arxiv.org/abs/2612.26192"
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
categories: ["cs.LG", "stat.AP"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_track: "SafeRL"
digest_subcluster: "Chance-Constrained-Cert"
digest_listing_type: "new"
digest_priority: P1
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, saferl, full-text-triage-in-memory]
---

# Safe but Not Certified: The Calibration Cost of a Risk-Controlled Stopping Policy

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26192v1`, published `2026-12-16T09:11:36Z`, updated `2026-12-16T09:11:36Z`).
- Primary category: `cs.LG` | Categories: `cs.LG, stat.AP`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `SafeRL` / `Chance-Constrained-Cert` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Derives the exact per-case KL information I_min = min{C kl(R||α), kl(C||γ)} governing pre-deployment certification of a frozen stopping policy requiring selective risk R ≤ α and coverage C ≥ γ with false-certification probability at most δ. Theorem 3.1 proves that any δ-valid test certifying an interior deterministic policy with probability at least 1 − β requires E_P[τ] ≥ kl(1 − β||δ)/I_min (and fixed-sample n I_min ≥ kl(1 − β||δ)) while an intersection-union mixture-of-bets supermartingale test achieves optimal asymptotic mean time log(1/δ)/I_min as δ → 0; Corollary 4.1 shows cost-optimal safe policies with binding constraints have power at most δ and require safety margins scaling as 1/√n, Proposition 5.1 proves generic bounded-loss Hoeffding-Bentkus tests lose first-order efficiency on risk (kl(ℓ̄||α) < C kl(R||α)), and Theorem 6.1 with Propositions 6.2–6.3 show complete-episode replay for randomized policies raises local information by about 1/(1 − s) when rule selection accounts for variance share s. In a clinical replay on 1,834 cases (P1834, α = 0.25, γ = 0.70, δ = 0.05) at n = 367, the exact binomial test certifies the cheapest safe deterministic rule with probability 0.10 versus 0.85 for DET (n_90 = 431 vs 658 for Hoeffding-Bentkus and 986 for Hoeffding) and 0.86 for randomized CROS-Mix; across 40 clinical policies, Hoeffding-Bentkus needs a median of 1.43 times as many cases for 90% power (1.46 on 40,000-image ImageNet P40k). For CROS-Mix under sequential mixture betting (2,000 runs), complete episodes lower mean certification time from 406 to 375 cases (raising certification by case 367 from 0.51 to 0.57), yet the one-look exact outcome test still reaches 0.86 at 367 cases; in a controlled two-rule example with known joint-outcome restrictions at n = 150, complete episodes achieve 97.2% power, beating the 94.6% bound for every valid ID-log test.
- **Relevance & boundary:** Foundational for SafeRL certification and risk-controlled deployment gating, clarifying why cost-optimal safe policies sitting on constraint boundaries fail statistical certification and quantifying exact sample-size trade-offs across exact one-look tests, Hoeffding-Bentkus bounds, anytime betting, and complete-episode replay. Explicit boundaries verified from the paper: results assume i.i.d. stationary calibration cases, a single frozen policy, and a common test path for counterfactual replay (distribution drift and certifying multiple policies on shared data remain open); certificates bound population risk and coverage rather than individual-patient diagnoses; prior use of cohort labels precludes prospective clinical safety claims (resplitting the cohort shifted certification rates by up to 11 percentage points); and development-set information selection wins all six comparisons against randomized margin oracles at S = 4n (+0.95 to +5.38 percentage points) but loses eight of 12 comparisons at S = n/4 and n/2.

### Verbatim anchors (checked against extracted PDF text)

> "In a clinical replay with 367 cases, the same exact test certifies the cheapest safe deterministic rule with probability 0.10, another deterministic rule with 0.85, and a randomized policy with 0.86."

> "Across 40 clinical policies, Hoeffding–Bentkus tests needed a median of 1.43 times as many cases as the exact test for 90% power."

## Author abstract (official arXiv API)

A test that rarely certifies unsafe stopping policies can also fail to certify safe ones. In a clinical replay with 367 cases, the same exact test certifies the cheapest safe deterministic rule with probability 0.10, another deterministic rule with 0.85, and a randomized policy with 0.86. We derive the information $I$ per case against violations of the risk or coverage target. For strictly safe policies with nondegenerate outcomes and $0<I<\infty$, the optimal mean time to almost-sure certification is asymptotic to $\log(1/δ)/I$ as the false certification limit $δ$ vanishes. Across 40 clinical policies, Hoeffding-Bentkus tests needed a median of 1.43 times as many cases as the exact test for 90% power. For randomized policies, complete episodes reveal what every rule would have done. Near a binding constraint, information increases by a factor of about $1/(1-s)$ when rule selection accounts for a fraction $s$ of the variance in that constraint's score. In the clinical replay, complete episodes reduced mean certification time from 406 to 375 cases under sequential betting, yet the exact outcome test was more powerful at 367 cases. In a controlled example with known restrictions on joint outcomes, complete episodes achieved 97.2% power at 150 cases, above the 94.6% bound for every valid test seeing only the selected rule and its outcome.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26192
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26192v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26192
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
