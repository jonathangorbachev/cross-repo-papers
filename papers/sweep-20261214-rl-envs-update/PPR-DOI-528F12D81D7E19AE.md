---
type: paper
provenance: external-literature
paper_id: PPR-DOI-528F12D81D7E19AE
title: "BotzoneBench: Calibrated External Anchors for Evaluating LLM Strategic Agents"
authors: ["Lingfeng Li", "Yunlong Lu", "Yuefei Zhang", "Jingyu Yao", "Yixin Zhu", "Keyuan Chen", "Yongyi Wang", "Qirui Zheng", "Xionghui Yang", "Wenxin Li"]
year: 2026
doi: "10.48550/arxiv.2602.13214"
doi_type: arxiv-repository-doi
arxiv: "2602.13214v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2602.13214"
latest_url: "https://arxiv.org/abs/2602.13214"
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
github_repos: ["https://github.com/AMysteriousBeing/BotzoneBench"]
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "BotzoneBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "09eb70a8c635a1e0c61862aad0863b00d362be80bc9002c46de940805293335b"
arxiv_abs_html_sha256: "7fa4b1dc4416da13c6b7bab79cb50d20e51860f27273dc6cd9f3898f7591edff"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# BotzoneBench: Calibrated External Anchors for Evaluating LLM Strategic Agents

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2602.13214v2` (published 2026-01-22, updated 2026-12-11; live abs label `v2`; primary category `cs.AI`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`BotzoneBench`).
- **Official GitHub repo (HTTP 200 verified 2026-12-14):** [https://github.com/AMysteriousBeing/BotzoneBench](https://github.com/AMysteriousBeing/BotzoneBench)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Large Language Models (LLMs) are increasingly used as interactive agents, but evaluating their strategic decision-making remains difficult: static benchmarks do not capture multi-step interaction, while closed-pool LLM -vs-LLM tournaments yield relative rankings that change whenever the model pool changes. We introduce BotzoneBench, an anchored evaluation framework for LLM-based strategic agents. BotzoneBench converts Botzone's public competitive game-AI ecosystem into calibrated external reference policies: graded non-LLM game bots serve as stable opponents against which new LLMs can be evaluated with cost linear in the number of tested models. Across eight games spanning deterministic perfect-information board games and stochastic imperfect-information card games, we evaluate five flagship models and three Qwen3 variants, producing 6,507 games and 177,109 state-action records with model reasoning traces. We validate the anchor system using construction-time adjacent-level calibration records, leave-one-anchor-out robustness checks, per-anchor win-rate spread analyses, and a small Reversi LLM-vs-LLM tournament sanity check whose direct-play ranking matches anchored ratings. The contribution is not fixed-opponent evaluation by itself, but a validated protocol for turning a public competitive bot ecosystem into a graded, reusable ladder of external anchors for longitudinal strategic-agent evaluation.

## Triage summary (abstract-level; NOT full-text audited)

- Calibrated external-anchor evaluation protocol turning Botzone's graded non-LLM game bots into stable linear-cost opponents across 8 strategic games.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
