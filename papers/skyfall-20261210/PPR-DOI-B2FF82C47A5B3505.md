---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B2FF82C47A5B3505
title: "Recursive Language Models"
authors: ["Alex L. Zhang", "Tim Kraska", "Omar Khattab"]
year: 2025
doi: "10.48550/arxiv.2512.24601"
doi_type: arxiv-repository-doi
arxiv: "2512.24601v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2512.24601"
latest_url: "https://arxiv.org/abs/2512.24601"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
arxiv_comment: "9 pages, 43 with Appendix"
sweep_id: skyfall-20261210
sweep_group: "Cited on Skyfall Blog"
sweep_topic: "Post-training / Test-time recursive inference"
skyfall_blog_source: "https://skyfall.ai/blog/claude-gpt-arc-agi-vs-business-failure"
review_depth: abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d3a914de64d4951e0c5e42cae760b2b2c5fb5d60b0c774193dc9164f4f8d21d6"
datacite_json_sha256: "8281484d648900f130308731c390a05298407bae51b5cc9bda9a910ec5857f11"
arxiv_abs_html_sha256: "f05a8de5b1661c1b281f75b2eede55f0b38dba97ab7c35c4b370a1b5cde2bfab"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: skyfall-blog-sweep-20261210
sweep_synthesis: "[[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]"
tags: [paper, external-literature, skyfall-20261210, metadata-only]
---

# Recursive Language Models

> **Verification boundary:** identity, ordered listed authors, year, current version, and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: the paper
> full text, tables, figures, methods, and empirical results have **not** been audited for this note. Repository DOI
> establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2512.24601v3` (published 2025-12-31, updated 2026-05-11; live abs label `v3`; primary category `cs.AI`).
- **Canonical DOI:** `10.48550/arxiv.2512.24601` (verified against DataCite JSON and arXiv API).
- **arXiv comment:** 9 pages, 43 with Appendix
- **Skyfall blog context:** `https://skyfall.ai/blog/claude-gpt-arc-agi-vs-business-failure`
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

We study allowing large language models (LLMs) to process arbitrarily long prompts through the lens of inference-time scaling. We propose Recursive Language Models (RLMs), a general inference paradigm that treats long prompts as part of an external environment and allows the LLM to programmatically examine, decompose, and recursively call itself over snippets of the prompt. We find that RLMs can successfully process inputs up to two orders of magnitude beyond model context windows and, even for shorter prompts, dramatically outperform the quality of vanilla frontier LLMs and common long-context and coding scaffolds (e.g., on GPT-5 by a median across the evaluated benchmarks of $26\%$ against compaction, $130\%$ against CodeAct with sub-calls, and $13\%$ against Claude Code) across four diverse long-context tasks while having comparable cost. At a small scale, we post-train the first model around the RLM. Our model, RLM-Qwen3-8B, outperforms the underlying Qwen3-8B model by $28.3\%$ on average and even approaches the quality of vanilla GPT-5 on three long-context tasks. Code is available at https://github.com/alexzhang13/rlm.

## Triage summary (abstract-level; NOT full-text audited)

- Cited in Skyfall's OpenRCT2 blog post analyzing why REPL + recursive-execution LLM architectures succeed on ARC-AGI yet still struggle with long-horizon, risk-sensitive business planning.
- Per the official arXiv abstract, introduces **Recursive Language Models (RLMs)**, a general inference strategy that offloads long prompts into an external environment and lets the LLM programmatically inspect, decompose, and recursively invoke itself over snippets.

## Boundaries and limitations (explicit)

- Abstract-level record only; full text, latency/cost overhead, and empirical tables have **not** been audited for this note.

## Relevance to vault scope

- **Topic lane:** Post-training / Test-time recursive inference
- Highly relevant test-time scaling / recursive execution paradigm; contrasts symbolic REPL decomposition against explicit forward world modeling.
- **Collection index:** [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- **Sweep synthesis:** [[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]
