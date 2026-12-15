---
type: paper
provenance: external-literature
paper_id: PPR-DOI-43437DEBA1E875B4
title: "Right Verdict, Right Evidence: Evidence-Contract Post-Training for Vulnerability Detection"
authors: ["Yihao Hu", "Xianglong Zeng", "Pan Wang", "Yitong Lin", "Hang Wang", "Yiwen Zhao", "Yuchen Mao", "Li Hu", "Zhihao Wen"]
year: 2026
doi: "10.48550/arxiv.2612.19788"
doi_type: arxiv-repository-doi
arxiv: "2612.19788v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19788"
latest_url: "https://arxiv.org/abs/2612.19788"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "VulEvidence"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3ee109f7c952dfbf409fa731ec7df9c1e4654cfccdf9d230e16f76e597b15867"
datacite_json_sha256: "59da99bf1ca79dc51aa330b3193f5b6117f6cc321d57f4e7d158dc3a8688c077"
arxiv_abs_html_sha256: "4bb04de76cfac377d9145744c8bdcf0210e0d3f790a79f52714d813e28b79f93"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# Right Verdict, Right Evidence: Evidence-Contract Post-Training for Vulnerability Detection

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.19788v1` (published 2026-12-12, updated 2026-12-12; live abs label `v1`; primary category `cs.CR`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`VulEvidence`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

LLM-based vulnerability detectors are often trained and judged on their verdicts, yet a correct verdict can have unsupported evidence. We call this verdict-evidence decoupling and show that it is measurable: fine-tuning on labels alone raises accuracy while the supporting evidence gets worse. We present VulEvidence, which makes the evidence part of the target. A typed Evidence Contract, comprising the verdict, execution trace, root cause or guard, security impact, and cited program entities, makes source-evidence claims explicit for auditing; evidence-contract post-training learns contracts from four complementary views of vulnerable-patched pairs and aligns them with a reward that scores grounding as well as the verdict; and VulEvidence-Bench scores outputs against expert-audited references written in the same contract. On BenchVul, VulEvidence raises Qwen3-4B accuracy from 71.4% to 83.5% (85.0% with Qwen3-8B), surpassing prompted frontier models in both accuracy and evidence quality as well as published task-specific detectors, and its findings in real codebases have earned 12 CVEs. One contract, shared by training, alignment, and evaluation, lets a detector's verdict and its evidence improve together.

## Triage summary (abstract-level; NOT full-text audited)

- Typed Evidence Contract + grounding-reward RL + VulEvidence-Bench eliminating verdict-evidence decoupling in vulnerability detection (12 real CVEs).
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
