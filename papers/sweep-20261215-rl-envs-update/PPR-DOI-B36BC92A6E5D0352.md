---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B36BC92A6E5D0352
title: "How Much Do LLM-as-a-Judge Design Choices Matter? A Systematic Comparison of Prompt Designs, Rating Scales, and Models"
authors: ["Laurène Vaugrante", "Thilo Hagendorff"]
year: 2026
doi: "10.48550/arxiv.2610.05094"
doi_type: arxiv-repository-doi
arxiv: "2610.05094v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.05094"
latest_url: "https://arxiv.org/abs/2610.05094"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
github_repos: []
sweep_id: sweep-20261215-rl-envs-update
sweep_cluster: "C7: Benchmark & Task Engineering Methodology"
short_label: "LLM-as-a-Judge Design Choices"
review_depth: metadata-and-abstract-level-by-first-party-sweep
arxiv_api_bytes_sha256: "4b7fd8055ef80a49951d60a402f3ef200f8665222d301026a032cc5430e2d3b8"
datacite_json_sha256: "a243167b507653b6e57fa29b51c0b84b0d3ca10f31952529ce2f6cd6a96655cd"
arxiv_abs_html_sha256: "038706ba5b76ba4ec5fea38b68a71f53e5f3667efa5f0cd182f7c74ee3589c52"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-requested-sweep-20261215-rl-envs-update
tags: [paper, external-literature, sweep-20261215-rl-envs-update, rl-environments, agent-evals, verifiers, metadata-only]
---

# How Much Do LLM-as-a-Judge Design Choices Matter? A Systematic Comparison of Prompt Designs, Rating Scales, and Models

> **Verification boundary:** identity, ordered listed authors, year, current version (`v2`), and landing page were re-derived from retrieved official arXiv export-API bytes, DataCite DOI bytes, and the live arXiv abstract page (exact title, ordered authors, DOI, and landing URL match). This note is **metadata/abstract-level**: full text, proofs, tables, and experiments have **not** been audited for this note. Repository DOI establishes neither journal publication nor peer review.

## Record status

- **Active arXiv record:** `2610.05094v2` (published 2026-10-04, updated 2026-12-14; live abs label `v2`; primary category `cs.CL`).
- **Digest source:** Shortlisted in Tuesday, December 15, 2026 digest (`attachments/arxiv-digest-20261215/appendix-shortlist.md`).
- **Sweep cluster:** C7: Benchmark & Task Engineering Methodology (`LLM-as-a-Judge Design Choices`).
- **Eligibility:** `positive_evidence_eligible: false`; `scientific_claim_eligibility: not-assessed`.

## Official arXiv abstract

Researchers increasingly use Large Language Models as judges (LLM-as-a-judge) to evaluate model outputs. Yet there are no standards for how to design these judges. They typically choose the prompt, scale, and model intuitively. If these choices change the judge's verdicts, two studies can reach different conclusions about the same facts. To provide an empirical basis for judge design, we evaluate 10 reasoning models across multiple designs on two tasks: a scalar rating of sentence sentiment and toxicity (n=500 sentences each), and a binary accuracy classification of question-answer pairs. For the rating tasks, judges differ significantly from the human ground truth, but the differences are small enough to consider most judges reliable (mean absolute deviation of 0.11 points on a 1 - 7 scale); toxicity judges even outperform standard classifiers. This holds for evenly distributed datasets: the rating distribution reveals that judges rate more extremely than humans, under-rating items that annotators placed low and over-rating those placed high, with stronger biases when ambiguity increases. Judges are also highly accurate on the classification task (96.5%). However, design choices can produce shifts: changing the rating scale alone can shift bias by up to 0.93 points (rating task), and while accuracy is rarely affected, design choices consistently shift judge leniency (classification task; drop of 28.9 percentage points with detailed prompts, and up to 56.1 when switching models). Counterintuitively, lower reasoning effort affects neither accuracy nor leniency. Across both tasks, model identity is the dominant source of variance. These findings suggest that while LLM judges are broadly trustworthy in aggregate, design choices can be meaningful sources of variance. We intend this study as a methodological reference for designing more robust and replicable LLM-as-a-judge pipelines.

## Triage summary (abstract-level; NOT full-text audited)

- Evaluates 10 reasoning LLM judges quantifying up to 28.9pp prompt-induced and 56.1pp model-induced leniency shifts.
- **Collection index:** [[papers/sweep-20261215-rl-envs-update/README|RL Environments, Evals & Tasks Dec 15 Update]]
- **Sweep synthesis & GitHub directory:** [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261215]] (extending [[SYN-RL-ENVIRONMENTS-AND-EVALS-UPDATE-20261214]] and [[SYN-RL-ENVIRONMENTS-AND-EVALS-20261213]])
