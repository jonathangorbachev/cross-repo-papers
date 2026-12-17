---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C08CEB3D0E613A4
title: "Codar-Bio-Bench: Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring"
authors: ["Zhangchi Feng", "Yangyifei Luo", "Zhuoxiao Yang", "Yuen Zeng", "Wenhao Fang", "Peilin Li", "Junye Zhang", "Tao Zhou", "Chenyang Wang", "Chenhui Zhu", "Yilin Zhang", "Tianyang Gao", "Diandian Xin", "Yuanyuan Wang", "Shenghao Wan", "Fanhao Mu", "Xingyu Shi", "Harry Jiang", "Zhixin Cai", "Stella Lin", "Shichao Wang", "Jie Cao", "Ray Zhang", "Gaowei Fan", "Shiqi Gao", "Yanling Liao", "Yaowei Zheng", "Yifan Fu", "Yuanlong Yan", "Bingmiao Gao", "Richong Zhang", "Jianxin Li"]
year: 2026
doi: "10.48550/arxiv.2612.25928"
doi_type: arxiv-repository-doi
arxiv: "2612.25928v1"
arxiv_id: "2612.25928"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25928"
latest_url: "https://arxiv.org/abs/2612.25928"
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
categories: ["cs.AI", "cs.CE", "cs.CL", "cs.SE"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C7"
digest_listing_type: "new"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Codar-Bio-Bench: Evaluating Autonomous Agents on Open-Ended Bioinformatics Studies with Evidence-Grounded Multimodal Scoring

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25928v1`, published `2026-12-16T05:24:25Z`, updated `2026-12-16T05:24:25Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.CE, cs.CL, cs.SE`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Evaluates autonomous agents in a sandbox on 20 open-ended bioinformatics studies (0.39 MB-16.4 GB) via a multimodal judge checking plots against source tables, programmatic grading over 347 research criteria and 62 figure units with error caps, and log-verified quotations, revealing 34.61-pt spread across 8 agents on DeepSeek-V4.1-Flash-1017 (44.70-79.32) and 34.68-pt spread across 8 models in Codar (57.09-91.76) over 300 runs.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `outside_3`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

In open-ended bioinformatics research, several analyses can support defensible conclusions. Evaluating an autonomous agent therefore requires assessing how it justifies its claims, even when no single reference answer exists. We introduce Codar-Bio-Bench, a benchmark of 20 studies on public datasets (0.39 MB-16.4 GB). Agents choose and execute an analysis in a sandbox, then submit a report, figures, and source tables. A multimodal judge assesses the research and checks plots against their sources. Code aggregates grades across 347 research criteria and 62 figure units, applies error caps, and verifies quotations from execution logs. We report process scores and resource use separately. Across 15 configurations (300 runs), the spread in mean scores is 34.61 points for eight agents on DeepSeek-V4.1-Flash-1017 (44.70-79.32) and 34.68 for eight models in Codar (57.09-91.76), using unrounded means. Of 160 runs in the model comparison, 120 score at least 70, but only 95 also meet the validation requirements for a strict pass. Across agents, reproducibility trails question framing by 46.9 percentage points on average, and figure legibility trails chart selection by 29.4 percentage points. Aggregate scores alone cannot establish whether an agent performed the required validation checks.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25928
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25928v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25928
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
