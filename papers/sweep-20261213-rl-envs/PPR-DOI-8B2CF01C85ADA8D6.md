---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8B2CF01C85ADA8D6
title: "Process Reward Models That Think"
authors: ["Muhammad Khalifa", "Rishabh Agarwal", "Lajanugen Logeswaran", "Jaekyeom Kim", "Hao Peng", "Moontae Lee", "Honglak Lee", "Lu Wang"]
year: 2025
doi: "10.48550/arxiv.2504.16828"
doi_type: arxiv-repository-doi
arxiv: "2504.16828v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2504.16828"
latest_url: "https://arxiv.org/abs/2504.16828"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
arxiv_comment: "Add new ablation and minor writing fixes"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C5: Verifiers, Rubrics & Reward Design"
short_label: "ThinkPRM"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "5d546801b09b458dca0982df943d985e5ad56887292f984e1dd049e98f27a3cc"
arxiv_abs_html_sha256: "e5342ecb802151540e3dfc88bc29a7e0974a148cd0bccd13af1f045aa17825b9"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# Process Reward Models That Think

> **Verification boundary:** identity, ordered listed authors, year, current version (`v5`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2504.16828v5` (published 2025-04-23, updated 2025-12-08; live abs label `v5`; primary category `cs.LG`).
- **Sweep cluster:** C5: Verifiers, Rubrics & Reward Design (`ThinkPRM`).
- **arXiv comment:** Add new ablation and minor writing fixes
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Step-by-step verifiers -- also known as process reward models (PRMs) -- are a key ingredient for test-time scaling. PRMs require step-level supervision, making them expensive to train. This work aims to build data-efficient PRMs as verbalized step-wise reward models that verify every step in the solution by generating a verification chain-of-thought (CoT). We propose ThinkPRM, a long CoT verifier fine-tuned on orders of magnitude fewer process labels than those required by discriminative PRMs. Our approach capitalizes on the inherent reasoning abilities of long CoT models, and outperforms LLM-as-a-Judge and discriminative verifiers -- using only 1% of the process labels in PRM800K -- across several challenging benchmarks. Specifically, ThinkPRM beats the baselines on ProcessBench, MATH-500, and AIME '24 under best-of-N selection and reward-guided search. In an out-of-domain evaluation on a subset of GPQA-Diamond and LiveCodeBench, our PRM surpasses discriminative verifiers trained on the full PRM800K by 8% and 4.5%, respectively. Lastly, under the same token budget, ThinkPRM scales up verification compute more effectively compared to LLM-as-a-Judge, outperforming it by 7.2% on a subset of ProcessBench. Our work highlights the value of generative, long CoT PRMs that can scale test-time compute for verification while requiring minimal supervision for training. Our code, data, and models are released at https://github.com/mukhal/thinkprm.

## Triage summary (abstract-level; NOT full-text audited)

- Long-CoT generative process verifiers trained with ~1% of PRM800K labels outperforming discriminative PRMs.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
