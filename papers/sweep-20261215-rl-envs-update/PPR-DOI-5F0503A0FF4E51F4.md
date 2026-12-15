---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5F0503A0FF4E51F4
title: "Understanding Complementarity Among Process Reward Models"
authors: ["Xungang Gu", "Ming Liu", "Gang Li", "Hua Wang", "He Zhang", "Ruohua Xu"]
year: 2026
doi: "10.48550/arxiv.2612.19505"
doi_type: arxiv-repository-doi
arxiv: "2612.19505v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19505"
latest_url: "https://arxiv.org/abs/2612.19505"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
github_repos: ["https://github.com/DeakinAINLP/PRM"]
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "PRM Complementarity"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "11b3aed1acda97a1bb5cbe0903e2cd7d92ee879e19477484fe3d7841525642d3"
datacite_json_sha256: "195fa740c017002da434e62dad9630caa40c1330a9b2c273978f175ab5898910"
arxiv_abs_html_sha256: "4f1a7a778ea097f0c7706b85c304ae1a4cfbd4e89b813c494503af947796416e"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Understanding Complementarity Among Process Reward Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.19505v1` (published 2026-12-12, updated 2026-12-12; live abs label `v1`; primary category `cs.AI`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`PRM Complementarity`).
- **Official GitHub repo (HTTP 200 verified 2026-12-15):** [https://github.com/DeakinAINLP/PRM](https://github.com/DeakinAINLP/PRM)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Process reward models (PRMs) score intermediate steps of LLM reasoning, yet different designs are usually studied separately, leaving their relationships and potential gains from fusion unclear. We present a unified study of PRM complementarity and fusion: we organize the design space along four dimensions, instantiate nine representative PRMs on one frozen policy, and evaluate them on shared candidate pools for medical multiple-choice reasoning. The PRMs reach similar selection accuracy but behave differently in how they rank candidates, where they place their signal, and which aggregator they favor; they are complementary, erring on substantially different questions and each recovering many of the others' failures. To guide the design of complementary PRMs, we relate this error overlap to differences in supervision and scoring objectives, and find that it follows how the PRMs are constructed. We systematically compare learned and training-free fusion at the step and trajectory levels across different PRM combinations. On MedQA, learned step-level fusion of the Correctness and Progress PRMs performs best, reaching 0.730 accuracy, 2.3 points above the stronger member. With the MedQA PRMs frozen, adapting only the fuser reaches 0.670 on PubMedQA, versus 0.590 for the stronger member and 0.601 without adaptation; on MATH-500, fusing two public math PRMs reaches 0.817 versus 0.804 for the stronger one. Code: https://github.com/DeakinAINLP/PRM

## Triage summary (abstract-level; NOT full-text audited)

- Unified audit of 9 PRMs showing supervision-driven error complementarity and step-level fusion gains across MedQA, PubMedQA, and MATH-500.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
