---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0D4D4A16D1A28A4E
title: "Constrained Policy Optimization"
authors: ["Joshua Achiam", "David Held", "Aviv Tamar", "Pieter Abbeel"]
year: 2017
doi: "10.48550/arxiv.1705.10528"
doi_type: arxiv-repository-doi
arxiv: "1705.10528v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.1705.10528"
latest_url: "https://arxiv.org/abs/1705.10528"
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
arxiv_comment: "Accepted to ICML 2017"
sweep_id: sweep-20261211-saferl
sweep_track: "Foundations (2017–2025): Core CMDP & Policy Optimization"
reported_venue: "ICML 2017"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "e9c6bc3ab53e43770564b95058ebd73f90603050a67f2dce6e56e26cf07a7a6c"
datacite_json_sha256: "ad31c45791000d4d15a629f4b6aa44c7c402b44584054ceacf5d09b2478e1a47"
arxiv_abs_html_sha256: "141f18e845ab112b39f7739bbb21a037a0f9c798a7b9451980c1e82721d3d1a1"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261211-saferl
sweep_synthesis: "[[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]"
tags: [paper, external-literature, sweep-20261211-saferl, safe-rl, metadata-only]
---

# Constrained Policy Optimization

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `1705.10528v1` (published 2017-05-30, updated 2017-05-30; live abs label `v1`; primary category `cs.LG`).
- **Sweep track:** Foundations (2017–2025): Core CMDP & Policy Optimization (ICML 2017).
- **arXiv comment:** Accepted to ICML 2017
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

For many applications of reinforcement learning it can be more convenient to specify both a reward function and constraints, rather than trying to design behavior through the reward function. For example, systems that physically interact with or around humans should satisfy safety constraints. Recent advances in policy search algorithms (Mnih et al., 2016, Schulman et al., 2015, Lillicrap et al., 2016, Levine et al., 2016) have enabled new capabilities in high-dimensional control, but do not consider the constrained setting. We propose Constrained Policy Optimization (CPO), the first general-purpose policy search algorithm for constrained reinforcement learning with guarantees for near-constraint satisfaction at each iteration. Our method allows us to train neural network policies for high-dimensional control while making guarantees about policy behavior all throughout training. Our guarantees are based on a new theoretical result, which is of independent interest: we prove a bound relating the expected returns of two policies to an average divergence between them. We demonstrate the effectiveness of our approach on simulated robot locomotion tasks where the agent must satisfy constraints motivated by safety.

## Triage summary (abstract-level; NOT full-text audited)

- Trust-region Constrained Policy Optimization (CPO) with per-update constraint bounds.
- **Collection index:** [[papers/sweep-20261211-saferl/README|SafeRL Landscape Sweep (2026-12-11)]]
- **Sweep synthesis:** [[syntheses/sweep-20261211-saferl/SYN-SAFERL-LANDSCAPE-20261211|SafeRL Landscape Sweep (2026-12-11)]]
