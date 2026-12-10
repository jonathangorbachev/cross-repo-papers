---
type: paper
provenance: external-literature
paper_id: PPR-DOI-300D8657EFD7AD0C
title: "SCOPE: Language Models as One-Time Teacher for Hierarchical Planning in Text Environments"
authors: ["Haoye Lu", "Pavan Seshadri", "Kaheer Suleman"]
year: 2025
doi: "10.48550/arxiv.2512.09897"
doi_type: arxiv-repository-doi
arxiv: "2512.09897v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2512.09897"
latest_url: "https://arxiv.org/abs/2512.09897"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-first-party-sweep-extraction
scientific_claim_eligibility: not-assessed
publication_status: arxiv-preprint
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
sweep_id: skyfall-20261210
sweep_group: "Skyfall AI"
sweep_topic: "Post-training / Hierarchical planning"
skyfall_blog_source: "https://skyfall.ai/blog/scope-hierarchical-planner-55x-faster-than-llms"
review_depth: full-text-extracted-in-memory-by-first-party-sweep
arxiv_api_bytes_sha256: "d3a914de64d4951e0c5e42cae760b2b2c5fb5d60b0c774193dc9164f4f8d21d6"
datacite_json_sha256: "a7815f6b5db2f2e559f9f35c5584236a38ec106c8d98916efa629a78865a6d24"
arxiv_abs_html_sha256: "950802f6b2227eaca3fa5c8faf4c0ff5905a6e7a6446762d12d087c22a75806b"
extracted_full_text_sha256: "0b9d4164d86bbaa7ca6feb43571fa6b0606b6b7304995a20643afb5ea8027ddd"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: skyfall-blog-sweep-20261210
sweep_synthesis: "[[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]"
tags: [paper, external-literature, skyfall-20261210, full-text-extracted]
---

# SCOPE: Language Models as One-Time Teacher for Hierarchical Planning in Text Environments

> **Verification boundary:** identity, ordered listed authors, year, current version, and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). Key findings below were extracted by a first-party
> in-memory `pdftotext` read of the current arXiv version (no PDF stored on disk). No experiments or proofs were
> independently reproduced, and repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2512.09897v1` (published 2025-12-10, updated 2025-12-10; live abs label `v1`; primary category `cs.AI`).
- **Canonical DOI:** `10.48550/arxiv.2512.09897` (verified against DataCite JSON and arXiv API).
- **Skyfall blog context:** `https://skyfall.ai/blog/scope-hierarchical-planner-55x-faster-than-llms`
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Long-term planning in complex, text-based environments presents significant challenges due to open-ended action spaces, ambiguous observations, and sparse feedback. Recent research suggests that large language models (LLMs) encode rich semantic knowledge about the world, which can be valuable for guiding agents in high-level reasoning and planning across both embodied and purely textual settings. However, existing approaches often depend heavily on querying LLMs during training and inference, making them computationally expensive and difficult to deploy efficiently. In addition, these methods typically employ a pretrained, unaltered LLM whose parameters remain fixed throughout training, providing no opportunity for adaptation to the target task. To address these limitations, we introduce SCOPE (Subgoal-COnditioned Pretraining for Efficient planning), a one-shot hierarchical planner that leverages LLM-generated subgoals only at initialization to pretrain a lightweight student model. Unlike prior approaches that distill LLM knowledge by repeatedly prompting the model to adaptively generate subgoals during training, our method derives subgoals directly from example trajectories. This design removes the need for repeated LLM queries, significantly improving efficiency, though at the cost of reduced explainability and potentially suboptimal subgoals. Despite their suboptimality, our results on the TextCraft environment show that LLM-generated subgoals can still serve as a strong starting point for hierarchical goal decomposition in text-based planning tasks. Compared to the LLM-based hierarchical agent ADaPT (Prasad et al., 2024), which achieves a 0.52 success rate, our method reaches 0.56 and reduces inference time from 164.4 seconds to just 3.0 seconds.

## Key findings (first-party full-text extraction; NOT reproduced)

- Proposes **SCOPE** (Subgoal-COnditioned Pretraining for Efficient planning), a hierarchical planning framework that queries an LLM **only once at initialization** to extract subgoal sequences directly from suboptimal demonstration trajectories, pretraining a lightweight student planner via weighted negative log-likelihood before refining it with RL using a world model.
- Eliminates repeated LLM calls during both RL training and test-time inference, avoiding the API latency and frozen-parameter limitations of iterative LLM-in-the-loop planners.
- On the **TextCraft** text-based planning benchmark, SCOPE achieves a **0.56** success rate vs **0.52** for the LLM-based hierarchical planner ADaPT (Prasad et al., 2024), while cutting average episode inference time from **164.4 seconds** (ADaPT on GPT-3.5 API under ideal network conditions) to **3.0 seconds** on a single NVIDIA A10 GPU (~54.8× speedup).

## Boundaries and limitations (explicit)

- Empirical evaluation is confined to the TextCraft text-crafting environment; generalization to open-ended multi-modal or non-stationary enterprise domains is not established in this paper.
- Authors explicitly note that one-time offline subgoal extraction produces suboptimal subgoals and reduces explainability compared to interactive LLM subgoal prompting.
- First-party full-text extraction performed in memory from arXiv v1 (`92,441` extracted characters); no experiment was reproduced here.

## Relevance to vault scope

- **Topic lane:** Post-training / Hierarchical planning
- Relevant to post-training and distillation of planning priors: shows that imperfect one-shot LLM subgoal priors can bootstrap a small trainable student refined via world-model RL to beat a much larger frozen LLM planner at a fraction of inference latency.
- **Collection index:** [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- **Sweep synthesis:** [[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]
