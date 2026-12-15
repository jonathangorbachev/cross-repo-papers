---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7269DF29ED47E20B
title: "Tracing Hallucination in High-Dimensional Long-Sequence Models via Statistical Physics"
authors: ["Yuxuan Zeng"]
year: 2026
doi: "10.48550/arxiv.2612.20949"
doi_type: arxiv-repository-doi
arxiv: "2612.20949v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20949"
latest_url: "https://arxiv.org/abs/2612.20949"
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
categories: ["cond-mat.dis-nn", "physics.comp-ph"]
primary_category: "cond-mat.dis-nn"
digest_date: 2026-12-15
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "3b48bdfb36bfcc6100d152cbdcfc3367cd0a47f6e9756180eafe002cabb7654a"
arxiv_abs_html_sha256: "02281f6f554a516268e0ad64696a9dd8e66b5343150f91c681c943f99c769a06"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Tracing Hallucination in High-Dimensional Long-Sequence Models via Statistical Physics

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

- `Digest: December 15`; ledger line 269; section: Model dynamics and physics; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Tracing Hallucination in High-Dimensional Long-Sequence Models via Statistical Physics** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): In low-width evidence-censored bilinear sequence regression, replica-symmetric theory and three-size Matrix-GAMP (kappa = 1, d in {128, 256, 384}) find that combining exact answered hyperplanes with convex refusal slabs shifts exact-recovery MMSE extinction from linear (slope 0.854 ± 0.070 at d = 384 under matched random erasure) to quadratic (slope 1.999 ± 0.137 at d = 384), while unsupported answering H traces a non-monotonic partial-knowledge dome inside (alpha_bar_w, alpha_bar_s) that vanishes at alpha_bar_s(1) = 3.1515 and rounds toward linear scaling under soft logistic refusal (wide-window slopes 2.125 to 1.285 across T in {0, 0.05, 0.15, 0.25} at d = 256). In a controlled gradient-descent ablation (d = 128, alpha_bar = 2.8363, 12 seeds/cell), hinge-slab loss reaches an escaped-median overlap of 0.945 versus a 0.866 ceiling for zero-imputation and 0/12 escapes for refusal erasure, and in a realizable two-layer Transformer on AR(1) sequences (L = 16, d = 32, 20 seeds, 3-way split n_train/4096/8192), held-out calibrated H_split peaks at 0.0695 ± 0.0014 (n_train = 2048, q_eff = 0.7045) and falls to 0.0591 ± 0.0018 at n_train = 32768 while fixed-coverage selective risks R_0.3 and R_0.5 decline strictly from 0.6765 and 0.6796 to 0.2368 and 0.4253. ([full text](https://arxiv.org/pdf/2612.20949v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Clarifies for post-training refusal tuning and selective prediction why unsupported answering can rise and peak at intermediate sample complexity even under Bayes-optimal Chow abstention—and why raw uncalibrated outputs mask this dome (H_raw climbs to 0.1482 at n_train = 32768)—while fixed-coverage selective risk always improves monotonically with knowledge. Scoped to Type-I boundary false acceptance under symmetric two-sided censoring (dominating sign errors specifically for kappa >= 1) in low-rank i.i.d. Gaussian BSR under the replica-symmetric ansatz and a single-teacher two-layer AR(1) Transformer (with deployable H_mle drifting to 0.0802 at n_train = 32768 from student logit kurtosis of -0.81), leaving extensive-width, multi-token generation, and non-RS proof gaps open. ([full text](https://arxiv.org/pdf/2612.20949v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Three-size Matrix-GAMP finite-size scaling separates quadratic evidence censoring from linear matched random erasure in Frobenius MMSE. — mid-window slope 2.00 ± 0.14 (censoring) vs. 0.85 ± 0.07 (erasure) at d = 384 (p. 7): "(b) Three-size FSS (d ∈ {128, 256, 384}) of Frobenius MMSE separating quadratic censoring (mid-window slope → 2.00 ± 0.14 at d = 384) from linear erasure (→ 0.85 ± 0.07; dotted guides: slopes 2, 1)."
- In the GD ablation, raw plug-in unsupported answering tracks the three-parameter Gaussian formula while Bayes calibration reverses L_hinge vs. L_sq. — H_Bayes = 0.031 (L_hinge) vs. 0.052 (L_sq) (p. 9): "direct Hdir matches three-parameter H (u, m, Q, κ) (open circles) to 10−3 , whereas Bayes calibration HBayes (qeff ) removes plateau overconfidence and lowers Lhinge below Lsq (0.031 vs. 0.052)."
- In the realizable two-layer Transformer on AR(1) sequences, held-out calibrated H_split traces a statistically significant non-monotonic dome peaking at n_train = 2048. — H_split peak at n_train = 2048 (q_eff = 0.7045), rising arm p = 6.9e-22 (p. 31): "Across 20 seeds, qeff rises monotonically to 0.811 and Csplit rises monotonically to 0.278, while Hsplit peaks sharply at ntrain = 2048 (qeff = 0.7045, matching the BSR peak q ∗ = 0.693; rising arm 20/20 seeds, paired t = 51.59, p = 6.9 × 10−22 ;"
- Scope boundary of the unsupported-answering observable H relative to generative hallucinations and sign-flip errors. — Type-I false acceptance; dominates sign errors for kappa >= 1 (p. 10): "First, H isolates unsupported answering (Type-I false acceptance) rather than fabricated entities or reasoning errors, and dominates sign errors specifically for κ ≥ 1."

- Boundary (search pipeline): Middle appendix pages 12-28 are omitted in the provided text excerpt; the Transformer bridge is single-teacher realizable scalar regression on synthetic AR(1) sequences rather than autoregressive token generation, and deployable censored-MLE H_mle exhibits late-stage drift (reaching 0.0802 vs. H_split 0.0591 at n_train = 32768) due to negative kurtosis (-0.81) in student logits.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20949v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20949
- Versioned PDF: https://arxiv.org/pdf/2612.20949v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20949 (captured bytes SHA-256 `3b48bdfb36bfcc6100d152cbdcfc3367cd0a47f6e9756180eafe002cabb7654a`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20949.html` (SHA-256 `02281f6f554a516268e0ad64696a9dd8e66b5343150f91c681c943f99c769a06`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 269

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
