---
type: paper
provenance: external-literature
paper_id: PPR-DOI-265558B9ED2F7AC8
title: "Learning What to Remember: A Cognitively Grounded Multi-Factor Value Model for Agentic Memory"
authors: ["Zhibao Chen", "Qian Cheng"]
year: 2026
doi: "10.48550/arxiv.2606.12945"
doi_type: arxiv-repository-doi
arxiv: "2606.12945v3"
arxiv_id: "2606.12945"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.12945"
latest_url: "https://arxiv.org/abs/2606.12945"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_track: "Tasks-Envs-Benchmarks-Verifiers"
digest_subcluster: "C6"
digest_listing_type: "replace"
digest_priority: P2
review_depth: abstract-only
pdf_saved: false
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: dec17-three-track-extension
digest_source: "[[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|December 17 three-track digest synthesis]]"
tags: [paper, external-literature, digest-20261217-three-track, rl-envs-benchmarks-verifiers, metadata-only]
---

# Learning What to Remember: A Cognitively Grounded Multi-Factor Value Model for Agentic Memory

> **Verification boundary:** Identity, ordered authors, year, version, categories, and DataCite repository DOI were verified against the official arXiv export API and DataCite API on 2026-12-17, with live `arxiv.org/abs/` withdrawal check. Findings below are first-party digest triage (author-reported, unverified by reproduction; `pdf_saved: false`). Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (`2606.12945v3`, published `2026-06-11T06:17:31Z`, updated `2026-12-16T12:48:06Z`).
- Primary category: `cs.AI` | Categories: `cs.AI`.
- Verified GitHub repository: —.
- Positive-evidence eligibility: **not assessed** (`RECALL_GATE_BLOCKED`).

## Abstract-level triage (author-reported; full text NOT read)

- **Track / Subcluster:** `Tasks-Envs-Benchmarks-Verifiers` / `C6` | **Priority:** `P2` | **Depth:** abstract-only.
- **Triage summary:** Proposes a 7-factor agentic memory value model and isolates an evaluation-integrity pitfall where scoring relevance against the held-out question inflates retention to 0.979 offline (91.2% streaming) on LongMemEval-S and 90.2% on LoCoMo, conflating retrieval with consolidation-time forgetting.
- **Boundary:** Abstract-only triage from December 17, 2026 arXiv listing (replace, source pool `outside_1`); methods, tables, multi-seed variance, and limitations have not been audited from full text.

## Author abstract (official arXiv API)

Long-running LLM agents accumulate histories far larger than any context window, forcing triage over what to encode, forget, and retrieve under a fixed budget. Production systems usually rely on query similarity or recency, both mis-specified for forgetting because eviction occurs at consolidation time, before the future query is known. We propose a multi-factor memory value function $V(m)=\sum_i w_i f_i(m)$ over seven cognitively grounded factors (emotional intensity, goal relevance, value alignment, self/user relevance, task utility, reliability, and usage history), with non-negative weights learned from retention objectives by a gradient-free optimiser. We also isolate an evaluation pitfall: scoring relevance against the held-out question (an oracle) inflates similarity retention to 0.979 offline (91.2% streaming) on LongMemEval-S and 90.2% on LoCoMo, measuring retrieval rather than forgetting. Under blind consolidation against the session topic, similarity drops to 0.286 offline (14.3% streaming on LongMemEval-S; 35.8% on LoCoMo) and rankings invert. On offline LongMemEval-S (479 cases, 30% keep), learned weights retain $0.770 \pm 0.011$ vs. 0.658 (uniform), 0.518 (self-only), and 0.350 (turn recency), with strict out-of-fold bootstrap 95% CIs above zero ($B=6{,}000$) and an MLP tie ($+0.003 \pm 0.013$). Under causal streaming (8,192 tokens, 229 evidence-disjoint test questions), learned weights retain 64.8% vs. 48.1% (uniform, +16.7 pp) and 55.1% (role+recency, +9.8 pp), and reach 34.9% full-test paired QA accuracy vs. 26.2% for uniform (+8.7 pp, 95% CI [2.6, 14.8]) and 32.3% for role+recency (+2.6 pp, [-4.3, 9.6]). Zero-shot transfer to symmetric LoCoMo dialogues (1,527 questions) does not beat recency or uniform QA, indicating that learned weights capture workload structure. Code reproduces locally with no API calls.

## Provenance & links

- arXiv abstract: https://arxiv.org/abs/2606.12945
- arXiv PDF (version-pinned): https://arxiv.org/pdf/2606.12945v3
- DataCite DOI: https://doi.org/10.48550/arxiv.2606.12945
- Three-track synthesis: [[syntheses/digest-20261217/SYN-DIGEST-20261217-THREE-TRACK|SYN-DIGEST-20261217-THREE-TRACK]]
- Collection index: [[papers/sweep-20261217-saferl-rlenvs/README|December 17 SafeRL & Tasks/Envs/Benchmarks/Verifiers collection]]
