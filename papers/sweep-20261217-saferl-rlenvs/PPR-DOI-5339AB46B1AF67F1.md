---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5339AB46B1AF67F1
title: "Learn to Match: Two-Sided Matching with Temporally Extended Feedback"
authors: ["Haijing Zong", "Yancheng Liang", "Boyang Zhou", "Natasha Jaques"]
year: 2026
doi: "10.48550/arxiv.2606.06744"
doi_type: arxiv-repository-doi
arxiv: "2606.06744v3"
arxiv_id: "2606.06744"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.06744"
latest_url: "https://arxiv.org/abs/2606.06744"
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
categories: ["cs.LG", "cs.GT", "cs.MA", "econ.TH"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C7"
digest_listing_type: "replace"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Learn to Match: Two-Sided Matching with Temporally Extended Feedback

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2606.06744v3`, published `2026-06-04T21:57:23Z`, updated `2026-12-15T21:21:22Z`).
- Primary category: `cs.LG` | Categories: `cs.LG, cs.GT, cs.MA, econ.TH`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Formulates two-sided matching with temporally extended feedback as a partially observable Markov game with costly screening, noisy observations, and endogenous match dissolution, instantiated in the Learn2Match decentralized MARL benchmark.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_1`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Two-sided matching markets often involve information that unfolds over time through interviews, repeated interaction, learning, and separation. Existing matching models typically reduce this process to immediate sub-Gaussian feedback about fixed preferences, missing settings where payoff-relevant information is revealed gradually and changes future matching decisions. We introduce a framework with temporally extended feedback that formulates two-sided matching as a partially observable Markov game with costly pre-match screening, noisy post-match observations, gradually revealed latent profiles, and endogenous continuation or dissolution. We instantiate this framework in Learn2Match, a multi-agent reinforcement-learning (MARL) benchmark for dynamic matching markets. Learn2Match supports decentralized decision making over whom to interview, whom to match with, and when to dissolve a match, while evaluating policies using regret, social welfare, and a friction loss that measures the welfare gap caused by incomplete revelation of latent preferences. We find that MARL achieves higher cumulative social welfare and lower cumulative regret than the bandit-style baselines under temporally extended feedback, demonstrating the promise of MARL for dynamic matching markets. However, MARL still incurs higher friction loss, revealing that end-to-end MARL does not yet provide the coordinated exploration structure of matching-bandit methods. These results position Learn2Match as a benchmark for developing the next generation of matching-market algorithms: methods that are adaptive like MARL agents, statistically disciplined like bandit algorithms, and structurally aware like stable-matching mechanisms.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2606.06744
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2606.06744v3
- DataCite DOI: https://doi.org/10.48550/arxiv.2606.06744
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
