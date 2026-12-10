---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E313B5DE968E51A7
title: "Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR"
authors: ["Xiangyu Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.14065"
doi_type: arxiv-repository-doi
arxiv: "2612.14065v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14065"
latest_url: "https://arxiv.org/abs/2612.14065"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "fc1f62b0bf93c7c45ede5021b96c91db96a5ea149ea27aea919c7ca9196a9520"
arxiv_abs_html_sha256: "077879095da19e879911011be065aa792b6ed2d1b4fb7ca7009ed00910a9a1c5"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR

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

- `Digest: December 10`; ledger line 142; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Which Way Does the Bias Go? The Implied Objectives of Reward-Dependent Sampling in RLVR** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): On Qwen2.5-Math-1.5B under a hard 30k rollout cap, stopped-sum improves GSM8K sampled accuracy over GRPO (0.830/0.726 vs. 0.794/0.672 val/test) and raises MATH500 pass@1 to 0.463 vs. 0.382 (with MATH L3–5 retraining preserving the 0.434, 0.373, 0.339 ordering over GRPO and RA-balance). Across seeds, stopped-sum improves MATH500 pass@1 by 8.8 percentage points over GRPO, of which the fixed-EMA predictable-baseline control accounts for 5.5 points and adaptive stopping accounts for 3.3 (CI [+2.7, +3.9]), while proving DAPO refill preserves relative prompt weights up to 1/m̄(θ). ([full text](https://arxiv.org/pdf/2612.14065v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Clarifies RLVR post-training by proving that DAPO-style batch refill preserves relative prompt weights up to 1/m̄(θ) while pool downsampling introduces selection bias, and showing that keeping all rollouts with a predictable baseline drives most pass@1 gains over GRPO. Bounded to LoRA-tuned Qwen2.5-Math-1.5B on GSM8K and MATH L3-5, a deployed loss whose KL regularization, clipping, AdamW, and reward-dependent group averaging by N_s break single-objective exactness, and learning-rate schedule differences that prevent fully isolating adaptive stopping from the baseline (with middle appendices omitted). ([full text](https://arxiv.org/pdf/2612.14065v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Stopped-sum outperforms GRPO on GSM8K validation and test sampled accuracy at a matched 30k rollout budget. — 0.830/0.726 vs. 0.794/0.672 (p. 6): "At equal generated rollout budgets, stopped-sum outperforms GRPO on both validation and test sets (0.830/0.726 vs. 0.794/0.672), at a small cost in greedy accuracy."
- Under the hard 30k rollout cap, stopped-sum increases MATH500 pass@1 over GRPO. — 0.463 vs. 0.382 (p. 6): "Under the hard 30k rollout cap, stopped-sum achieves even larger gains over GRPO (0.463 vs. 0.382 on MATH500), with statistically significant pass@1 improvements on all four sufficiently powered benchmarks."
- Adaptive stopping yields a secondary pass@1 increment beyond the predictable baseline, though learning-rate schedules confound full isolation. — +3.3 pp (CI [+2.7, +3.9]) of +8.8 pp total (p. 7): "The predictable baseline thus accounts for most of the gain. However, differences in learning-rate schedules prevent us from fully isolating the effect of stopping (Appendix A.2)."
- Accuracy comparisons do not generalize beyond Qwen2.5-Math-1.5B in the paper's experiments. — Qwen2.5-Math-1.5B only (p. 26): "The accuracy results of this paper are for Qwen2.5-Math-1.5B only, and we make no claim about other model families."

- Boundary (search pipeline): Seed counts for the main GSM8K and MATH L3-5 runs are not summarized in the main text tables (exact-sum and Llama checks are single seed 42, and AIME24 pass@32 varies between seeds 42 and 1234), and the MATH L3-5 family check on Llama-3.2-3B-Instruct stalls at flat rewards, leaving cross-family transfer of accuracy gains unresolved.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14065v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14065
- Versioned PDF: https://arxiv.org/pdf/2612.14065v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14065 (captured bytes SHA-256 `fc1f62b0bf93c7c45ede5021b96c91db96a5ea149ea27aea919c7ca9196a9520`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14065.html` (SHA-256 `077879095da19e879911011be065aa792b6ed2d1b4fb7ca7009ed00910a9a1c5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 142

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
