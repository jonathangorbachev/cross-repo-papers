---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8EEFADA94DBC4DD4
title: "Kernel-Based Safe Exploration in Deep Reinforcement Learning"
authors: ["Rupak Majumdar", "Nikhil Singh", "Sadegh Soudjani"]
year: 2026
doi: "10.48550/arxiv.2605.22207"
doi_type: arxiv-repository-doi
arxiv: "2605.22207v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2605.22207"
latest_url: "https://arxiv.org/abs/2605.22207"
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
categories: ["eess.SY", "cs.LG"]
primary_category: "eess.SY"
arxiv_comment: "Accepted at L4DC Conference (22 Jan 2026)"
sweep_id: sweep-20261211-saferl
sweep_track: "Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift"
reported_venue: "L4DC 2026"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "7fc1791a4d45f214aae44d9b4fad85050a286890c1d81279099dd30986fc469c"
datacite_json_sha256: "81b8f863245a6f1f35b7c6f80c085386c29e61e4a15086730ca8459930b0a089"
arxiv_abs_html_sha256: "987cad80a8092b5cfc674bc24149dfaa912446b8dd25c68c47fdb862c9b11009"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Kernel-Based Safe Exploration in Deep Reinforcement Learning

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.22207v1` (published 2026-05-21, updated 2026-05-21; live abs label `v1`; primary category `eess.SY`).
- **Sweep track:** Track B (2026): Zero-Violation Exploration, Tail-Risk & Distribution Shift (L4DC 2026).
- **arXiv comment:** Accepted at L4DC Conference (22 Jan 2026)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Safety has been a major concern when deploying deep reinforcement learning algorithms in the real world. A promising direction that ensures that the learned policy does not visit unsafe regions is to learn a \emph{barrier function} along with the policy. A barrier is a function from states to reals that assigns low values to the initial states, high values to the unsafe states, and decreases in expectation on each transition; such a function can be used to bound the probability of reaching unsafe states. Previous attempts learned a barrier function directly from exploration data, but this required either large amounts of data or restrictions on the system dynamics. In this paper, we show how kernel embeddings can be used to learn barrier functions during deep reinforcement learning for stochastic systems with unknown dynamics. Our algorithm, \emph{kernel-based safe exploration (KBSE)}, learns an optimal policy and a barrier simultaneously during exploration. The barriers are computed iteratively, represented as conditional mean embeddings, and provide better probabilistic safety guarantees with more exploration. The exploration algorithm uses the learned barrier functions to identify safety violations. In the case of violation, it intervenes to modify the unsafe action to a safe action, thereby ensuring that the exploration is restricted to actions that bound the probability of reaching unsafe states. We evaluate KBSE on several complex continuous control benchmarks. Experimental results establish our new algorithm to be suitable for synthesizing control policies that are probabilistically safe without degradation in reward accumulation.

## Triage summary (abstract-level; NOT full-text audited)

- Kernel-based barrier function learning for safe exploration in deep RL.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
