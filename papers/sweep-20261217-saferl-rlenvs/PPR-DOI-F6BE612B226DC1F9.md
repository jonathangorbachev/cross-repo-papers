---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F6BE612B226DC1F9
title: "3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?"
authors: ["Yani Zhang", "Xinyu Wang", "Hanwei Wu", "Jindu Wang", "Evan Sun", "Wenkai Li", "Siyuan Luo", "Xinyuan Fu", "Zonglin Di", "Yiyou Sun", "Yi Zhu"]
year: 2026
doi: "10.48550/arxiv.2612.25847"
doi_type: arxiv-repository-doi
arxiv: "2612.25847v1"
arxiv_id: "2612.25847"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25847"
latest_url: "https://arxiv.org/abs/2612.25847"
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
categories: ["cs.CV", "cs.AI", "cs.GR", "cs.RO"]
primary_category: "cs.CV"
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

# 3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds?

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25847v1`, published `2026-12-16T03:59:56Z`, updated `2026-12-16T03:59:56Z`).
- Primary category: `cs.CV` | Categories: `cs.CV, cs.AI, cs.GR, cs.RO`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Tests coding agents building functional simulated 3D worlds via 36,871 hidden object tests across 49 whole-room scenes (7 categories, 14,219 objects, 471 public tasks) against human-verified reference worlds, showing top performers across 10 models reach 79.3 appearance and 62.1 geometry but only 42.1 functionality (~25% full task completion).
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `outside_3`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Can coding agents build one simulated world that supports a scene's many activities? Existing benchmarks often assess appearance or how well a scene reproduces one event. We introduce 3DSceneBench, whose hidden tests act on one submitted world, from single physical interactions to multistage tasks, and compare each outcome with the one in a human-verified reference world. The benchmark covers 49 whole-room scenes in seven categories, with 14219 objects, 471 public tasks, and 36871 object tests. Across ten models, the top performers reach 79.3 on appearance and 62.1 on geometry, but only 42.1 on functionality, and the leading agents complete about a quarter of their tasks in full. About half of what they lose comes from tests that find no object to act on, mostly because the object was never built, and the objects they do build often work in one way and fail in another. Progress should be measured by how reliably one world supports its activities without rebuilding, a prerequisite for training and evaluating policies in it.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25847
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25847v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25847
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
