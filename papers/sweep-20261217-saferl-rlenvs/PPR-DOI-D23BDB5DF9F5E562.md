---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D23BDB5DF9F5E562
title: "Waymark: Milestone Rewards for Long-Horizon Vision-Language-Action Policies"
authors: ["Ziyi Yin", "Sangmin Woo", "Kang Zhou", "Sungyeon Kim", "Aosong Feng", "Haibo Ding", "Jun Huan"]
year: 2026
doi: "10.48550/arxiv.2609.36352"
doi_type: arxiv-repository-doi
arxiv: "2609.36352v2"
arxiv_id: "2609.36352"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.36352"
latest_url: "https://arxiv.org/abs/2609.36352"
github_repo: "https://github.com/amazon-science/WayMark"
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
categories: ["cs.CV", "cs.LG", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C5"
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

# Waymark: Milestone Rewards for Long-Horizon Vision-Language-Action Policies

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2609.36352v2`, published `2026-09-28T22:34:43Z`, updated `2026-12-15T23:22:24Z`).
- Primary category: `cs.CV` | Categories: `cs.CV, cs.LG, cs.RO`.
- Verified GitHub repository: [amazon-science/WayMark](https://github.com/amazon-science/WayMark).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C5` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Introduces dependency-ordered milestone rewards checked by state predicates or visual detectors for online RL on long-horizon VLAs, outperforming baselines on RoboCasa365 and LIBERO-Long with GR00T-N1.5 (raising success from 37.6% to 48.7%) and pi_0.5.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_2`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Vision-language-action (VLA) policies still fail on long-horizon tasks that chain dependent manipulations from one command. Online reinforcement learning (RL) can improve them, but terminal rewards give no credit for partial accomplishment, and learned progress models can score a failed rollout almost as high as a successful one. To credit partial accomplishment reliably, we introduce WayMark, which rewards milestones: checked subtask completions whose prerequisites have been credited. An LLM splits each command into subtasks and dependencies before training; each milestone pays once, scaled by its pace relative to demonstrations. Completions are checked by state predicates or by a visual detector on the policy's own features. On RoboCasa365 and LIBERO-Long, predicate-based WayMark outperforms every baseline with both GR00T-N1.5 and pi_0.5; GR00T-N1.5 success rises from 37.6% to 48.7% and from 89.4% to 96.5%, 7.2 and 4.4 points above the strongest terminal-reward baseline. With a detector that never saw either benchmark, most of that margin remains. Paying the same reward at random times loses most of the gain, and success peaks at about five subtasks per task: long-horizon VLA RL needs rewards that mark actual completions, not denser feedback. Code is available at https://github.com/amazon-science/WayMark.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2609.36352
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2609.36352v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2609.36352
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
