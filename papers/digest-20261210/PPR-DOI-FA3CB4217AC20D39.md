---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FA3CB4217AC20D39
title: "Adversarially Robust PAC Learning with Optimal VC Rates"
authors: ["Steve Hanneke", "Amirreza Shaeiri"]
year: 2026
doi: "10.48550/arxiv.2609.24260"
doi_type: arxiv-repository-doi
arxiv: "2609.24260v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.24260"
latest_url: "https://arxiv.org/abs/2609.24260"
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
categories: ["stat.ML", "cs.LG", "math.ST"]
primary_category: "stat.ML"
digest_date: 2026-12-10
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "defcfe600c282a29702f17b1e71e3655806ba8388b0fe28e6e107f2f5ada47f0"
arxiv_abs_html_sha256: "6309fec691dc154f2ead6641243515a7eefacd60d90f8db309bed87007e7ab1d"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Adversarially Robust PAC Learning with Optimal VC Rates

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

- `Digest: December 10`; ledger line 213; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Adversarially Robust PAC Learning with Optimal VC Rates** · P1
- `Digest: December 10` status/evidence cell (verbatim): Revision; v2; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): For any concept class of finite VC dimension d and any known perturbation map U, the authors prove that an improper learner based on binomial bagging achieves distribution-free adversarially robust PAC sample complexity upper bounds of O(d/ε + log(1/δ)/ε) in the realizable setting and O(d/ε^2 + log(1/δ)/ε^2) (with optimal first-order excess-error rate) in the agnostic setting, matching classical non-robust PAC lower bounds up to universal constants and improving exponentially on Montasser, Hanneke, and Srebro (COLT '19)'s d · d⋆ bounds. In the realizable setting, exact binomial bagging makes at most 60d leave-one-out robust mistakes on any robustly realizable sample, and a sparse prefix-sampled variant achieves the optimal rate using N ∈ O(d⋆ + log(2/δ)) parallel RERM calls independent of the sample size m. ([full text](https://arxiv.org/pdf/2609.24260v2))
- `Digest: December 10` relevance and boundary cell (verbatim): Fundamental statistical learning theory result for adversarial robustness and safety: it resolves the worst-case distribution-free sample complexity of adversarially robust PAC learning uniformly over all perturbation maps, showing no inherent distribution-free VC statistical penalty despite empirical robust generalization gaps (such as robust overfitting) and interpreting subsample aggregation as an analog to overparameterization. Sharp theoretical boundaries apply: the learner is improper and assumes black-box access to a deterministic RERM rule (with exact Algorithm 1 averaging over 2^m subsets and the realizable sparse parallel variant requiring N ∈ O(d⋆ + log(2/δ)) RERM calls), the first-order lower-bound match holds for R^*_{U,D}(H) ∈ [0, 1/4], and distribution-specific separations can still require more samples for robust than non-robust learning. ([full text](https://arxiv.org/pdf/2609.24260v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Optimal distribution-free sample complexity matching classical PAC lower bounds uniformly over all perturbation maps — O(d/ε + log(1/δ)/ε) realizable; O(d/ε^2 + log(1/δ)/ε^2) agnostic (p. 1): "These bounds match the corresponding lower bounds for classical PAC learning. Consequently, and perhaps surprisingly, adversarial robustness incurs no additional distribution-free statistical cost, uniformly over all perturbation maps."
- Exponential improvement over prior dual-VC-dependent adversarially robust PAC bounds — Eliminates exponential d⋆ factor from d · d⋆ sample complexity (p. 1): "Our bounds improve exponentially on those of [Montasser, Hanneke, and Srebro; COLT ’19]."
- Deterministic leave-one-out robust mistake bound for exact binomial bagging on robustly realizable samples — <= 60d leave-one-out mistakes (p. 12): "It depends only on the multiset of its input, and Lemma 2 bounds its leave-one-out mistakes by 60d."
- Parallel RERM call complexity of the sparse realizable binomial-bagging learner — N ∈ O(d⋆ + log(2/δ)) RERM calls, independent of m (p. 14): "The sparse learner thus attains the optimal rate with N ∈ O(d⋆ + log(2/δ)) RERM calls in total, a number that does not depend on the sample size m."

- Boundary (search pipeline): Purely theoretical analysis with no empirical evaluation on deep neural networks or approximate adversarial training (e.g., PGD-based approximate RERMs), assumes binary classification with finite VC dimension and a perturbation map U known to the learner, and pages 16 to 34 (including the full Section 3 agnostic proof and explicit universal constants) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2609.24260v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.24260
- Versioned PDF: https://arxiv.org/pdf/2609.24260v2
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.24260 (captured bytes SHA-256 `defcfe600c282a29702f17b1e71e3655806ba8388b0fe28e6e107f2f5ada47f0`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2609.24260.html` (SHA-256 `6309fec691dc154f2ead6641243515a7eefacd60d90f8db309bed87007e7ab1d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 213

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
