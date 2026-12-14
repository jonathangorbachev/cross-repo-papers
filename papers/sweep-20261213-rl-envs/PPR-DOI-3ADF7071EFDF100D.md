---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3ADF7071EFDF100D
title: "Crossing the Reward Bridge: Expanding RL with Verifiable Rewards Across Diverse Domains"
authors: ["Yi Su", "Dian Yu", "Linfeng Song", "Juntao Li", "Haitao Mi", "Zhaopeng Tu", "Min Zhang", "Dong Yu"]
year: 2025
doi: "10.48550/arxiv.2503.23829"
doi_type: arxiv-repository-doi
arxiv: "2503.23829v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2503.23829"
latest_url: "https://arxiv.org/abs/2503.23829"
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
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "Crossing the Reward Bridge"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "2b3dda679028394dc8e7f07910493d3f5285951eed0671d502ed22e3fc417256"
arxiv_abs_html_sha256: "54944c6629568eb845e0684f6603f96a4ecf9e53e465ed0f9503886068d7b914"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Crossing the Reward Bridge: Expanding RL with Verifiable Rewards Across Diverse Domains

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2503.23829v2` (published 2025-03-31, updated 2025-04-01; live abs label `v2`; primary category `cs.CL`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`Crossing the Reward Bridge`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reinforcement learning with verifiable rewards (RLVR) has demonstrated significant success in enhancing mathematical reasoning and coding performance of large language models (LLMs), especially when structured reference answers are accessible for verification. However, its extension to broader, less structured domains remains unexplored. In this work, we investigate the effectiveness and scalability of RLVR across diverse real-world domains including medicine, chemistry, psychology, economics, and education, where structured reference answers are typically unavailable. We reveal that binary verification judgments on broad-domain tasks exhibit high consistency across various LLMs provided expert-written reference answers exist. Motivated by this finding, we utilize a generative scoring technique that yields soft, model-based reward signals to overcome limitations posed by binary verifications, especially in free-form, unstructured answer scenarios. We further demonstrate the feasibility of training cross-domain generative reward models using relatively small (7B) LLMs without the need for extensive domain-specific annotation. Through comprehensive experiments, our RLVR framework establishes clear performance gains, significantly outperforming state-of-the-art open-source aligned models such as Qwen2.5-72B and DeepSeek-R1-Distill-Qwen-32B across domains in free-form settings. Our approach notably enhances the robustness, flexibility, and scalability of RLVR, representing a substantial step towards practical reinforcement learning applications in complex, noisy-label scenarios.

## Triage summary (abstract-level; NOT full-text audited)

- Expands RLVR to medicine, chemistry, economics, and education via soft generative reference-checking models.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
