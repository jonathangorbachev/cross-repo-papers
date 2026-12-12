---
type: paper
provenance: external-literature
paper_id: PPR-DOI-65CE7E9AAB7E3F41
title: "Subprocess-Constrained Markov Decision Processes"
authors: ["Jiarui Gan", "Debmalya Mandal"]
year: 2026
doi: "10.48550/arxiv.2611.21471"
doi_type: arxiv-repository-doi
arxiv: "2611.21471v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.21471"
latest_url: "https://arxiv.org/abs/2611.21471"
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
datasets: []
models: []
tasks: []
categories: ["cs.AI"]
primary_category: "cs.AI"
arxiv_comment: "To appear at NeurIPS '26. Code available at https://github.com/jrgan/VSI"
sweep_id: sweep-20261211-saferl
sweep_track: "Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism"
reported_venue: "NeurIPS 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "a2f847531cacc0c5bf97c8596e4e8b6f45ab7717371cd76f9d958296001e824b"
arxiv_abs_html_sha256: "bc08c0c740536db3d59686600590acaaf25a6e7b0007435c88c20d6aec1c62ac"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Subprocess-Constrained Markov Decision Processes

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2611.21471v1` (published 2026-11-16, updated 2026-11-16; live abs label `v1`; primary category `cs.AI`).
- **Sweep track:** Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism (NeurIPS 2026).
- **arXiv comment:** To appear at NeurIPS '26. Code available at https://github.com/jrgan/VSI
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Constrained Markov decision processes (CMDPs) typically bound expected cumulative cost from an initial state. Such a guarantee can be insufficient when a policy must remain feasible after every history it may encounter. We introduce \emph{subprocess-constrained MDPs} (S-CMDPs), which require the expected discounted cost of each continuation, conditional on any reachable history, to satisfy a bound determined by the current state. This stronger requirement changes the structure and complexity of the problem: we show that stationary policies can be strictly suboptimal, and finding even an approximately optimal stationary policy is NP-hard. We adapt a recently introduced value-set iteration framework to show that history-dependent policies surprisingly overcome both obstacles. Our polynomial-time algorithm represents such a policy implicitly: its expected reward is within $ε$ of the optimal feasible value, it violates each subprocess cost bound by at most $δ$, and its action distribution can be computed in polynomial time for any given history.

## Triage summary (abstract-level; NOT full-text audited)

- Subprocess-Constrained MDPs (S-CMDPs) requiring feasibility after every reachable history.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
