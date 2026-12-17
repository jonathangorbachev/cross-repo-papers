---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C84BB863B77C19BC
title: "STIR: State-Guided Trajectory Intervention and Repair for Agentic Reinforcement Learning"
authors: ["Anxin Tian", "Xing Li", "Yiming Li", "Jiannan Wu", "Ruiyuan Gao", "Lewei Yao", "Lanqing Hong", "Weizhe Lin", "Mingxuan Yuan", "Yaoyuan Wang"]
year: 2026
doi: "10.48550/arxiv.2612.26329"
doi_type: arxiv-repository-doi
arxiv: "2612.26329v1"
arxiv_id: "2612.26329"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26329"
latest_url: "https://arxiv.org/abs/2612.26329"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C2"
digest_listing_type: "new"
digest_priority: P1
review_depth: targeted-full-text-in-memory
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, full-text-triage-in-memory]
---

# STIR: State-Guided Trajectory Intervention and Repair for Agentic Reinforcement Learning

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26329v1`, published `2026-12-16T10:43:35Z`, updated `2026-12-16T10:43:35Z`).
- Primary category: `cs.LG` | Categories: `cs.LG, cs.CL`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## In-memory full-text triage (author-reported; NOT reproduced)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C2` | **Priority:** `P1` | **Depth:** targeted in-memory full text (`pdftotext - -`, `pdf_saved: false`).
- **Finding:** State-Guided Trajectory Intervention and Repair (STIR) salvages sparse-success and all-failure GRPO groups in coding-agent RL through structured execution-state packets, a text-only external teacher (no logits or gradients) for fork localization and bounded hints, checked sandbox prefix reentry, and masked policy updates that keep hints in conditioning context while applying loss only to newly generated student actions. Sparse-only STIRs replaces failed slots in one- or two-success groups (out of 8 rollouts) with verified student repairs, while full STIR adds complete 8-draw auxiliary groups under one shared public-evidence hint (capped at 768 student tokens, weight 0.1) for all-zero groups. Trained on Qwen3-14B in R2E-Gym (3,938 training and 640 local tasks, 130 updates), STIR reaches 20.4% on all 500 SWE-bench Verified tasks versus 9.8% base, 17.0% GRPO, and 19.4% STIRs (improving by 3.4 pp over GRPO) and 23.13% on local validation (4.38 pp or 23.3% relative above final GRPO's 18.75%), attaining GRPO's 19.84% peak in 17.5% less recorded step time (76.18 h vs. 92.31 h) while cutting mean turns by 32.9% (31.91 to 21.41) and action tokens by 24.1% (10,779 to 8,180). Fixed-policy probes show state packets lift valid repairs from 0.39% to 4.69%, fork plus full guidance recovers 46.88% versus 0% without guidance and 25.00% at root, and three-epoch offline Repair-SFT on 738 verified corrections reaches only 17.34% local success.
- **Relevance & boundary:** STIR contributes an auditable sandbox-reentry and masked-conditioning contract for turning uninformative GRPO failures into verified on-policy student updates, demonstrating that heavier reference-informed guidance (STIR-T) raises assisted batch reward (24.10% vs. 19.76%) while lowering unaided local success (137 vs. 143 of 640 at update 100). Key boundaries include higher total 130-update wall time than GRPO (135.76 h STIR and 158.47 h STIRs vs. 105.25 h GRPO due to 14.75 and 11.28 min/step synchronous repair/teacher waits plus 250 teacher calls), unmeasured end-to-end cost-matched or cross-teacher sensitivity (using one anonymous teacher T1, with training-time fork localization allowed to consult reference material), and larger seed spread for STIR (19.64±1.74%) than STIRs (19.90±0.48%) and GRPO (19.53±1.35%) in 20-update continuations from step-100 weights. Additionally, experiments cover only Qwen3-14B, external InterCode SWE evaluation stopped incomplete (565 / 2,294 tasks), only 13 of 58 admitted Z-channel groups (22.4%) supplied nonzero reward contrast, and the training/runtime implementation is not publicly released.

### Verbatim anchors (checked against extracted PDF text)

> "With Qwen3-14B, STIR achieves 20.4% on SWE-bench Verified, versus 9.8% for the base model and 17.0% for GRPO, also exceeding contemporary QwQ-32B (18.8%) and Gemma3-27B (10.2%) references. Local validation reaches 23.13%, 4.38 percentage points above the final GRPO checkpoint; it reaches GRPO’s observed validation peak in 17.5% less recorded training-step time."

> "In separate training runs, the reference-informed variant STIR-T achieved higher mean reward after batch assembly than STIR over updates 11–100 (24.10% vs. 19.76%), yet solved fewer local tasks unaided at update 100 (137 vs. 143 of 640)."

## Author abstract (official arXiv API)

Training coding agents with Group Relative Policy Optimization (GRPO) requires costly tool-using rollouts, yet all-failure groups provide no binary reward contrast and sparse-success groups offer few positive examples. We introduce State-Guided Trajectory Intervention and Repair (STIR). Structured execution evidence supports teacher diagnosis, checked sandbox reentry, and student-generated correction. Its text interface supports black-box and white-box teachers without their logits or gradients. The sparse-only variant (\STIRs{}) replaces failed slots in sparse-success groups. STIR also adds shared-hint groups for all-zero groups. Both preserve the context of corrected actions. With Qwen3-14B, STIR achieves 20.4\% on SWE-bench Verified, versus 9.8\% for the base model and 17.0\% for GRPO, also exceeding contemporary QwQ-32B (18.8\%) and Gemma3-27B (10.2\%) references. Local validation reaches 23.13\%, 4.38 percentage points above the final GRPO checkpoint; it reaches GRPO's observed validation peak in 17.5\% less recorded training-step time. Fixed-policy probes identify structured evidence and actionable guidance as useful ingredients of recovery. Offline SFT trained on verified repairs for three epochs reaches 17.34\% local success, versus 21.56\% for \STIRs{} and 23.13\% for STIR. Together with controlled seed continuations, these results support integrating state-guided correction into relative RL to improve \mbox{independent student performance}.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26329
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26329v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26329
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
