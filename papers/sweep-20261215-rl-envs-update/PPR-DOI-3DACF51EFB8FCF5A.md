---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3DACF51EFB8FCF5A
title: "Resource-Constrained Sampling for Long-Tailed Multi-Domain RLVR"
authors: ["An Li", "Xuan-Zheng Lin", "Min-Ling Zhang", "Tong Wei"]
year: 2026
doi: "10.48550/arxiv.2612.22677"
doi_type: arxiv-repository-doi
arxiv: "2612.22677v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.22677"
latest_url: "https://arxiv.org/abs/2612.22677"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C3: Self-Play, Curriculum & UED"
short_label: "RLRS"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "ad6b5eabd47858a38a26ec424065fcbb9dfeb0f5f6f2c6d77dc58d8a87d0689e"
datacite_json_sha256: "7abdd961920470141e3f8246352696d2e4fefb6cc8926a939070c56afe38330a"
arxiv_abs_html_sha256: "9a18df9ce65ac774752f55f3e0664f9c5b212bcdd473a997075199dcfa22891f"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Resource-Constrained Sampling for Long-Tailed Multi-Domain RLVR

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.22677v1` (published 2026-12-14, updated 2026-12-14; live abs label `v1`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C3: Self-Play, Curriculum & UED (`RLRS`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

This paper studies training resource allocation in long-tailed multi-domain reinforcement learning with verifiable rewards (RLVR) for vision-language tasks. To guide allocation between data-rich head domains and data-scarce tail domains, we characterize each domain's response to prompt diversity and continued optimization through controlled single-domain experiments. Some domains achieve most of their gains with few distinct prompts and limited optimization, while others benefit from greater diversity and continued training. Sampling domains in proportion to their size or with equal probability overlooks these differences in learning potential. We introduce Reinforcement Learning with Resource-constrained Sampling (RLRS), a simple but effective approach that allocates training resources according to online estimates of domain learning potential. Within each selected domain, RLRS estimates prompt utility from mean absolute rollout advantages and samples higher-utility prompts more frequently. Because prompt reuse varies across domains, these estimates are based on different numbers of rollout observations. As utility estimates within a domain become more reliable on average, RLRS strengthens prompt prioritization. Experiments on visual question-answering tasks under long-tailed multi-domain training show consistent gains in overall accuracy over strong curriculum baselines.

## Triage summary (abstract-level; NOT full-text audited)

- Allocates multi-domain RLVR budgets via online estimates of domain learning potential and mean-absolute-advantage prompt utility.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
