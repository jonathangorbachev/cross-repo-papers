---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7346E4EA5CD96A20
title: "Toy Challenge: How Well Have Visual Agents Mastered Basic Action Abilities?"
authors: ["Tongxu Luo", "Jiaxi Bi", "Zilong Huang", "Yuxuan Cheng", "Chenglong Shi", "Yuxin Chen", "Yi Zhang", "Minghao Wu", "Ziang Ye", "Tianjie Ju", "Aiden Lin", "Guo Zhu", "Chenming Xu", "Hejia Zhang", "Shengnan Chen", "Yibo Zhang", "Shuyi Zhang", "Hao Qin", "Fan Bu", "Longtai Xie", "Xiaotong Zhang", "Fei Xiong", "Benyou Wang", "Zhengyang Tang", "Xierui Song"]
year: 2026
doi: "10.48550/arxiv.2612.26079"
doi_type: arxiv-repository-doi
arxiv: "2612.26079v1"
arxiv_id: "2612.26079"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26079"
latest_url: "https://arxiv.org/abs/2612.26079"
github_repo: "https://github.com/bijiaxihh/Toy-Challenge"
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
categories: ["cs.AI", "cs.CL"]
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

# Toy Challenge: How Well Have Visual Agents Mastered Basic Action Abilities?

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.26079v1`, published `2026-12-16T07:46:41Z`, updated `2026-12-16T07:46:41Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.CL`.
- Verified GitHub repository: [bijiaxihh/Toy-Challenge](https://github.com/bijiaxihh/Toy-Challenge).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Toy Challenge operationalizes a 4-level interactive action taxonomy separating Information Use (L1 Perception, L2 Control) from Information Acquisition (L3 Exploration, L4 Induction) across 107 interactive tasks from real children's toys under pure visual feedback with zero textual state or reward hints.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `outside_4`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Frontier AI agents now excel in competition math, coding, and static visual reasoning. However, on the simplest physical interactions humans master in early childhood, they still struggle dramatically. Existing benchmarks either test passive perception without manipulation or entangle basic actions with domain knowledge, long-horizon planning, and robot embodiments, leaving basic action abilities largely undiagnosed. Grounded in early-childhood play, we separate Information Use -- recognizing visible properties (L1: Perception) and executing precise movements (L2: Control) -- from Information Acquisition -- uncovering hidden states (L3: Exploration) and inferring reusable rules from feedback (L4: Induction). We operationalize this taxonomy in Toy Challenge, 107 interactive tasks derived from real children's toys under pure visual feedback with zero textual state or reward hints. Evaluating 10 frontier models across 22 reasoning configurations initially looks strong on static cues, yet collapses once active discovery is required: even GPT-6.2 Astra drops from 100.0% on L1 to 60.5% on L4, while six of ten models score below 15% on L4. Moreover, scaling test-time reasoning improves Information Use far more than Information Acquisition, and solved L4 tasks remain fragile across identical repeats. Together, these results pinpoint closing the perception-action loop as the central bottleneck -- frontier agents reason strongly over given scenes, yet still struggle to seek missing evidence, verify physical outcomes, and adapt reliably from feedback.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.26079
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.26079v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.26079
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
