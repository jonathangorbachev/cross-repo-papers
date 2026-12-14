---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EFBD4DF9CB0FAA13
title: "S2B-STAR: From Counterfactual Shadows to Boundary Feedback in Safe Reinforcement Learning"
authors: ["Zeqiao Li", "Yijing Wang", "Haoyu Wang", "Zheng Li", "Zhiqiang Zuo"]
year: 2026
doi: "10.48550/arxiv.2612.12642"
doi_type: arxiv-repository-doi
arxiv: "2612.12642v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12642"
latest_url: "https://arxiv.org/abs/2612.12642"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
sweep_id: sweep-20261213-saferl-latest
sweep_track: "Safe Exploration & Boundary Feedback"
reported_venue: "Dec 2026 preprint"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "b4c0cf46e3568cc651ccf35e81e291a905c067d8dd00a504462aaa5dfaa96e1c"
datacite_json_sha256: "747f476d68d09b29f85328873f29b6818849458c98bde29e256b415fdde42eb8"
arxiv_abs_html_sha256: "59785a19d19a5b6ec1b0643e2929ab31ef13e17599272f2334547da12dca257a"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-saferl-latest
tags: [paper, external-literature, sweep-20261213-saferl-latest, safe-rl, metadata-only]
---

# S2B-STAR: From Counterfactual Shadows to Boundary Feedback in Safe Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.12642v1` (published 2026-12-08, updated 2026-12-08; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Safe Exploration & Boundary Feedback (Dec 2026 preprint).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Anticipating risky actions before execution is important for safe reinforcement learning (RL), yet the most informative counterfactual actions are often precisely those that should remain unexecuted. A learned cost critic can score these actions, but without observed costs or successor states they cannot directly provide Bellman supervision. To turn counterfactual risk into real training feedback, we propose Shadow-to-Boundary Structured Testing of Action-Space Risk (S2B-STAR), a model-free method for counterfactual shadow auditing and boundary-data collection. At each audited state, recent actor drift defines an update-prioritized search geometry, while twin cost critics rank a finite set of structured shadows. S2B-STAR treats the top-scored shadow as a direction, searches a finite grid from the deterministic actor action toward it, and executes the farthest grid point whose prefix remains score-feasible. The resulting transition supplies observed reward, cost, and successor feedback, while detached audit metadata reweights cost-critic Bellman regression. We characterize finite-set shadow aggregation, update-prioritized linearized risk ascent, routing-induced target shift, and finite-grid prefix transfer. Experiments on continuous-control safety benchmarks show improved joint return--cost performance, stronger hidden-risk discovery, lower false-safe rates for projected boundary actions, improved immediate-cost ranking, and modest computational overhead.

## Triage summary (abstract-level; NOT full-text audited)

- S2B-STAR extracting safety-boundary feedback from unexecuted counterfactual risky actions.
- **Collection index:** [[papers/sweep-20261213-saferl-latest/README|Latest SafeRL Papers (Nov 23 – Dec 10, 2026)]]
- **Related SafeRL synthesis:** [[SYN-SAFERL-LANDSCAPE-20261211]]
