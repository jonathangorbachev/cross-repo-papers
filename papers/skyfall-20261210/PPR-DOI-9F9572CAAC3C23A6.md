---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9F9572CAAC3C23A6
title: "One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration"
authors: ["Zaid Khan", "Archiki Prasad", "Elias Stengel-Eskin", "Jaemin Cho", "Mohit Bansal"]
year: 2025
doi: "10.48550/arxiv.2510.12088"
doi_type: arxiv-repository-doi
arxiv: "2510.12088v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2510.12088"
latest_url: "https://arxiv.org/abs/2510.12088"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
arxiv_comment: "Accepted to ICLR 2026. Project page: https://onelife-worldmodel.github.io/; 44 pages"
sweep_id: skyfall-20261210
sweep_group: "Cited on Skyfall Blog"
sweep_topic: "Broader ML / Symbolic world models & exploration"
skyfall_blog_source: "https://skyfall.ai/blog/pioneering-steps-towards-building-world-models-for-planning-in-enterprise"
review_depth: abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d3a914de64d4951e0c5e42cae760b2b2c5fb5d60b0c774193dc9164f4f8d21d6"
datacite_json_sha256: "33407f186d9822434d9f889ee2aad3de86f73fcec054c9c08a1210b1d3b63100"
arxiv_abs_html_sha256: "bbc9afbcc390e4fbabfa9d5fcd965b4c851e8fee9a0815f58abe0427124753a4"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: skyfall-blog-sweep-20261210
sweep_synthesis: "[[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]"
tags: [paper, external-literature, skyfall-20261210, metadata-only]
---

# One Life to Learn: Inferring Symbolic World Models for Stochastic Environments from Unguided Exploration

> **Verification boundary:** identity, ordered listed authors, year, current version, and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: the paper
> full text, tables, figures, methods, and empirical results have **not** been audited for this note. Repository DOI
> establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2510.12088v2` (published 2025-10-14, updated 2026-04-08; live abs label `v2`; primary category `cs.AI`).
- **Canonical DOI:** `10.48550/arxiv.2510.12088` (verified against DataCite JSON and arXiv API).
- **arXiv comment:** Accepted to ICLR 2026. Project page: https://onelife-worldmodel.github.io/; 44 pages
- **Skyfall blog context:** `https://skyfall.ai/blog/pioneering-steps-towards-building-world-models-for-planning-in-enterprise`
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Symbolic world modeling requires inferring and representing an environment's transitional dynamics as an executable program. Prior work has focused on largely deterministic environments with abundant interaction data, simple mechanics, and human guidance. We address a more realistic and challenging setting, learning in a complex, stochastic environment where the agent has only "one life" to explore a hostile environment without human guidance. We introduce OneLife, a framework that models world dynamics through conditionally-activated programmatic laws within a probabilistic programming framework. Each law operates through a precondition-effect structure, activating in relevant world states. This creates a dynamic computation graph that routes inference and optimization only through relevant laws, avoiding scaling challenges when all laws contribute to predictions about a complex, hierarchical state, and enabling the learning of stochastic dynamics even with sparse rule activation. To evaluate our approach under these demanding constraints, we introduce a new evaluation protocol that measures (a) state ranking, the ability to distinguish plausible future states from implausible ones, and (b) state fidelity, the ability to generate future states that closely resemble reality. We develop and evaluate our framework on Crafter-OO, our reimplementation of the Crafter environment that exposes a structured, object-oriented symbolic state and a pure transition function that operates on that state alone. OneLife can successfully learn key environment dynamics from minimal, unguided interaction, outperforming a strong baseline on 16 out of 23 scenarios tested. We also test OneLife's planning ability, with simulated rollouts successfully identifying superior strategies. Our work establishes a foundation for autonomously constructing programmatic world models of unknown, complex environments.

## Triage summary (abstract-level; NOT full-text audited)

- Cited in Skyfall's CASSANDRA world-modeling post alongside WALL-E 2.0 and Genie as related work on inferring stochastic world models from limited interaction.
- Per the official arXiv abstract, tackles inferring symbolic world models in stochastic environments from unguided single-life exploration (directly touching continual, reset-free world-model acquisition).

## Boundaries and limitations (explicit)

- Abstract-level record only; full text, algorithms, and empirical metrics have **not** been audited for this note.

## Relevance to vault scope

- **Topic lane:** Broader ML / Symbolic world models & exploration
- Bridges stochastic symbolic world-model inference and single-life reset-free learning (adjacent to both CASSANDRA and Morpheus).
- **Collection index:** [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- **Sweep synthesis:** [[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]
