---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FE6BEF9BDE723464
title: "Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training"
authors: ["Zhenhao Zhang", "Shuang Feng", "Xinyi Yang"]
year: 2026
doi: "10.48550/arxiv.2612.19411"
doi_type: arxiv-repository-doi
arxiv: "2612.19411v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19411"
latest_url: "https://arxiv.org/abs/2612.19411"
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
categories: ["cs.AI", "cs.DC", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-15
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882"
datacite_json_sha256: "133eee301b6b4d226a13608ce90d4ed3e6e8d685e947c4ce89a954a34c730dfd"
arxiv_abs_html_sha256: "b16549125e582141275020529c556d1902c060a77f8137d2e201429d4cca4094"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 15`; ledger line 163; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Beyond the Reward Curve: Profiling and Predicting the Systems Cost of RL Post-Training** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across 243 Qwen3-Base runs (0.6B, 1.7B, and 4B) on MATH in verl/vLLM, the authors report that synchronous GRPO is the cheapest default (168.1, 205.5, and 265.6 s/update) versus PPO (237.0, 327.6, and 413.7 s) and DAPO (214.1, 303.6, and 426.5 s, discarding 58–62% of generated response tokens), while SortedRL-style scheduling cuts GRPO request idle at 0.6B from 51.2% to 30.7% yet slows updates to 202.6 s by discarding 27.7% of tokens. Update time grows only a median 1.23× from 0.6B to 1.7B (2.89× parameters) across 63 configurations, and a phase-level FLOP/byte cost model fails when frozen at 0.6B (128.6% MAPE, 1.92–3.33× overprediction at 1.7B) but forecasts 4B ex ante with 12.0% MAPE overall (2.2% on defaults) once fitted on 0.6B and 1.7B. ([full text](https://arxiv.org/pdf/2612.19411v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Directly informs RL post-training compute budgeting and systems scheduling by showing that request idle and GPU utilization poorly track wall-clock cost when rollout schedulers trade idle for discarded speculative tokens, and that single-size FLOP regressions fail to extrapolate across model scales. Restricted to single-node 1–2 A100 40GB runs with FSDP2 CPU offloading on Qwen3-Base (0.6B–4B) up to 100 updates on MATH, with single-seed workload sweeps, non-tuned algorithm hyperparameters, single-node on-policy scheduler ports rather than distributed disaggregated engines, and offsetting generation/training phase errors (1.37× vs 0.90×) in the 4B forecast. ([full text](https://arxiv.org/pdf/2612.19411v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Algorithm choice dominates default update time at 0.6B and 4B, and Sync DAPO discards 58–62% of generated response tokens. — PPO 237 s vs GRPO 168 s (0.6B), PPO 414 s vs GRPO 266 s (4B); DAPO discards 58–62% (p. 2): "At the default workload, synchronous PPO takes 237 seconds per update versus 168 for GRPO at 0.6B and 414 versus 266 at 4B. Synchronous DAPO discards 58–62% of its generated response tokens via dynamic sampling."
- Sorted reduces GRPO request idle at 0.6B but increases update time, and four of six scheduler ports are slower than Sync at every size. — GRPO request idle 51.2% -> 30.7%, update time 168 -> 203 s at 0.6B; 4/6 ports slower than Sync (p. 2): "Sorted cuts GRPO request idle from 51.2% to 30.7% at 0.6B, yet raises update time from 168 to 203 seconds. Four of six scheduler ports are slower than Sync at every size, and only PPO Tail is never slower."
- Update time scales sublinearly with parameter count from 0.6B to 1.7B and from 1.7B to 4B. — 2.89× parameters -> median 1.23× update time (0.6B to 1.7B); 1.26–1.44× update time (1.7B to 4B) (p. 7): "With 2.89× the parameters, default update time rises 1.08–1.42×, with a median of 1.23× over 63 configurations. From 1.7B to 4B, it rises 1.26–1.44× in seconds per update, or 2.53–2.89× in GPU-seconds on two GPUs."
- The ex ante 4B cost model fitted on 0.6B and 1.7B achieves 12.0% MAPE overall and 2.2% on the nine defaults. — 12.0% MAPE overall (63 configs), 2.2% MAPE on 9 defaults, 13.6% MAPE on 54 sweeps (p. 9): "Across all 63 configurations, the 4B forecast has 12.0% MAPE. MAPE is 2.2% on the nine defaults and 13.6% on the 54 sweeps, with a peak error of 42.4% for GRPO Tail at P = 64."

- Boundary (search pipeline): Because 4B runs moved from 1 GPU to 2 GPUs with an assumed 0.85 parallel efficiency and shared non-negative intercepts, the 4B forecast's 12.0% overall error masks offsetting phase errors (1.37× for generation vs. 0.90× for training) and systematic bias when halving (+24.3%, +25.8%) or doubling (-10.9%, -11.2%) sequences per update; scheduler ports are single-node on-policy adaptations rather than disaggregated async engines, and workload sweeps are single-seed.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.19411v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.19411
- Versioned PDF: https://arxiv.org/pdf/2612.19411v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-03.xml` (SHA-256 `86317e1c9a7788b050ccb4663605c9e05ed5777efce20865e0f45a432a50e882`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19411 (captured bytes SHA-256 `133eee301b6b4d226a13608ce90d4ed3e6e8d685e947c4ce89a954a34c730dfd`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19411.html` (SHA-256 `b16549125e582141275020529c556d1902c060a77f8137d2e201429d4cca4094`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 163

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
