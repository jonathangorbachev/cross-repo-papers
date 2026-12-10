---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E9A8AD9D594AE126
title: "Reasoning Under Uncertainty: Exploring Probabilistic Reasoning Capabilities of LLMs"
authors: ["Mobina Pournemat", "Keivan Rezaei", "Gaurang Sriramanan", "Arman Zarei", "Jiaxiang Fu", "Yang Wang", "Hamid Eghbalzadeh", "Soheil Feizi"]
year: 2025
doi: "10.48550/arxiv.2509.10739"
doi_type: arxiv-repository-doi
arxiv: "2509.10739v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2509.10739"
latest_url: "https://arxiv.org/abs/2509.10739"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
arxiv_comment: "27 pages, 4 figures"
sweep_id: skyfall-20261210
sweep_group: "Cited on Skyfall Blog"
sweep_topic: "Model dynamics and physics / Probabilistic reasoning in LLMs"
skyfall_blog_source: "https://skyfall.ai/blog/building-the-foundations-of-an-ai-ceo"
review_depth: abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d3a914de64d4951e0c5e42cae760b2b2c5fb5d60b0c774193dc9164f4f8d21d6"
datacite_json_sha256: "f3efba6825a6d3424f26dccf3db88da92efd40f1bcd9e8f539804b5f58b8ca05"
arxiv_abs_html_sha256: "4ca33f2fdefbc09fad805cccca1262ad6642d35b47c4e3a413e5ccf31702f72d"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: skyfall-blog-sweep-20261210
sweep_synthesis: "[[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]"
tags: [paper, external-literature, skyfall-20261210, metadata-only]
---

# Reasoning Under Uncertainty: Exploring Probabilistic Reasoning Capabilities of LLMs

> **Verification boundary:** identity, ordered listed authors, year, current version, and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: the paper
> full text, tables, figures, methods, and empirical results have **not** been audited for this note. Repository DOI
> establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2509.10739v2` (published 2025-09-12, updated 2025-09-26; live abs label `v2`; primary category `cs.CL`).
- **Canonical DOI:** `10.48550/arxiv.2509.10739` (verified against DataCite JSON and arXiv API).
- **arXiv comment:** 27 pages, 4 figures
- **Skyfall blog context:** `https://skyfall.ai/blog/building-the-foundations-of-an-ai-ceo`
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Despite widespread success in language understanding and generation, large language models (LLMs) exhibit unclear and often inconsistent behavior when faced with tasks that require probabilistic reasoning. In this work, we present the first comprehensive study of the reasoning capabilities of LLMs over explicit discrete probability distributions. Given observations from a probability distribution, we evaluate models on three carefully designed tasks, mode identification, maximum likelihood estimation, and sample generation, by prompting them to provide responses to queries about either the joint distribution or its conditionals. These tasks thus probe a range of probabilistic skills, including frequency analysis, marginalization, and generative behavior. Through comprehensive empirical evaluations, we demonstrate that there exists a clear performance gap between smaller and larger models, with the latter demonstrating stronger inference and surprising capabilities in sample generation. Furthermore, our investigations reveal notable limitations, including sensitivity to variations in the notation utilized to represent probabilistic outcomes and performance degradation of over 60% as context length increases. Together, our results provide a detailed understanding of the probabilistic reasoning abilities of LLMs and identify key directions for future improvement.

## Triage summary (abstract-level; NOT full-text audited)

- Cited in Skyfall's MAPs (`AI CEO`) blog post to motivate why frontier LLMs struggle to maintain calibrated probabilistic beliefs under stochastic business transitions.
- Per the official arXiv abstract, evaluates the probabilistic reasoning capabilities of LLMs under uncertainty across structured probabilistic inference tasks.

## Boundaries and limitations (explicit)

- Abstract-level record only; full text, benchmarks, and model-by-model tables have **not** been audited for this note.

## Relevance to vault scope

- **Topic lane:** Model dynamics and physics / Probabilistic reasoning in LLMs
- Directly relevant to uncertainty calibration and stochastic world modeling in LLMs.
- **Collection index:** [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- **Sweep synthesis:** [[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]
