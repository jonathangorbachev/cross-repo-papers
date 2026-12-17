---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B9FBD1F89FCE0438
title: "CommunityWeaver: Hierarchical Generation of Connected Indoor-Outdoor Communities for Embodied AI"
authors: ["Yiji Chen", "Yuchen Xi", "Youhan Xie", "Zhengjie Shu", "Lai Jiang", "Xincheng Tang", "Ruigang Yang"]
year: 2026
doi: "10.48550/arxiv.2612.26777"
doi_type: arxiv-repository-doi
arxiv: "2612.26777v1"
arxiv_id: "2612.26777"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26777"
latest_url: "https://arxiv.org/abs/2612.26777"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C1"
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

# CommunityWeaver: Hierarchical Generation of Connected Indoor-Outdoor Communities for Embodied AI

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26777v1`, published `2026-12-16T15:24:48Z`, updated `2026-12-16T15:24:48Z`).
- Primary category: `cs.CV` | Categories: `cs.CV, cs.RO`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C1` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Hierarchically synthesizes connected indoor-outdoor embodied AI residential communities with interactive doors, stairs, and elevators using over 30,000 physics-annotated simulation-ready assets plus on-demand generation refined by agentic visual, physical, and accessibility checks, leading 5 generators at 8.65 mean completeness.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `outside_5`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

A central challenge in embodied AI is generating connected spaces for navigation and objects that respond to physical contact. We present CommunityWeaver, a hierarchical framework that turns a road-layout reference and building requirements into furnished residential communities. It connects pedestrian paths to apartments through interactive doors, corridors, stairs, and elevators, with pedestrians moving indoors and outdoors. CommunityWeaver provides over 30,000 simulation-ready assets and generates more on demand. Each asset combines a metrically scaled mesh, collision geometry, and estimated physical properties such as mass and friction. Support annotations and clearances guide the assembly of functional groups, which agents refine through visual, physical, and accessibility checks. Among five generators, CommunityWeaver achieves the highest mean scores for completeness (8.65), Q-Align (4.40), and whole-home aesthetics (7.00). Mean object stability reaches 98.89% in simulation. Five vision-language agents complete 57 of 100 standalone navigation trials. Across 50 agent-route pairs, simplifying interactions raises building entry from 56% to 92%, while target-apartment entry changes from 12% to 16%.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26777
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26777v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26777
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
