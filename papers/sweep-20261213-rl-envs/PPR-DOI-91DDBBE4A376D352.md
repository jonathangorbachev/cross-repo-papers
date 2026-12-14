---
type: paper
provenance: external-literature
paper_id: PPR-DOI-91DDBBE4A376D352
title: "WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?"
authors: ["Alexandre Drouin", "Maxime Gasse", "Massimo Caccia", "Issam H. Laradji", "Manuel Del Verme", "Tom Marty", "Léo Boisvert", "Megh Thakkar", "Quentin Cappart", "David Vazquez", "Nicolas Chapados", "Alexandre Lacoste"]
year: 2024
doi: "10.48550/arxiv.2403.07718"
doi_type: arxiv-repository-doi
arxiv: "2403.07718v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2403.07718"
latest_url: "https://arxiv.org/abs/2403.07718"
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
arxiv_comment: "21 pages, 11 figures, preprint"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "WorkArena"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "6d132ca51f4ed988575cecdbea59c08218d7258ddaa8c7ff6bf6504700dd36e2"
arxiv_abs_html_sha256: "af71c231f26bc1e2072c6dc689892d4ce915e6a8294cefb76a327d0fd8a5bd8e"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# WorkArena: How Capable Are Web Agents at Solving Common Knowledge Work Tasks?

> **Verification boundary:** identity, ordered listed authors, year, current version (`v5`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2403.07718v5` (published 2024-03-12, updated 2024-07-23; live abs label `v5`; primary category `cs.LG`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`WorkArena`).
- **arXiv comment:** 21 pages, 11 figures, preprint
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We study the use of large language model-based agents for interacting with software via web browsers. Unlike prior work, we focus on measuring the agents' ability to perform tasks that span the typical daily work of knowledge workers utilizing enterprise software systems. To this end, we propose WorkArena, a remote-hosted benchmark of 33 tasks based on the widely-used ServiceNow platform. We also introduce BrowserGym, an environment for the design and evaluation of such agents, offering a rich set of actions as well as multimodal observations. Our empirical evaluation reveals that while current agents show promise on WorkArena, there remains a considerable gap towards achieving full task automation. Notably, our analysis uncovers a significant performance disparity between open and closed-source LLMs, highlighting a critical area for future exploration and development in the field.

## Triage summary (abstract-level; NOT full-text audited)

- Stateful enterprise software (ServiceNow) web-agent benchmark with parameterized task templates and backend verification.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
