---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9AB47B2DA0F5A377
title: "VERDI: Single-Call Confidence Estimation for Verification-Based LLM Judges via Decomposed Inference"
authors: ["Jasmine Qi", "Danylo Dantsev", "Muyang Sun"]
year: 2026
doi: "10.48550/arxiv.2605.11334"
doi_type: arxiv-repository-doi
arxiv: "2605.11334v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.11334"
latest_url: "https://arxiv.org/abs/2605.11334"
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
categories: ["cs.LG", "cs.CL", "cs.IR"]
primary_category: "cs.LG"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "VERDI"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "84751d771ee2b0724d015cdb68a0ce22fff9c52f7ef8dcabac48f7d38853fdef"
datacite_json_sha256: "9b529fb91a7e27e916d7e87198dbcceade686b6fe3167019680d15f8c8a9a576"
arxiv_abs_html_sha256: "add5c7399468a951ba1487abf81fd407befb682c06db5d41eb4059bd9097e8ed"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# VERDI: Single-Call Confidence Estimation for Verification-Based LLM Judges via Decomposed Inference

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2605.11334v2` (published 2026-05-11, updated 2026-12-12; live abs label `v2`; primary category `cs.LG`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`VERDI`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

LLM-as-Judge systems are widely deployed for automated evaluation, yet practitioners lack reliable methods to know when a judge's verdict should be trusted. Token log-probabilities, the standard post-hoc confidence signal, are unavailable for many commercial LLMs and, even when accessible, saturate above 0.999 with structured JSON output. We introduce VERDI (VERification-Decomposed Inference), a method that extracts confidence from the reasoning trace a structured judge already produces, with no additional inference calls. VERDI decomposes each verification-style evaluation into sub-checks and derives three structural signals: Step-Verdict Alignment, Claim-Level Margin, and Evidence Grounding Score. We combine them with Platt-scaled logistic regression. On three public benchmarks, VERDI achieves AUROC 0.72-0.91 on GPT-4.1-mini and 0.66-0.80 on GPT-5.4-mini. On Qwen3.5-4B/9B/27B, where answer-token logprobs are anti-calibrated (higher confidence on errors, AUROC 0.32-0.49), VERDI achieves 0.56-0.70. We additionally validate on a production system with eight rubrics (AUROC 0.73-0.88 on factual rubrics), demonstrate cross-model transfer (AUROC 0.66-0.69), and show that a 33M-parameter NLI (Natural Language Inference) model provides a scalable alternative to regex extraction.

## Triage summary (abstract-level; NOT full-text audited)

- Single-call confidence calibration for verification-based LLM judges from sub-check structure, recovering AUROC 0.56-0.70 where Qwen3.5 logprobs are anti-calibrated.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
