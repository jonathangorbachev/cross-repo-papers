---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6D9BF56798DBEF4D
title: "Can Coding Agents Verify Their Own Diagnoses?"
authors: ["Junyi Yang"]
year: 2026
doi: "10.48550/arxiv.2612.09483"
doi_type: arxiv-repository-doi
arxiv: "2612.09483v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.09483"
latest_url: "https://arxiv.org/abs/2612.09483"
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
datasets: []
models: []
tasks: []
categories: ["cs.SE", "cs.AI"]
primary_category: "cs.SE"
arxiv_comment: "6 pages, 1 figure. Added software citations for PySnooper and Cookiecutter"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C2: Coding & SWE RL Environment Scaling"
short_label: "Verify Own Diagnoses"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "d0532950ab68c910ab930252022002287d0b39d070bc1a0d41d290da6a667d21"
arxiv_abs_html_sha256: "799c083041fff44d30eec55eb93e06a7d7392cb9d6f2acd6bd12d58ed8528078"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Can Coding Agents Verify Their Own Diagnoses?

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.09483v2` (published 2026-12-06, updated 2026-12-11; live abs label `v2`; primary category `cs.SE`).
- **Sweep cluster:** C2: Coding & SWE RL Environment Scaling (`Verify Own Diagnoses`).
- **arXiv comment:** 6 pages, 1 figure. Added software citations for PySnooper and Cookiecutter
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

A coding agent can propose a plausible explanation for a test failure and still favor a patch that violates the intended behavior. We test whether an agent can check its own diagnosis by selecting an executable input that distinguishes two candidate edits. In a paired exploratory study of 24 synthetic tasks from 12 mirrored families, four review conditions share one provisional diagnosis per task and model. For Qwen3-1.7B and Qwen3.5-9B, model-selected execution verifies 15/24 and 23/24 patch choices, respectively, equal to matched non-distinguishing execution. Both checkpoints select distinguishing inputs on 11/24 tasks, including the 9B checkpoint, which initially selects the verified patch on all 24 tasks. Preselected distinguishing execution yields 18/24 and 24/24 verified choices, respectively. Two historical Python repository cases illustrate how these comparisons extend to bounded patch generation. The results motivate measuring probe selection, evidence interpretation, and patch correctness separately.

## Triage summary (abstract-level; NOT full-text audited)

- Tests whether coding agents can verify their own bug diagnoses by selecting executable distinguishing inputs between candidate patches, separating probe selection from patch correctness.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
