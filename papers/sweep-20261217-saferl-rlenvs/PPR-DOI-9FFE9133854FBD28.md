---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9FFE9133854FBD28
title: "EtherWM: Large Video Models for Minute-Long Robot World Modeling"
authors: ["Shiqin Nie", "Junyu Wu", "Youyi Kou", "Xiang Liu", "Brian Qiu", "Yinchen Tian", "Baohua Yin", "Jiajun Liu", "Jingheng Ma", "Shiji Zhou", "Guocai Yao", "Zhiwei Yu", "Pengwei Wang", "Zeyu Zhang", "Zhaoxin Fan", "Mengdi Xu", "Miao Liu", "TieLin Shi", "Sen Cui", "Changshui Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.26939"
doi_type: arxiv-repository-doi
arxiv: "2612.26939v1"
arxiv_id: "2612.26939"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26939"
latest_url: "https://arxiv.org/abs/2612.26939"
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
categories: ["cs.RO", "cs.AI"]
primary_category: "cs.RO"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C4"
digest_listing_type: "cross"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# EtherWM: Large Video Models for Minute-Long Robot World Modeling

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26939v1`, published `2026-12-16T16:49:08Z`, updated `2026-12-16T16:49:08Z`).
- Primary category: `cs.RO` | Categories: `cs.RO, cs.AI`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C4` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Adapts frozen 33B MiniMax-H3 into a minute-long action-conditioned robot world model via a Motion Tower, analytic denoising flow correction, and long-term archive, reaching 20.2 dB PSNR versus 17.6 for MiniWorld in the final 90-110-second window across 200 held-out 110-second DROID and AgiBot episodes.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (cross, source pool `outside_5`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Adapting large video models to robot world modeling requires action following and interaction consistency to persist over minutes. We present EtherWM, which adapts 33B MiniMax-H3 through explicit transition prediction and learned flow correction. A lightweight Motion Tower forecasts latent state changes from visual history and execution trajectories. Transition disagreement with H3's clean-video estimate yields an analytic denoising correction with learned strength. Corrected flow matching jointly trains the Motion Tower, correction gate, and H3 adapters while keeping the backbone frozen. Shared short-term references, a long-term archive, and generated-prefix training sustain this process across autoregressive chunks. On 200 held-out DROID and AgiBot episodes covering 110 seconds, EtherWM reaches 20.2 dB PSNR in the final 90-110-second window versus 17.6 for MiniWorld. Across 8,654 episodes, Trajectory Accuracy is 61.02 under cross-episode transfer versus 63.51 under matched pairing. EtherWM leads on five of seven WorldArena metrics and achieves a single-view score of 81.79 on WorldOracle-Core (AgiBot G2), the highest reported among 18 entries. Real-robot candidate-trajectory reranking with the same $π_{0.5}$ policy improves success over MiniWorld by 25 percentage points on both cloth placement and tabletop cleanup.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26939
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26939v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26939
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
