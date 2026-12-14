---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1A0B3B608E7ADC77
title: "When Does Row Normalization Help Spectral Gradient Descent? A Statistical Perspective"
authors: ["Guillaume Braun", "Ichiro Hashimoto", "Masaaki Imaizumi"]
year: 2026
doi: "10.48550/arxiv.2612.17944"
doi_type: arxiv-repository-doi
arxiv: "2612.17944v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17944"
latest_url: "https://arxiv.org/abs/2612.17944"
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
categories: ["stat.ML", "cs.LG"]
primary_category: "stat.ML"
digest_date: 2026-12-14
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "f25c57ab74ecd716882050c1c65ac03c8f6990183f0d9c2a94fab34889f97270"
arxiv_abs_html_sha256: "aca7d6a028e83b8326ef396664f3d7813f35d7218fb603d41537ec33bf685624"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# When Does Row Normalization Help Spectral Gradient Descent? A Statistical Perspective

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

- `Digest: December 14`; ledger line 104; section: Pre-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **When Does Row Normalization Help Spectral Gradient Descent? A Statistical Perspective** · P2
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): In a binary matrix-classification model (X_i = y_i S + lambda A^{1/2} Z_i B^{1/2} with m >= d, rank-r signal, and label-flip probability rho in (0, 1/2)), the authors prove directional convergence of SpecGD_r via a unique variational-inequality equilibrium and derive effective SNRs showing that adding row normalization after polar decomposition can shift population risk between nearly zero and nearly 1/2 depending on whether S aligns with low-variance row (A^{-1/4}) and column (B^{-1/4}) noise directions. In synthetic experiments (n = 100, d = 256, m = 4096, r = 4, rho = 0.25, lambda = 1, T = 10^6 iterations), each optimizer achieves the lowest test error in one extreme alignment regime (alpha, beta) in {0, 1}^2: GD at (0, 0) with s^2 = 1100 (0.0382 vs. 0.2868 GD_r, 0.1637 SpecGD, 0.3154 SpecGD_r), GD_r at (1, 0) with s^2 = 110 (0.0269 vs. 0.3951 GD, 0.4453 SpecGD, 0.1515 SpecGD_r), SpecGD at (0, 1) with s^2 = 450 (0.0561 vs. 0.1449 GD, 0.3846 GD_r, 0.2840 SpecGD_r), and SpecGD_r at (1, 1) with s^2 = 50 (0.0012 vs. 0.4517 GD, 0.1638 GD_r, 0.2894 SpecGD). ([full text](https://arxiv.org/pdf/2612.17944v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Clarifies the statistical implicit bias behind NorMuon-style post-orthogonalization row normalization, showing that spectral orthogonalization favors low-variance columns while row normalization favors low-variance rows, so their combination benefits from increasing either alignment and achieves its best generalization (and benign overfitting in Remark 3) when aligned with low-variance directions in both dimensions, while otherwise potentially degrading generalization from nearly zero to nearly 1/2 risk. Proofs cover only linear matrix classifiers under anisotropic Gaussian noise, exact polar/row normalization, vanishing stepsizes, and Assumption A2 dispersion/small-signal regimes—leaving stochastic gradients, momentum, approximate polar updates, fixed stepsizes, and nonlinear neural networks open—and pages 13–32 are omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.17944v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Adding row normalization after spectral orthogonalization can reverse population risk between nearly zero and nearly 1/2 while interpolating identical noisy labels. — population risk reversal between nearly zero and nearly 1/2 (p. 2): "Our results show that adding row normalization after spectral orthogonalization can change the population risk from nearly zero to nearly 1/2, or vice versa, despite both algorithms interpolating the same corrupted training labels."
- Generalization reversals across (alpha, beta) in {0, 1}^2 show neither row nor spectral normalization is uniformly beneficial. — each of GD, GD_r, SpecGD, and SpecGD_r outperforms all others in one alignment regime (p. 5): "These reversals demonstrate that neither row nor spectral normalization is uniformly beneficial: depending on signal alignment, either operation can substantially improve or deteriorate generalization."
- Spectral normalization favors low-variance columns and row normalization favors low-variance rows, so their combination can either beat both or degrade generalization. — directional alignment dependence of Theta_SpecGD, Theta_GDr, and Theta_SpecGDr (p. 9): "Spectral normalization favors signals aligned with low-variance column directions, while row normalization favors low-variance row directions. Their combination can improve generalization beyond either operation alone, but can also substantially deteriorate it."

- Boundary (search pipeline): The generalization reversals in Theorem 1, Remark 3, and Table 1 rely on a synthetic asymmetric (m >> d) rank-r linear setup with a three-block diagonal covariance and regime-specific signal strengths s^2 in {1100, 110, 450, 50}; Assumption A2 restricts to bounded condition numbers K, dispersed row energy, and small-signal Gram perturbations; the numerical experiments do not report multi-seed variance; and middle proof pages (pages 13–32) are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17944v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17944
- Versioned PDF: https://arxiv.org/pdf/2612.17944v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17944 (captured bytes SHA-256 `f25c57ab74ecd716882050c1c65ac03c8f6990183f0d9c2a94fab34889f97270`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17944.html` (SHA-256 `aca7d6a028e83b8326ef396664f3d7813f35d7218fb603d41537ec33bf685624`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 104

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
