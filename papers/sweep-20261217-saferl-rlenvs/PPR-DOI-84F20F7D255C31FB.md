---
type: paper
provenance: external-literature
paper_id: PPR-DOI-84F20F7D255C31FB
title: "Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models"
authors: ["Trung Nguyen Quang", "Yuhao Dong", "Shuo Sun", "Shuai Liu", "Shulin Tian", "Kim-Hui Yap", "Ziwei Liu"]
year: 2026
doi: "10.48550/arxiv.2609.25773"
doi_type: arxiv-repository-doi
arxiv: "2609.25773v4"
arxiv_id: "2609.25773"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2609.25773"
latest_url: "https://arxiv.org/abs/2609.25773"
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
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C1"
digest_listing_type: "replace"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Video-HopChain: Multi-Hop Questions and Confidence-Gated Exploration for Video Reasoning Models

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2609.25773v4`, published `2026-09-22T07:08:13Z`, updated `2026-12-16T08:57:55Z`).
- Primary category: `cs.CV` | Categories: `cs.CV, cs.AI`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C1` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Constructs 22,550 multi-hop video RLVR tasks over 13,378 videos plus a 1,000-question held-out benchmark chaining 3 to 6 yes/no sub-questions into exact-match integer-sum rewards for GRPO on Qwen3-VL-8B.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `f367_appendix`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

HopChain has shown on still images that multi-hop data synthesis improves vision-language reasoning, because long chain-of-thought reasoning exposes errors that compound across steps, while most data used for reinforcement learning with verifiable rewards (RLVR) rarely demands a chain of visual evidence, so these weaknesses are likely to stay unexposed. We observe the same problem in video, where this framework has not yet been explored. We therefore build Video-HopChain, a dataset of 22,550 multi-hop video questions over 13,378 videos, together with a held-out benchmark of 1,000 questions. Each question chains three to six yes/no questions about moments in one video, and each yields one of two integers depending on its answer. The final answer is the sum of these integers, so an exact match on that sum gives the verifiable reward that RLVR needs. We first train Qwen3-VL-8B with GRPO on a standard video dataset, and a second stage on Video-HopChain then raises the mean over eight video understanding and reasoning benchmarks from 55.4 to 57.9 and improves every one of them. Training on such a dataset, however, exposes a known limitation of GRPO: its learning signal comes from the reward variance within a group, so hard questions whose rollouts are all incorrect and easy questions whose rollouts are all correct both leave the group with no gradient. To recover these groups at the same compute budget, we introduce Confidence-Gated Exploration (CGE). With 8 rollouts per question, CGE samples the first 4 as usual. If these 4 are either all correct or all incorrect, it samples the last 4 with the policy's most confident token masked inside the reasoning span, and removes the masked positions from the loss while all 8 rollouts enter the advantage. With CGE, the mean rises further to 59.3. We release the dataset, the checkpoint, and the data generation and training code.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2609.25773
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2609.25773v4
- DataCite DOI: https://doi.org/10.48550/arxiv.2609.25773
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
