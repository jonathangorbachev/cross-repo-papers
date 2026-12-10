---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5E63F9DE69FC8D77
title: "Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning"
authors: ["Xinyu Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.00091"
doi_type: arxiv-repository-doi
arxiv: "2612.00091v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00091"
latest_url: "https://arxiv.org/abs/2612.00091"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd"
datacite_json_sha256: "a080321d48f3bde1a810702f5e5142fefdda0327a1d698406c200a316fc3e569"
arxiv_abs_html_sha256: "5a3a6d43809e71d130580ab78afb5807b9f58a2b7cabaad05aacbccbe1e1fbc3"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning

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

- `Digest: November 30–December 3`; ledger line 215; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Gradient-Aware Scheduling: Coupling Curriculum and Staleness for Async Reinforcement Learning** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 348 GRPO runs (primarily Qwen2.5-Coder-1.5B-Instruct LoRA on MBPP, 4+ seeds per main comparison), the author finds that uncorrected stale updates collapse to zero pass rate in 7 of 26 runs at lags of 2 to 16 updates, whereas using the clipped behaviour-policy ratio preserves on-policy pass rate at lags 2, 4, and 8 (82.2, 83.2, and 81.1% vs. 80.8% on-policy) while lags 16 and 32 cost 2.5 and 7.7 points on-policy and leave held-out MBPP and HumanEval within noise. In an emulated eight-actor system, keeping all samples with the clipped ratio matches synchronous rounds (79.2 vs. 79.5% on-policy) at 1.9 times the update speed (206 s vs. 388 s virtual time), whereas every stale-sample rejection gate tested—including GAS's original rule (−7.4 points on-policy, −6.3 held-out MBPP), version caps, and a divergence threshold—lowers pass rate by 1.3 to 10.5 points while sequence divergence scales as L^0.98 τ^1.30 without the 39-fold curvature rise claimed for the top Hessian eigenvalue (measured here via the Fisher spectrum). ([full text](https://arxiv.org/pdf/2612.00091v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly informs asynchronous post-training RL infrastructure by showing that clipped importance ratios plus keeping all rollouts outperform staleness-rejection gates, and that sequence divergence in nats (tracked via the free unbiased estimator) transfers across tasks where fixed update-lag caps fail (e.g., lag 4 is free on MBPP code at 0.015 nats median divergence but costs 17.0 points on-policy on GSM8K at 0.57 nats). Limited to short LoRA runs (150 updates / 36,000 samples on 1.5B, 80 updates on 7B), trace-driven virtual-time async emulations rather than live distributed clusters, an untested length-prioritized scheduler recommendation, and single-step unclipped on-policy baselines for controlled-lag comparisons. ([full text](https://arxiv.org/pdf/2612.00091v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Uncorrected stale updates cause abrupt training collapse to zero pass rate even at small lags. — 7 of 26 runs collapse (lags 2–16); 3 of 4 on GSM8K (lag 4) (p. 2): "Trained on stale samples without the behaviour-policy ratio, the policy collapses to a zero pass rate in 7 of 26 runs at lags of 2 to 16 learner updates, and in three of four runs on GSM8K at a lag of 4."
- With the clipped importance ratio, moderate uniform lags match or exceed single-step on-policy pass rates. — 82.2, 83.2, and 81.1% vs. 80.8% on-policy (p. 4): "Lags of 2, 4 and 8 finish at 82.2, 83.2 and 81.1% against 80.8% on-policy; the gain at τ = 4 is outside the seed interval."
- Sequence-level KL divergence scales nearly linearly in generated token length L and superlinearly in lag τ, rather than following an abstract difficulty index. — log D = −6.27 + 0.98 log L + 1.30 log τ (R2 = 0.98) (p. 4): "Across the thirty level-by-lag cells, log D = −6.27 + 0.98 log L + 1.30 log τ with R2 = 0.98."
- In an emulated eight-actor async system, the original GAS rule discards most non-trivial levels and substantially degrades both on-policy and held-out pass rates. — −7.4 points on-policy; −6.3 points held-out MBPP (p. 6): "In a system whose lags are 3 to 6 it keeps 93% of level 1, 13% of level 2 and nothing above (Figure 4(b)); the policy then trains almost only on the easiest completions and finishes 7.4 points lower on-policy and 6.3 lower on held-out MBPP."

- Boundary (search pipeline): In the 8-actor emulation, held-out differences across non-collapsed learners are modest (57.4 to 59.7% on MBPP test from 52.1% untrained), and the 7B model was run for only 80 updates (where uncorrected training did not collapse within 80 updates at 5 × 10−5, though one of four runs at 10−4 lost held-out accuracy). Furthermore, the proposed practical scheduler (prioritizing long rollouts and letting short ones wait) was inferred from selective-staleness experiments rather than implemented and benchmarked end-to-end.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.00091v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.00091
- Versioned PDF: https://arxiv.org/pdf/2612.00091v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-16.xml` (SHA-256 `c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00091 (captured bytes SHA-256 `a080321d48f3bde1a810702f5e5142fefdda0327a1d698406c200a316fc3e569`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00091.html` (SHA-256 `5a3a6d43809e71d130580ab78afb5807b9f58a2b7cabaad05aacbccbe1e1fbc3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 215

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
