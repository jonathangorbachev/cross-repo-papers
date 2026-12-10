---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B6371D6C4E0B341D
title: "World of Workflows: A Benchmark for Bringing World Models to Enterprise Systems"
authors: ["Lakshya Gupta", "Litao Li", "Yizhe Liu", "Sriram Ganapathi Subramanian", "Kaheer Suleman", "Zichen Zhang", "Haoye Lu", "Sumit Pasupalak"]
year: 2026
doi: "10.48550/arxiv.2601.22130"
doi_type: arxiv-repository-doi
arxiv: "2601.22130v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2601.22130"
latest_url: "https://arxiv.org/abs/2601.22130"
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
categories: ["cs.AI", "cs.SE"]
primary_category: "cs.AI"
sweep_id: skyfall-20261210
sweep_group: "Skyfall AI (User-Nominated)"
sweep_topic: "AI safety and alignment / World models"
skyfall_blog_source: "https://skyfall.ai/blog/wow-bridging-ai-safety-gap-in-enterprises-via-world-models"
review_depth: full-text-extracted-in-memory-by-first-party-sweep
arxiv_api_bytes_sha256: "d3a914de64d4951e0c5e42cae760b2b2c5fb5d60b0c774193dc9164f4f8d21d6"
datacite_json_sha256: "603936e5ccc2207d1c0476208e26945244339404be8ae82271302020637367f5"
arxiv_abs_html_sha256: "cddba2c314a96c8dd7d70af82e1ced377f6e5933a498a6263cb5e38ac8d24d47"
extracted_full_text_sha256: "06f17e240d41abf6b926f6ae7589e83add3e9b7cc8bd154f6548c5ab22b4ff09"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-and-skyfall-blog-sweep-20261210
sweep_synthesis: "[[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]"
tags: [paper, external-literature, skyfall-20261210, full-text-extracted]
---

# World of Workflows: A Benchmark for Bringing World Models to Enterprise Systems

> **Verification boundary:** identity, ordered listed authors, year, current version, and landing page were
> re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page
> (exact title, ordered authors, DOI, and landing URL match). Key findings below were extracted by a first-party
> in-memory `pdftotext` read of the current arXiv version (no PDF stored on disk). No experiments or proofs were
> independently reproduced, and repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2601.22130v2` (published 2026-01-29, updated 2026-02-10; live abs label `v2`; primary category `cs.AI`).
- **Canonical DOI:** `10.48550/arxiv.2601.22130` (verified against DataCite JSON and arXiv API).
- **Reported code repository:** https://github.com/Skyfall-Research/world-of-workflows
- **Skyfall blog context:** `https://skyfall.ai/blog/wow-bridging-ai-safety-gap-in-enterprises-via-world-models`
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Frontier large language models (LLMs) excel as autonomous agents in many domains, yet they remain untested in complex enterprise systems where hidden workflows create cascading effects across interconnected databases. Existing enterprise benchmarks evaluate surface-level agentic task completion similar to general consumer benchmarks, ignoring true challenges in enterprises, such as limited observability, large database state, and hidden workflows with cascading side effects. We introduce World of Workflows (WoW), a realistic ServiceNow-based environment incorporating 4,000+ business rules and 55 active workflows embedded in the system, alongside WoW-bench, a benchmark of 234 tasks evaluating constrained agentic task completion and enterprise dynamics modeling capabilities. We reveal two major takeaways: (1) Frontier LLMs suffer from dynamics blindness, consistently failing to predict the invisible, cascading side effects of their actions, which leads to silent constraint violations, and (2) reliability in opaque systems requires grounded world modeling, where agents must mentally simulate hidden state transitions to bridge the observability gap when high-fidelity feedback is unavailable. For reliable and useful enterprise agents, WoW motivates a new paradigm to explicitly learn system dynamics. We release our GitHub for setting up and evaluating WoW.

## Key findings (first-party full-text extraction; NOT reproduced)

- Introduces **World of Workflows (WoW)**, a ServiceNow developer-instance enterprise environment with **4,000+ business rules** and **55 active workflows** spanning user, incident, asset, knowledge-base, catalog, and expense management via MCP tools, paired with **WoW-bench** (**234 tasks** across autonomous task completion, data-level constraint understanding, dynamics prediction, and tool prediction).
- Evaluates frontier LLMs under two observability regimes — standard tool responses (`O_tool`) vs table-audit visibility (`O_audit`) — showing that constrained reliability (`TSRUC`) collapses near zero without audit visibility (Table 2): GPT-5.1 drops from `32%` TSR / `14%` TSRUC (`$0.41`/task) with `O_audit` to `22%` TSR / `2%` TSRUC (`$0.14`/task) with `O_tool`; Gemini-3-Pro drops from `42%`/`16%` (`$0.64`) to `38%`/`6%` (`$0.41`); Sonnet-4.5 from `58%`/`30%` (`$3.60`) to `32%`/`4%` (`$1.79`); Opus-4.5 from `36%`/`14%` (`$5.00`) to `26%`/`8%` (`$3.08`).
- On explicit world-modeling sub-tasks (Audit Prediction and Action Prediction), all tested frontier LLMs score `<30%` accuracy (Figure 3), with near-zero accuracy on full-state prediction because models systematically under-predict cascading side-effect audits (e.g., `Create Incident` silently updating `metric_instance`).
- Categorizes failures into three structural gaps: **Representation Gap** (`73.5%` of errors stem from conflating human-readable names with unique symbolic identifiers such as `username` vs `sys_id`), **Dynamics Gap** (absence of an explicit forward transition model), and **Causal Gap** (greedy single-step planning that fails multi-hop causal rollout such as `Action -> Workflow A -> Workflow B -> Violation`).

## Boundaries and limitations (explicit)

- Environment is instantiated on a ServiceNow developer sandbox with mock data and 234 authored tasks; transfer to live heterogeneous multi-SaaS production enterprises is motivated rather than directly measured.
- Evaluates prompting-based frontier LLM agents (`O_tool` / `O_audit`) rather than training or benchmarking a learned enterprise world model that solves WoW-bench.
- First-party full-text extraction performed in memory from arXiv v2 (`67,873` extracted characters); no code or benchmark run was reproduced here.

## Relevance to vault scope

- **Topic lane:** AI safety and alignment / World models
- Directly anchors the safety & world-modeling theme: demonstrates quantitatively that reactive tool-calling LLMs suffer silent multi-hop constraint violations under partial observability (`2–8%` TSRUC under `O_tool`), motivating grounded forward transition models before production action execution.
- **Collection index:** [[papers/skyfall-20261210/README|Skyfall AI blog & nominated papers collection (2026-12-10)]]
- **Sweep synthesis:** [[syntheses/skyfall-20261210/SYN-SKYFALL-WORLD-MODELS-AND-CONTINUAL-RL-20261210|Skyfall AI blog & world-model sweep synthesis (2026-12-10)]]
