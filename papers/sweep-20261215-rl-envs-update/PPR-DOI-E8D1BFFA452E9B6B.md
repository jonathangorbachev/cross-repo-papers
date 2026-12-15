---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E8D1BFFA452E9B6B
title: "CatchBench: When Can an Agent Failure Be Caught?"
authors: ["Yue Zhao", "Mengyuan Li", "Ruolin Li", "Prince Zizhuang Wang", "Shuli Jiang", "Linsey Pang", "Prakhar Mehrotra", "Xiongye Xiao", "Xiyang Hu"]
year: 2026
doi: "10.48550/arxiv.2608.22808"
doi_type: arxiv-repository-doi
arxiv: "2608.22808v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2608.22808"
latest_url: "https://arxiv.org/abs/2608.22808"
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
categories: ["cs.LG", "cs.MA", "cs.PF"]
primary_category: "cs.LG"
github_repos: ["https://github.com/yzhao062/catchbench"]
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "CatchBench"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "d805875110b23d5f30e772ad76ca4df19ae7440e03f362dbedeb6b17457a4750"
datacite_json_sha256: "8788ed78843cdba41e9847cf297a5324f95a272eea35ee12460ca8e5df7b632a"
arxiv_abs_html_sha256: "dcc27276fc15868093520866768456e9e88b7963c3d388ea604e7d2a1928dc6c"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# CatchBench: When Can an Agent Failure Be Caught?

> **Verification boundary:** identity, ordered listed authors, year, current version (`v5`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2608.22808v5` (published 2026-08-24, updated 2026-12-12; live abs label `v5`; primary category `cs.LG`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`CatchBench`).
- **Official GitHub repo (HTTP 200 verified 2026-12-15):** [https://github.com/yzhao062/catchbench](https://github.com/yzhao062/catchbench)
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Given an AI agent's run, when can an auditor tell that it failed, and does the score reflect the auditor or the record? This is hard because (i) an auditor often judges a partial record, and (ii) surface properties can give the label away. In this work, we build CatchBench, (to our knowledge) the first benchmark that scores auditors before, during, and after a run, on 1187 configurations and 1162 runs. It scores the same runs live and after they end, and every score sits beside a trivial reader (i.e., a rule or model using at most one surface property). These readers exposed shortcuts in our own boards, and scoring the same runs at several points yields three insights. First, on our SWE-Gym board, run size predicts failures on the finished trace (0.81 ROC-AUC) but not after four steps. Second, reading to the end adds more for frontier LLM judges than four steps, and within a SWE-Gym repository four steps score no better than the request alone. Third, few failures are caught early: with alerts calibrated to 5% false alarms on training runs, frontier judges flag at most a third of failed SWE-Gym runs before they end. On a published safety benchmark, input length alone leads GPT-4o on injection records and trails it on the rest. We call on audit benchmarks to score the same runs at several points and report a trivial reader beside every score.

## Triage summary (abstract-level; NOT full-text audited)

- Scores agent failure auditors before, during, and after 1,162 runs (including SWE-Gym) alongside trivial-reader controls exposing run-length shortcuts.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
