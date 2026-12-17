---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9CE1FDAFEC419D0C
title: "Why LLM Routing Is Hard"
authors: ["Lucas Fievet"]
year: 2026
doi: "10.48550/arxiv.2612.26120"
doi_type: arxiv-repository-doi
arxiv: "2612.26120v1"
arxiv_id: "2612.26120"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26120"
latest_url: "https://arxiv.org/abs/2612.26120"
github_repo: null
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C7"
digest_listing_type: "new"
digest_priority: P2
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# Why LLM Routing Is Hard

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26120v1`, published `2026-12-16T08:14:07Z`, updated `2026-12-16T08:14:07Z`).
- Primary category: `cs.LG` | Categories: `cs.LG`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Analyzes finite-sample statistical limits on single-commit LLM routing across apparent, identifiable, and learnable specialization, combining theory with 5,328 scored runs (plus 256 additional initial attempts) of Claude Opus 5.5, GPT-6.1 Sol, Kimi K3.1 Pro, and DeepSeek V4.1 Flash 1017 across 314 tasks from SWE-bench Verified (134), Terminal-Bench 2.0 (80), and SuperGPQA (100). Analytically, two identical models with a 50% pass probability evaluated 10 times per task exhibit 8.81 percentage points (pp) of expected apparent routing gain (still 2.82 pp at 100 repeats, rising to 5.14 pp for four models and 7.10 pp for eight); empirically, virtual DeepSeek copies exhibit up to 5.6 pp artificial gain on Terminal-Bench and 5.7 pp on SuperGPQA (removed on average by the paper's unbiased noise-corrected specialization energy estimator), initially measured GPT–DeepSeek gaps of at least 50 pp shrink by 30–48% on fresh attempts, and independently scored same-task gains (0.9 to 5.3 pp) have no reported 95% group-bootstrap interval strictly above zero. Under fixed budgets, larger pools can degrade routing (on SuperGPQA with 4 total selection attempts/question, all four models score 79.7%, −0.7 pp vs. static Opus at 80.4%, below every two-model pair at +0.9 to +1.4 pp), regret-aware adaptive allocation gains at most 0.4 pp over uniform sampling on coding tasks (within ~1.1 pp replay SD; 3.77 vs. 3.66 pp at 128 attempts), and none of four TF-IDF text routers beats static selection on 58 held-out test tasks (25 SWE-bench, 13 Terminal-Bench, 20 SuperGPQA; 0.0 to −2.7 pp on SWE-bench, 0.0 to −20.5 pp on Terminal-Bench, 0.0 pp on SuperGPQA) despite positive same-task estimates (+5.0, +8.3, +2.5 pp) and retrospective matched-quality cost savings (82.4%, 12.0%, 77.6%); in an analytical 500-task production model (10 pp gap, 10% exploration, 80% recovery), 821,000 required requests fall to 82,000 with 50 perfect clusters, rise to 157,000 at 5% cross-specialist error, and diverge at 10% error.
- **Relevance & boundary:** Important for benchmark and evaluation methodology in agentic RL because it quantifies how finite-repeat pass/fail evaluations manufacture illusory model specialization and inflate naive oracle baselines, motivating disjoint re-scoring, noise-corrected gap statistics, regret-weighted allocation, and richer task/codebase context beyond raw prompts. Verified boundaries: released as a preliminary working paper ('not fully polished draft') on small, partially saturated benchmarks with few independent held-out groups (3, 4, and 10) and simple TF-IDF routers using restricted Terminal-Bench metadata (not full instructions), preventing attribution of negative transfer among data scarcity, representation quality, and missing context; it also excludes multi-attempt/model-switching policies, assumes stationary independent runs, and notes aggregate test solve counts were visible before freezing (reportedly unused in tuning).

### Verbatim anchors (checked against extracted PDF text)

> "Two identical models with a 50% success probability, evaluated independently ten times per model and task, exhibit 8.81 percentage points of expected apparent routing gain despite having no genuine advantage from routing."

> "None of four learned text-based routers outperforms static selection on 58 held-out tasks, despite positive same-task gains."

## Author abstract (official arXiv API)

Learning to route between language models seems straightforward: evaluate their capabilities, identify their strengths, and train a router. We study three statistical barriers through repeated evaluations on SWE-bench Verified, Terminal-Bench 2.0 and SuperGPQA. Apparent specialization. Two identical models with a 50% success probability, evaluated independently ten times per model and task, exhibit 8.81 percentage points of expected apparent routing gain despite having no genuine routing advantage. We introduce noise-corrected specialization measures. On coding benchmarks, these estimates are closer to fresh estimates, and independently scored gains are much smaller than naive estimates suggest. Identifiable specialization. Adding models can hurt routing under a finite evaluation budget, and the hardest comparisons are often the least consequential. We derive evaluation allocations that prioritize minimizing routing regret. Adaptive allocation yields only modest improvements over uniform sampling in our coding experiments. Learnable specialization. Knowing task winners does not guarantee that they can be predicted from incoming requests. We characterize the limits imposed by observable task information. None of four text-based routers outperforms static selection on 58 held-out tasks, despite positive same-task gains. Our production model shows how imperfect task recognition reduces recoverable gain and increases data requirements. Estimated same-task cost savings at comparable observed quality vary substantially across benchmarks. For coding agents, these findings motivate complementing request context with task context to make consequential model differences more recognizable.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26120
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26120v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26120
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
