---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E66864BE13D96BEF
title: "MLS-Bench: A Holistic and Rigorous Assessment of AI Systems on Building Better AI"
authors: ["Bohan Lyu", "Yucheng Yang", "Siqiao Huang", "Jiaru Zhang", "Qixin Xu", "Xinghan Li", "Xinyang Han", "Yicheng Zhang", "Huaqing Zhang", "Runhan Huang", "Kaicheng Yang", "Zitao Chen", "Wentao Guo", "Junlin Yang", "Xinyue Ai", "Wenhao Chai", "Yadi Cao", "Ziran Yang", "Kun Wang", "Dapeng Jiang", "Huan-ang Gao", "Shange Tang", "Chengshuai Shi", "Simon S. Du", "Max Simchowitz", "Jiantao Jiao", "Dawn Song", "Chi Jin"]
year: 2026
doi: "10.48550/arxiv.2605.08678"
doi_type: arxiv-repository-doi
arxiv: "2605.08678v4"
arxiv_id: "2605.08678"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2605.08678"
latest_url: "https://arxiv.org/abs/2605.08678"
github_repo: "https://github.com/Imbernoulli/MLS-Bench"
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

# MLS-Bench: A Holistic and Rigorous Assessment of AI Systems on Building Better AI

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2605.08678v4`, published `2026-05-09T04:29:46Z`, updated `2026-12-16T05:30:12Z`).
- Primary category: `cs.LG` | Categories: `cs.LG`.
- Verified GitHub repository: [Imbernoulli/MLS-Bench](https://github.com/Imbernoulli/MLS-Bench).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Introduces MLS-Bench with 140 tasks across 12 domains testing whether AI agents can invent generalizable, scalable ML methods, finding current agents lag human methods and fare better at engineering tuning than method invention.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `f367_appendix`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Modern AI progress has been driven by ML methods that are generalizable across settings and scalable to larger regimes. As large language models demonstrate advanced capabilities in reasoning, coding, and engineering tasks, it is increasingly important to understand whether they can discover such methods rather than only apply existing ones. We introduce MLS-Bench, a benchmark for evaluating whether AI systems can invent generalizable and scalable ML methods. MLS-Bench contains 140 tasks across 12 domains, each requiring an agent to improve one targeted component of an ML system or algorithm and demonstrate that the improvement generalizes across controlled settings and scales. We find that current agents remain far from reliably surpassing human-designed methods, and that engineering-style tuning is easier for them than genuine method invention. We further study the effects of test-time scaling, adaptive compute allocation, and context provision on agents' discovery performance, together with case studies of their behavior. Our analyses suggest that the bottleneck is not only in proposing new methods, but also in the scientific insight needed to plan, validate, and scale claims about them. More search, compute, or context alone does not remove this bottleneck. We build and maintain a community platform for cumulative and comparable iteration, and release the data and code at https://mls-bench.com.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2605.08678
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2605.08678v4
- DataCite DOI: https://doi.org/10.48550/arxiv.2605.08678
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
