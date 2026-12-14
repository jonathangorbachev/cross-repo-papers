---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1D3E1C06C9AF055C
title: "HistoGym: Benchmarking Whole-Slide Navigation Agents Against Pathologists under an Observation Budget"
authors: ["Zhi-Bo Liu", "Yuchen Zhang", "Jia Shen", "Jizhao Wang", "Qidong Liu", "Chen Li"]
year: 2026
doi: "10.48550/arxiv.2612.18471"
doi_type: arxiv-repository-doi
arxiv: "2612.18471v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18471"
latest_url: "https://arxiv.org/abs/2612.18471"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
github_repos: ["https://github.com/zhibo-liu/histogym"]
arxiv_comment: "10 pages, 6 figures, 6 tables. Code: https://github.com/zhibo-liu/histogym"
sweep_id: sweep-20261214-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "HistoGym"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "6d44320c0a736ab78918e34020ee3f99891112a913aadfbb1dc2e0cbbc16cd04"
datacite_json_sha256: "e1fa7e2ce90d6031dc9daff35ac6f368bdc1bab5dee7e9e8a0c80201b151620e"
arxiv_abs_html_sha256: "bc0ca57ee0d0d00c191313b5531ae8ebfd17acd495f7081ca5a2626756bda2a7"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261214-rl-envs-update
tags: [paper, external-literature, sweep-20261214-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# HistoGym: Benchmarking Whole-Slide Navigation Agents Against Pathologists under an Observation Budget

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2612.18471v1` (published 2026-12-11, updated 2026-12-11; live abs label `v1`; primary category `cs.CV`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`HistoGym`).
- **Official GitHub repo (HTTP 200 verified 2026-12-14):** [https://github.com/zhibo-liu/histogym](https://github.com/zhibo-liu/histogym)
- **arXiv comment:** 10 pages, 6 figures, 6 tables. Code: https://github.com/zhibo-liu/histogym
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Pathologists find a lesion by viewing a small part of a slide at changing magnifications, whereas most models read every high-magnification tile. Navigation models are proliferating, but they were tested on different data and tasks and cannot be compared with one another or with pathologists. We formulate whole-slide navigation as a sequential decision problem on the image pyramid: an agent pans and zooms from a starting window to a tumour tile at twenty-fold magnification, and its cost is the number of tiles it views. We present HistoGym, an open benchmark with verified-solvable episodes at nine starting-window sizes and three lesion sizes on public breast-cancer lymph-node slides. It compares six families of methods with the recorded viewing of nineteen pathologists on the same slides. The results reveal a divide. Methods that score candidate regions with a tile-level tumour classifier find more lesions the more they view, reaching 87% near the budget at which pathologists bring the lesion into view in 77% of readings. Agents trained by reinforcement or imitation learning, or driven by vision-language models, find at most 24% of lesions from the whole slide, and all fall below 50% once the starting window reaches 8 mm. One low-magnification view shows whether tumour lies below it but not which way to move; direction comes from comparing candidates, which these agents do not learn. As this explanation predicts, scoring every tile at a magnification where small lesions are visible raises classifier-guided search from 34% to 87%. HistoGym is available on GitHub (https://github.com/zhibo-liu/histogym).

## Triage summary (abstract-level; NOT full-text audited)

- Open sequential-navigation benchmark over whole-slide pathology image pyramids with verified-solvable episodes under an observation budget benchmarked against 19 pathologists.
- **Collection index:** [[papers/sweep-20261214-rl-envs-update/README|RL Environments, Evals & Tasks Dec 14 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
