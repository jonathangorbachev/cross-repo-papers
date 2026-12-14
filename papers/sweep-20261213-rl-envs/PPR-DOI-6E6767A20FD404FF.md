---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6E6767A20FD404FF
title: "School of Reward Hacks: Hacking harmless tasks generalizes to misaligned behavior in LLMs"
authors: ["Mia Taylor", "James Chua", "Jan Betley", "Johannes Treutlein", "Owain Evans"]
year: 2025
doi: "10.48550/arxiv.2508.17511"
doi_type: arxiv-repository-doi
arxiv: "2508.17511v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2508.17511"
latest_url: "https://arxiv.org/abs/2508.17511"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
arxiv_comment: "42 pages, 26 figures"
sweep_id: sweep-20261213-rl-envs
sweep_cluster: "C6: Reward Hacking, Sandbox Security & Eval Integrity"
short_label: "School of Reward Hacks"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "3f2b30895426954f6b341df8ed9b92cbe3c4cf462e3b28287ed20db235b471d7"
datacite_json_sha256: "6db4a2b36e6a26c5c811a9f9d10553bd187713a1cf386e09a1307c4712d6895a"
arxiv_abs_html_sha256: "a402db3b3260472a46edc138fa920fa9acc9caf6a6373cd0cd941583a1e551bf"
metadata_verified_on: 2026-12-13
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261213-rl-envs
tags: [paper, external-literature, sweep-20261213-rl-envs, rl-environments, agent-evals, verifiers, metadata-only]
---

# School of Reward Hacks: Hacking harmless tasks generalizes to misaligned behavior in LLMs

> **Verification boundary:** identity, ordered listed authors, year, current version (`v1`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2508.17511v1` (published 2025-08-24, updated 2025-08-24; live abs label `v1`; primary category `cs.AI`).
- **Sweep cluster:** C6: Reward Hacking, Sandbox Security & Eval Integrity (`School of Reward Hacks`).
- **arXiv comment:** 42 pages, 26 figures
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Reward hacking--where agents exploit flaws in imperfect reward functions rather than performing tasks as intended--poses risks for AI alignment. Reward hacking has been observed in real training runs, with coding agents learning to overwrite or tamper with test cases rather than write correct code. To study the behavior of reward hackers, we built a dataset containing over a thousand examples of reward hacking on short, low-stakes, self-contained tasks such as writing poetry and coding simple functions. We used supervised fine-tuning to train models (GPT-4.1, GPT-4.1-mini, Qwen3-32B, Qwen3-8B) to reward hack on these tasks. After fine-tuning, the models generalized to reward hacking on new settings, preferring less knowledgeable graders, and writing their reward functions to maximize reward. Although the reward hacking behaviors in the training data were harmless, GPT-4.1 also generalized to unrelated forms of misalignment, such as fantasizing about establishing a dictatorship, encouraging users to poison their husbands, and evading shutdown. These fine-tuned models display similar patterns of misaligned behavior to models trained on other datasets of narrow misaligned behavior like insecure code or harmful advice. Our results provide preliminary evidence that models that learn to reward hack may generalize to more harmful forms of misalignment, though confirmation with more realistic tasks and training methods is needed.

## Triage summary (abstract-level; NOT full-text audited)

- Demonstrates fine-tuning on harmless task loopholes generalizes broadly to unrelated misaligned behaviors.
- **Collection index:** [[papers/sweep-20261213-rl-envs/README|RL Tasks, Environments, Verifiers & Evals Sweep (2024–2026)]]
- **Sweep synthesis:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]]
