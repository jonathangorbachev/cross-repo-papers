---
type: paper
provenance: external-literature
paper_id: PPR-DOI-766E9E548EFBC428
title: "AgentOrdeal: A Reproducible Benchmark for Security Evaluation of Autonomous AI Agents"
authors: ["Saloni Garg", "Amit Sagtani"]
year: 2026
doi: "10.48550/arxiv.2612.25601"
doi_type: arxiv-repository-doi
arxiv: "2612.25601v1"
arxiv_id: "2612.25601"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.25601"
latest_url: "https://arxiv.org/abs/2612.25601"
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
categories: ["cs.CR", "cs.AI", "cs.LG"]
primary_category: "cs.CR"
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

# AgentOrdeal: A Reproducible Benchmark for Security Evaluation of Autonomous AI Agents

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2612.25601v1`, published `2026-12-15T23:10:28Z`, updated `2026-12-15T23:10:28Z`).
- Primary category: `cs.CR` | Categories: `cs.CR, cs.AI, cs.LG`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C7` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Defines a spec-first reproducible agent security benchmark with 91 scenarios in 6 categories, a deterministic behavioral detector, calibration conformance across 3 reference agents, and battery 1.2.0 scores of 75.8 to 93.5 across 11 targets.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (new, source pool `f367_appendix`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Agent security results are usually reported as a scanner run: a tool version, a target, and a pass or fail count. The scenario set, scoring rule, and run conditions are rarely pinned, so results cannot be compared or re-run. We present AgentOrdeal, a benchmark specified before it is implemented. Specification 1.0 defines a fixed battery of 91 security scenarios in six categories, a deterministic detector over observed behaviour (returned text, tool calls, and memory writes), a severity-weighted score, and a citation format binding every score to a specification version, an immutable battery version, and a seed. Conformance is calibration: an implementation must reproduce the pinned verdicts, scores, and grades of three reference agents exactly. We report scores for eleven agent targets on battery 1.2.0, from 75.8 to 93.5, and, under a revised probe model scoring each server over the scenarios its tool surface can engage, for three Model Context Protocol (MCP) reference servers. The first probe model counted calls a server rejected on argument validation as passes; most of its 87-88 scores were vacuous, and the probe model v2 re-measurement is reported with a comparability statement separating the two generations. We validate the battery against 81 documented agent security incidents. A rule-based replay catches 45 of 45 verified and fully covered incidents, which we show is close to a tautology. An LLM-backed replay of the same mapped scenarios catches 3 of 45 (6.7%) originally, with repeat runs of the same model at 9 of 45 and 3 of 45, a second model at 0 of 45, and three runs each on two models from a second provider at 9 of 45 and 1 of 45. The gap between the replays is itself a result: it separates what the battery can reach from what one current model does in a minimal harness. Threats to validity are stated in full, starting with the circularity of the rule-based replay.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2612.25601
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2612.25601v1
- DataCite DOI: https://doi.org/10.48550/arxiv.2612.25601
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
