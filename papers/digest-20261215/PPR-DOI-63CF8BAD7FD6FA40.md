---
type: paper
provenance: external-literature
paper_id: PPR-DOI-63CF8BAD7FD6FA40
title: "The Correlation Mirage: Benchmark Dependence Collapses for Top-Performing LLMs"
authors: ["Raj Firke", "Rajeswari Kannan"]
year: 2026
doi: "10.48550/arxiv.2612.19047"
doi_type: arxiv-repository-doi
arxiv: "2612.19047v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19047"
latest_url: "https://arxiv.org/abs/2612.19047"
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
categories: ["cs.CL", "cs.AI", "cs.LG", "stat.ME"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "74220c3895c0d20bb4ae72d30c32059928378498ea1313b1317a283b2b742029"
datacite_json_sha256: "11f3c6562b790c264fd35e6a51030cc87d92f4595492b27cdbdd0cc234b6c0f3"
arxiv_abs_html_sha256: "b24d1d9c655997a284161b2d7ac8eba3bbfc962d48c2851d30b555d6a0b278ef"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# The Correlation Mirage: Benchmark Dependence Collapses for Top-Performing LLMs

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

- `Digest: December 15`; ledger line 294; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 15` paper/priority cell (verbatim): **The Correlation Mirage: Benchmark Dependence Collapses for Top-Performing LLMs** · P1 †
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): On 4,497 Open LLM Leaderboard v2 models across 15 benchmark pairs, the authors report that 7 of 15 pairs (47%) follow Frank copulas with zero asymptotic tail dependence (∆BIC up to 585 for MATH×MMLU-Pro at bulk ρS = 0.842), while conditional Spearman drops 50–97% or reverses in the top 20% and top 5% (BBH×MUSR falls from ρS = 0.733 to 0.025 at the top 20% and −0.523 at the top 5%; 54% of top-20 head-to-head comparisons flip between MATH and MMLU-Pro). After deduplicating to 779 models across 714 base-model families, cluster bootstrap supports two of three headline pairs (BBH×MUSR 98%, MATH×MMLU-Pro 96%; BBH×GPQA 76% with ∆BIC CI [−10.5, 78.0] spanning zero), and directional replication holds on kensho/WILD (65 models, 351 pairs, 38% Frank prevalence, 58% mean conditional Spearman drop) and BenchPress (55.9% of 188 pairs with ∆BIC > 2 at n ≥ 35, +10.6pp above Gaussian simulation FPR). ([full text](https://arxiv.org/pdf/2612.19047v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Crucial warning for benchmark curation, scaling-law evaluation, and RL/post-training suite pruning: removing benchmarks with bulk ρS > 0.8 discards signal that differentiates top models and flips over half of top-20 comparisons on MATH vs. MMLU-Pro. Scope is strictly observational on static score matrices (no inference or causal capability-specialization mechanism tested), BBH×GPQA loses 95% ∆BIC significance under base-family deduplication, WILD offers only noisy directional support (neff ≈ 17–21), and pages 10–12 (including the Limitations section) were omitted in the provided text. ([full text](https://arxiv.org/pdf/2612.19047v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Among the top-20 Open LLM Leaderboard v2 models, 54% of head-to-head comparisons flip between MATH and MMLU-Pro despite bulk Spearman ρS = 0.84. — 54% head-to-head flips (top-20 models, ρS = 0.84) (p. 1): "In concrete terms: among the top-20 models, 54% of head-to-head comparisons between two seemingly redundant benchmarks (MATH vs. MMLU-Pro, ρS = 0.84) produce opposite rankings."
- Conditional Spearman collapses and reverses in the upper tail across headline deceptive pairs on OLLM v2. — BBH×MUSR: 0.733 → 0.025 (top 20%) → −0.523 (top 5%) (p. 6): "BBH × MUSR drops from ρS = 0.733 to ρup = 0.025 at the top 20% and continues to ρ = −0.523 at the top 5%; BBH × GPQA drops from 0.861 to 0.434 to −0.278; MATH × MMLU-Pro drops from 0.842 to 0.228 to −0.262 (top 10%)."
- Cluster bootstrap at the base-model-family level (714 clusters, n = 779) preserves ∆BIC > 0 for BBH×MUSR and MATH×MMLU-Pro, while BBH×GPQA spans zero. — BBH×MUSR 98% [3.7, 71.5], MATH×MMLU-Pro 96% [36.9, 139.8], BBH×GPQA 76% [−10.5, 78.0] (p. 14): "Family stability for headline pairs: BBH×MUSR 98% (Frank), MATH×MMLU-Pro 96% (Frank), BBH×GPQA 76% (Frank). ∆BIC confidence intervals: BBH×MUSR [3.7, 71.5], MATH×MMLU-Pro [36.9, 139.8], BBH×GPQA [−10.5, 78.0]."
- BenchPress replicates non-Gaussian excess over Gaussian simulation FPR once sample size reaches n ≥ 35. — 55.9% ∆BIC > 2 (+10.6pp over FPR at n ≥ 35) (p. 7): "At the recommended minimum threshold of n ≥ 35 (188 pairs), 55.9% of pairs show ∆BIC > 2, exceeding the simulation FPR by +10.6 percentage points—demonstrating genuine non-Gaussian dependence"

- Boundary (search pipeline): Evidence is purely observational across static leaderboard score matrices without causal interventions on model training; on kensho/WILD (n = 65), tail sample sizes are only neff ≈ 17–21 (SE(ρ) ≈ 0.22–0.25), making pair-level family selection noisy; on BenchPress (8.2% matrix fill rate), only 188 of 398 pairs meet n ≥ 35; coarse item-level tie rates occur in GPQA (95%) and MATH Lvl 5 (84%); and pages 10–12 (Limitations section and Appendix A) are omitted from the provided extract.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.19047v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.19047
- Versioned PDF: https://arxiv.org/pdf/2612.19047v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-02.xml` (SHA-256 `74220c3895c0d20bb4ae72d30c32059928378498ea1313b1317a283b2b742029`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19047 (captured bytes SHA-256 `11f3c6562b790c264fd35e6a51030cc87d92f4595492b27cdbdd0cc234b6c0f3`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19047.html` (SHA-256 `b24d1d9c655997a284161b2d7ac8eba3bbfc962d48c2851d30b555d6a0b278ef`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 294

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
