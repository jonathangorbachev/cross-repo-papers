---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FDEE9DCB5E21BD67
title: "SWE-Factory: Your Automated Factory for Issue Resolution Training Data and Evaluation Benchmarks"
authors: ["Lianghong Guo", "Yanlin Wang", "Caihua Li", "Wei Tao", "Pengyu Yang", "Jiachi Chen", "Haoyu Song", "Duyu Tang", "Zibin Zheng"]
year: 2025
doi: "10.48550/arxiv.2506.10954"
doi_type: arxiv-repository-doi
arxiv: "2506.10954v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2506.10954"
latest_url: "https://arxiv.org/abs/2506.10954"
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
categories: ["cs.SE", "cs.AI"]
primary_category: "cs.SE"
arxiv_comment: "To appear at FSE'2026"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "SWE-Factory"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2546986752e81db6292a12730cd5cac5abe32b7aa937247aa74c5590ec698439"
datacite_json_sha256: "6ba1f80aea6111a2e2f154be5be39fbaecc3b3d93164a480c2d794231a371b38"
arxiv_abs_html_sha256: "d9f7787c5f1932e87efa0e383998646fdcc8beed76ef177d7230055c4e25c204"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# SWE-Factory: Your Automated Factory for Issue Resolution Training Data and Evaluation Benchmarks

> **Verification boundary:** identity, ordered listed authors, year, current version (`v3`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2506.10954v3` (published 2025-06-12, updated 2026-01-05; live abs label `v3`; primary category `cs.SE`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`SWE-Factory`).
- **arXiv comment:** To appear at FSE'2026
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Constructing large-scale datasets for the GitHub issue resolution task is crucial for both training and evaluating the software engineering capabilities of Large Language Models (LLMs). However, the existing GitHub issue resolution data construction pipeline is challenging and labor-intensive. We identify three key limitations in existing pipelines: (1) test patches collected often omit binary file changes; (2) the manual construction of evaluation environments is labor-intensive; and (3) the fail2pass validation phase requires manual inspection of test logs and writing custom parsing code to extract test status from logs. In this paper, we propose SWE-Factory, a fully automated issue resolution data construction pipeline, to resolve these limitations. First, our pipeline automatically recovers missing binary test files and ensures the correctness of test patches. Second, we introduce SWE-Builder, a LLM-based multi-agent system that automates evaluation environment construction. Third, we introduce a standardized, exit-code-based log parsing method to automatically extract test status, enabling a fully automated fail2pass validation. Experiments on 671 real-world GitHub issues across four programming languages show that our method can effectively construct valid evaluation environments for GitHub issues at a reasonable cost. For example, with GPT-4.1 mini, our SWE-Builder constructs 337 valid task instances out of 671 issues, at $0.047 per instance. Our ablation study further shows the effectiveness of different components of SWE-Builder. We also demonstrate through manual inspection that our exit-code-based fail2pass validation method is highly accurate, achieving an F1 score of 0.99. Additionally, we conduct an exploratory experiment to investigate whether we can use SWE-Factory to enhance models' software engineering ability.

## Triage summary (abstract-level; NOT full-text audited)

- Automated multi-agent Docker factory (SWE-Builder) with environment memory pool and standardized fail-to-pass test validation.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
