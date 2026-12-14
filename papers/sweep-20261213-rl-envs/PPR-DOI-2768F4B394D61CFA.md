---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2768F4B394D61CFA
title: "Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests"
authors: ["Ibne Farabi Shihab", "Sanjeda Akter", "Anuj Sharma"]
year: 2025
doi: "10.48550/arxiv.2507.05619"
doi_type: arxiv-repository-doi
arxiv: "2507.05619v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2507.05619"
latest_url: "https://arxiv.org/abs/2507.05619"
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
categories: ["cs.LG", "cs.SE"]
primary_category: "cs.LG"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "Evaluator Stress Tests (EST)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "2e3e7117b1046a713c993953a8b98c0b1440d31f812c8c39f9a79ab1d5e43786"
arxiv_abs_html_sha256: "42d6806d8d0a5a23e5767fc6a9042fccf4e859b5d6c6d970852e2abcad3839f8"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Detecting Proxy Gaming in RL and LLM Alignment via Evaluator Stress Tests

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2507.05619v2` (published 2025-07-08, updated 2026-01-04; live abs label `v2`; primary category `cs.LG`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`Evaluator Stress Tests (EST)`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Proxy optimization, where AI systems exploit evaluator weaknesses rather than improve intended objectives, threatens both reinforcement learning (reward hacking) and LLM alignment (evaluator gaming). We introduce the Evaluator Stress Test (EST), an invariance-based framework that detects proxy gaming by separating exploitable sensitivity (e.g., formatting artifacts, physics bugs) from content-driven improvements using controlled perturbations with semantic validity audits. We validate EST across both domains. In RL, across 15 environments and 5 algorithms (2,156 expert-annotated episodes), EST achieves 78.4% precision and 81.7% recall. In LLM alignment, across 4 tasks, 2 model scales, 2 training methods, and 2 judges (1,200 human-annotated instances), EST achieves 74.2% precision and 78.6% recall, with early warning signals that precede quality decline. Cross-domain analysis shows that proxy-true correlation tracking transfers directly between domains, while perturbation design requires domain adaptation. Closed-loop mitigation improves human win-rate by 8.3 points (LLM) and reduces hacking by 54.6% (RL). We release benchmarks for both domains: 2,156 RL episodes and 1,200 LLM instances.

## Triage summary (abstract-level; NOT full-text audited)

- Pre-flight invariance perturbations and semantic validity audits catching verifier proxy-gaming loopholes before RL.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
