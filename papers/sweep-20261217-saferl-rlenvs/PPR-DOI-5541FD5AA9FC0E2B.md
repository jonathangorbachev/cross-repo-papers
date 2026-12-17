---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5541FD5AA9FC0E2B
title: "A Self-Improving Rubric-Generation Agent for Machine Learning Paper Reproduction"
authors: ["Zheng Zhang", "Dewei Feng", "Kefei Wang", "Ruijie Xi", "Xiaoshan Lin", "Balakrishnan Varadarajan"]
year: 2026
doi: "10.48550/arxiv.2612.25198"
doi_type: arxiv-repository-doi
arxiv: "2612.25198v1"
arxiv_id: "2612.25198"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25198"
latest_url: "https://arxiv.org/abs/2612.25198"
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
categories: ["cs.AI", "cs.LG", "cs.SE"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C5"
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

# A Self-Improving Rubric-Generation Agent for Machine Learning Paper Reproduction

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25198v1`, published `2026-10-14T21:52:53Z`, updated `2026-10-14T21:52:53Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.LG, cs.SE`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C5` | **Priority:** `P2` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** Formulates ML paper-reproduction rubric authoring as validation-gated meta-agent prompt optimization with fixed model weights (Claude Opus 4.8 for rubric generation, policy editing, and submission grading; Claude Sonnet 5 for source-only manifest extraction and coverage judging), updating a single-pass generator over 30 rounds on PaperBench papers 1–10 only when composite utility U(θ) = −MAE(θ) + 0.25 C(θ) + 0.10 A(θ) improves by more than 0.005. Four revisions are accepted (rounds 1, 5, 7, and 22), raising development utility from 0.0686 to 0.2183 and reducing development Code-Development-projected MAE from 0.1293 to 0.0690. Frozen before evaluation on held-out papers 11–20 across 330 frozen submissions (250 at 1.5-hour and 80 at 12-hour budgets across Claude 4.5 Haiku, Claude 4.6 Sonnet, Claude 4.8 Opus, Gemini 2.5 Flash, and Gemini 3.1 Pro), the round-22 policy (407 leaves) outperforms both the minimal baseline (198 leaves) and an independently written author-designed baseline (124 leaves), cutting Code-Development-projected MAE from 0.1276 to 0.0943 (vs. 0.1297 author-designed; 26.1% relative reduction), raising held-out Spearman correlation from 0.8269 to 0.8950 (vs. 0.8328), lifting hierarchical coverage from 0.6868 to 0.7627 (vs. 0.7075), and increasing matched-leaf agreement from 0.2717 to 0.7917 (vs. 0.4370).
- **Relevance & boundary:** Demonstrates for rubric-based RL evaluators that validation-gated policy optimization using paired behavioral calibration plus independently extracted, frozen paper-derived manifests can improve evaluator transfer without paper-specific test-time tuning or weight updates. However, behavioral metrics are restricted to Code-Development-projected scores on frozen source-stage repositories rather than independently executed reproductions, and the study relies on one fixed split of 20 PaperBench papers (10 development, 10 held-out), one optimization trajectory, single-pass prompts (all accepted configurations remain one-stage generators), omitted temperature settings, and LLM-based coverage manifests and grading without human audits of criterion validity.

### Verbatim anchors (checked against extracted PDF text)

> "Across 330 held-out submissions, the final agent reduces MAE from 0.1276 to 0.0943, raises Spearman correlation from 0.8269 to 0.8950, and raises hierarchical coverage from 0.6868 to 0.7627."

> "Our present evaluation is restricted to source-stage Code Development behavior and should not be interpreted as establishing end-to-end reproduction success."

## Author abstract (official arXiv API)

Evaluating agents on long-horizon scientific workflows requires detailed, task-specific criteria that credit meaningful intermediate progress. PaperBench provides such criteria for machine learning paper reproduction through expert-written hierarchical rubrics, but creating them is expensive and difficult to scale. A rubric-generation agent could automate this process, yet its quality would ordinarily depend on a manually designed prompt and workflow. We ask whether such an agent can instead improve itself from experience. Starting from a minimal single-pass generator, an editor proposes revisions to its shared generation policy while keeping model weights fixed. A validation gate accepts only candidates that improve an objective combining Code Development projected score calibration, full rubric paper-derived requirement coverage, and Code Development matched-leaf agreement. The selected agent is frozen before evaluation on papers held out from optimization. On a fixed split of 20 PaperBench papers, optimization accepts four updates within 30 rounds. We additionally compare against a substantially more detailed author-designed policy, created with AI assistance but without access to development metrics, optimization outcomes, or held-out results. Across 330 held-out submissions, the final agent reduces MAE from $0.1276$ to $0.0943$, raises Spearman correlation from $0.8269$ to $0.8950$, and raises hierarchical coverage from $0.6868$ to $0.7627$. These results show that validation-gated self-improvement can improve a reusable rubric-generation policy that transfers to papers held out from optimization.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25198
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25198v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25198
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
