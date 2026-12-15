---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5FF8899DB4F9E266
title: "LUA: Functional Alignment of Large Code Models with Streaming Unit Tests"
authors: ["Jaewoo Jeong", "Sangdon Park"]
year: 2026
doi: "10.48550/arxiv.2612.21273"
doi_type: arxiv-repository-doi
arxiv: "2612.21273v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21273"
latest_url: "https://arxiv.org/abs/2612.21273"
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
categories: ["cs.SE", "cs.LG"]
primary_category: "cs.SE"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "LUA"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "2e2398e2a83c1af6de5a187ad6ce7a5e8e4df5c3d884c85d2e352c35201c6634"
datacite_json_sha256: "cb8878b2fc857779f78b2b7d3faf26d3f1e59c2daf149ff8e7855642d1994a6b"
arxiv_abs_html_sha256: "fd2895090c0c839d5a79eadf51f78360323877374496a4a8d5f263b6c65027ef"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# LUA: Functional Alignment of Large Code Models with Streaming Unit Tests

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.21273v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.SE`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`LUA`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Large code models (LCMs) have shown strong performance in solving practical software engineering tasks. However, the generated code may not fully align with the user's specification, motivating further alignment steps through reinforcement learning (RL) based finetuning. Recent RL-based finetuning methods for LCMs exploit code-specific properties, particularly the executable property, by using feedback from unit test executions. Yet, existing methods use a limited set of unit tests. In this paper, we investigate how to effectively leverage a large number of unit tests by rethinking curriculum learning as a unit test selection problem. Whilst prior work has applied curriculum learning to order training problems by difficulty, we utilize it to identify informative unit tests from a large continuously generated pool. To this end, we propose a lightweight test-difficulty learning layer that estimates the informativeness of individual unit tests, together with an adaptive decoding strategy that selects the tests according to the learned informativeness scores. In particular, we study the scaling behavior of unit-test feedback, the efficiency of test selection, and the need for adaptive selection as the informativeness changes during training. We find that simply executing more tests increases computation cost without necessarily improving performance. In contrast, our adaptive selector effectively tracks informative tests from a continuously generated pool, achieving better downstream performance at a lower computational cost. Experiments across diverse LCMs and multiple benchmarks demonstrate that our method effectively leverages a large number of unit tests and consistently improves coding performance over standard reinforcement learning based finetuning.

## Triage summary (abstract-level; NOT full-text audited)

- Rethinks code-RL curriculum as adaptive test selection from streaming unit-test pools via a lightweight test-difficulty estimator.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
