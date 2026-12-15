---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5A64FF564B163BF1
title: "Dust: Small Open Models That Write 3D Assets as Code"
authors: ["Thibault Neveu", "Andrea Loy", "Lucy Paureau", "Maëlys Jusseaux", "Glenn Avezoux", "Fadwa Qorchi", "July Rabot"]
year: 2026
doi: "10.48550/arxiv.2612.20963"
doi_type: arxiv-repository-doi
arxiv: "2612.20963v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20963"
latest_url: "https://arxiv.org/abs/2612.20963"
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
categories: ["cs.CV", "cs.GR", "cs.LG"]
primary_category: "cs.CV"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C1: Automated RL Env & Task Synthesis"
short_label: "Dust (Sand3D)"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "dc5586cacb571bd0abd0947fae871d06ec6711cf9e2a24591abdeb040ab4109f"
datacite_json_sha256: "bdd695cbae950ed23c7599e02b0b05882f9833f00d1ee775fb97c45fab2e0285"
arxiv_abs_html_sha256: "828d8fea980eb731f84082201cf930c6a2664a3eadc68c19ff54916e4b2b916c"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Dust: Small Open Models That Write 3D Assets as Code

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.20963v1` (published 2026-12-13, updated 2026-12-13; live abs label `v1`; primary category `cs.CV`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C1: Automated RL Env & Task Synthesis (`Dust (Sand3D)`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Frontier language models write programs that build 3D assets. Small open models rarely do, and we argue that what they lack is structured training data. We propose a three-part recipe, starting with Sand3D: a compact Python language for 3D modeling, in which we write, with one structure, a corpus of more than 110,000 industrial, hard-surface and organic assets that we release. A model is fine-tuned on this corpus, then trained by reinforcement learning with a reward that checks validity, connectivity and absolute scale on top of appearance and geometry. The resulting models, Dust, have 2B to 9B parameters and write each program in a single attempt. On three 3D generation benchmarks, the 9B model is ahead of every open model we evaluate in rigid F1, up to a mixture of experts of 2.8T parameters, and on 3DCodeBench our models are statistically indistinguishable in shape from two of the frontier models we evaluate. On 3DCodeBench, fine-tuning takes the base models from almost no valid program to valid programs on two thirds of the tasks, and reinforcement learning then makes nearly all programs build and improves their shapes. Controlled studies at equal assets show that the language matters: Blender Python programs are a median 2.8 times as long as their Sand3D programs, and on articulated assets, training in Sand3D nearly doubles the build rate of the SDK they were written in.

## Triage summary (abstract-level; NOT full-text audited)

- Compact 3D Python DSL (110k assets) with SFT plus validity/connectivity/geometry RLVR training 2B-9B models matching frontier shape on 3DCodeBench.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
