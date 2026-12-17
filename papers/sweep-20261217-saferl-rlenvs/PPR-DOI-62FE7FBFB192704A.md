---
type: paper
provenance: external-literature
paper_id: PPR-DOI-62FE7FBFB192704A
title: "DoctorGym: An Executable Benchmark for Clinical Agents under Changing Evidence"
authors: ["Ziqian Wang", "Jinli Suo"]
year: 2026
doi: "10.48550/arxiv.2612.03266"
doi_type: arxiv-repository-doi
arxiv: "2612.03266v2"
arxiv_id: "2612.03266"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.03266"
latest_url: "https://arxiv.org/abs/2612.03266"
github_repo: "https://github.com/Daerwang2020/DoctorGym"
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
categories: ["cs.AI"]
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

# DoctorGym: An Executable Benchmark for Clinical Agents under Changing Evidence

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.03266v2`, published `2026-12-02T06:46:30Z`, updated `2026-12-16T05:09:19Z`).
- Primary category: `cs.AI` | Categories: `cs.AI`.
- Verified GitHub repository: [Daerwang2020/DoctorGym](https://github.com/Daerwang2020/DoctorGym).
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Executable counterfactual-branching clinical agent benchmark (512 patients x 6 continuations) showing action-completion checks hide stale-evidence errors: Qwen3-VL-4B, Gemma 4 E4B, and Qwen3.5-27B drop from 186, 404, and 503 completed pairs to 39, 190, and 442 under signed source/value checks (415 of 422 lost pairs cite a real row; 27B selects an outdated row in 24 of 80 browser pairs).
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_2`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

A clinical agent can request the right test, copy a real result and submit a matching order while citing a report that no longer applies. DoctorGym tests which decisions must change when evidence changes. For each of three locally run agents and 512 patients, we branch a signed state into six continuations. In a critical pair, two reports exchange effective times while their identifiers, values and positions stay fixed. Qwen3-VL-4B, Gemma 4 E4B and Qwen3.5-27B complete the required actions in both branches for 186, 404 and 503 patients, respectively. Checking the signed source and value reduces these counts to 39, 190 and 442. Of the 422 agent-patient pairs lost, 415 still cite a real row in each display. Even with one-click transcription and identical readings, the 27B agent selects an outdated row in 24 of 80 browser pairs. We then test whether agents revise their actions on fictional charts. Two agents that solve all isolated exchanges complete only 48 and 37 of 64 handoff queues without error. After a report withdrawal, the 27B agent reaches the correct final state in 178 of 512 pairs. In 27 of these, every signature is current and every command is legal, yet an earlier order is wrong. Replaying the correct actions yields identical final displays. We release executable fictional tasks, action logs and a verifier for these comparisons.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.03266
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.03266v2
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.03266
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
