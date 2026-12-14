---
type: paper
provenance: external-literature
paper_id: PPR-DOI-60556D4FDC50ACEB
title: "The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason"
authors: ["Shanchao Liang", "Spandan Garg", "Roshanak Zilouchian Moghaddam"]
year: 2025
doi: "10.48550/arxiv.2506.12286"
doi_type: arxiv-repository-doi
arxiv: "2506.12286v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2506.12286"
latest_url: "https://arxiv.org/abs/2506.12286"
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
categories: ["cs.AI", "cs.SE"]
primary_category: "cs.AI"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "The SWE-Bench Illusion"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "b7a292c09463b003439916b13a2a9771da42e2cbd8e4e81c4ccaf40f78b3701b"
arxiv_abs_html_sha256: "3a1528761a257b160a9f113241b2b8cf96f1c9d916a5d0f0f2ca543b6c6f73d8"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# The SWE-Bench Illusion: When State-of-the-Art LLMs Remember Instead of Reason

> **Verification boundary:** identity, ordered listed authors, year, current version (`v4`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2506.12286v4` (published 2025-06-14, updated 2025-12-01; live abs label `v4`; primary category `cs.AI`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`The SWE-Bench Illusion`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

As large language models (LLMs) become increasingly capable and widely adopted, benchmarks play a central role in assessing their practical utility. For example, SWE-Bench Verified has emerged as a critical benchmark for evaluating LLMs' software engineering abilities, particularly their aptitude for resolving real-world GitHub issues. Recent LLMs show impressive performance on SWE-Bench, leading to optimism about their capacity for complex coding tasks. However, current evaluation protocols may overstate these models' true capabilities. It is crucial to distinguish LLMs' generalizable problem-solving ability and other learned artifacts. In this work, we introduce two diagnostic tasks: file path identification from issue descriptions alone and ground truth function reproduction with only the current file context and issue description to probe models' underlying knowledge. We present empirical evidence that performance gains on SWE-Bench-Verified may be partially driven by memorization rather than genuine problem-solving. We show that state-of-the-art models achieve up to 76% accuracy in identifying buggy file paths using only issue descriptions, without access to repository structure. This performance is merely up to 53% on tasks from repositories not included in SWE-Bench, pointing to possible data contamination or memorization. Similar patterns are also observed for the function reproduction task, where the verbatim similarity is much higher on SWE-Bench Verified than on other similar coding benchmarks (up to 35% consecutive 5-gram accuracy on SWE-Bench Verified and Full, but only up to 18% for tasks in other benchmarks). These findings raise concerns about the validity of existing results and underscore the need for more robust, contamination-resistant benchmarks to reliably evaluate LLMs' coding abilities.

## Triage summary (abstract-level; NOT full-text audited)

- Exposes pretraining memorization where LLMs localize buggy SWE-bench files without repository context.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
