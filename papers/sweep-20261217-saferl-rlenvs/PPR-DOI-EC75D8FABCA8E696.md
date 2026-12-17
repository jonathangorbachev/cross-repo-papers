---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EC75D8FABCA8E696
title: "Beyond Getting It Done: Decoupling What Agents Achieve from How They See and Act"
authors: ["Luyang Si", "Dongsheng Ma", "Zhicheng", "Li", "Zhixiong Han", "Leyi Pan", "Lijie Wen"]
year: 2026
doi: "10.48550/arxiv.2612.22981"
doi_type: arxiv-repository-doi
arxiv: "2612.22981v2"
arxiv_id: "2612.22981"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.22981"
latest_url: "https://arxiv.org/abs/2612.22981"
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
categories: ["cs.AI", "cs.CL", "cs.CV"]
primary_category: "cs.AI"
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

# Beyond Getting It Done: Decoupling What Agents Achieve from How They See and Act

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.22981v2`, published `2026-10-02T16:51:37Z`, updated `2026-12-16T05:19:37Z`).
- Primary category: `cs.AI` | Categories: `cs.AI, cs.CL, cs.CV`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Introduces ScreenPlay, a 90-task benchmark across 6 native open-source game projects pairing screenshot/GUI control with matched symbolic-text interfaces and native verification, where a human leads 5 models in GUI execution (76.7% vs. 68.9% best model) while 3 models beat the human's 81.1% text score.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_2`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Task completion and visually grounded interface control are related but distinct objectives for computer-use agents. When an agent fails a computer task, the outcome alone does not reveal whether the difficulty lies in solving the task or interacting with its interface. We introduce ScreenPlay, a benchmark of 90 tasks from six native open-source game projects, with screenshot observations, keyboard-and-mouse control, and native outcome verification. Every task has a matched text interface providing natural-language states and bounded symbolic actions while retaining the initial scenario, native rules, and goal. We evaluate five models and one human participant through both interfaces. The participant leads all models in GUI execution at 76.7% (versus 68.9% for the strongest model), whereas three models surpass the participant's 81.1% score in text, pointing to visual interface control rather than underlying task reasoning as the primary agent bottleneck. Changing the interface also changes the leading model even though every model improves in aggregate: GPT-6 Sol leads model GUI execution, yet its improved text score of 73.3% ranks last; Kimi K3 and DeepSeek V4.1 Flash jointly lead in text at 87.8%. These aggregate gains conceal opposing task-level effects: every model improves on Net, whereas four of five decline on Fifteen, and the participant and GPT-6 Sol gain the same 4.4 percentage points through different task-level reversals. The interface therefore shapes both the challenge agents face and the strengths the benchmark rewards.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.22981
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.22981v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.22981
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
