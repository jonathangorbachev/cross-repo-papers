---
type: paper
provenance: external-literature
paper_id: PPR-DOI-56652AAC04CC25DC
title: "Augmented Lagrangian Method for Last-Iterate Convergence for Constrained MDPs"
authors: ["Michael Lu", "Max Qiushi Lin", "Mo Chen", "Sharan Vaswani"]
year: 2026
doi: "10.48550/arxiv.2605.11694"
doi_type: arxiv-repository-doi
arxiv: "2605.11694v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.11694"
latest_url: "https://arxiv.org/abs/2605.11694"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
arxiv_comment: "NeurIPS 2026"
sweep_id: sweep-20261211-saferl
sweep_track: "Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism"
reported_venue: "NeurIPS 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "9ea0c182e18c5dbc1a26bd419ecb533c864c008c0dfaed7c53029a4d0881926f"
datacite_json_sha256: "504c94856ba5508c4f16f195a974ad3638cd0c3d86201b745021cbd46a8df57f"
arxiv_abs_html_sha256: "8cdda21efa31fff5c108c6f569d251ff4c65507286679aa703f06322075798b1"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Augmented Lagrangian Method for Last-Iterate Convergence for Constrained MDPs

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.11694v2` (published 2026-05-12, updated 2026-12-08; live abs label `v2`; primary category `cs.LG`).
- **Sweep track:** Track A (2026): CMDP Theory, Last-Iterate Convergence & Parallelism (NeurIPS 2026).
- **arXiv comment:** NeurIPS 2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We study policy optimization for infinite-horizon, discounted constrained Markov decision processes (CMDPs). While existing theoretical guarantees typically hold for the mixture policy, deploying such a policy is computationally and memory intensive. This leads to a practical mismatch where a single (last-iterate) policy must be deployed. Recent theoretical works have thus focused on proving last-iterate convergence, but are largely limited to the tabular setting or to algorithmic variants that are rarely used in practice. To address this, we use the classic inexact augmented Lagrangian ($\texttt{AL}$) method from constrained optimization, and propose a general framework with provable last-iterate convergence for CMDPs. We first focus on the tabular setting and propose to solve the $\texttt{AL}$ sub-problem with projected Q-ascent ($\texttt{PQA}$). Combining the theoretical guarantees of $\texttt{PQA}$ and the standard $\texttt{AL}$ analysis enables us to establish global last-iterate convergence. We generalize these results to handle log-linear policies, and demonstrate that an efficient, projected variant of $\texttt{PQA}$ can achieve last-iterate convergence with comparable guarantees as prior work. Finally, we demonstrate that our framework scales to complex non-linear policies, and evaluate it on continuous control tasks.

## Triage summary (abstract-level; NOT full-text audited)

- Augmented Lagrangian method proving single last-iterate policy convergence in discounted CMDPs.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
