---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DFC963A3C01C924B
title: "A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs"
authors: ["Haosong Zhang", "Shenxi Wu", "Zhiyuan Che", "Xi Chen", "Wei Lin", "Yichi Zhang"]
year: 2026
doi: "10.48550/arxiv.2612.11518"
doi_type: arxiv-repository-doi
arxiv: "2612.11518v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11518"
latest_url: "https://arxiv.org/abs/2612.11518"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "51e445c14c88bf2ee78a455b04c82425953bb67cdaa80fdbc9e4d64a8f567fb9"
arxiv_abs_html_sha256: "8708a8b0bbc30ed38dd5d6d323e3b414aca31f2eed4edd98b76aa387f2dbe294"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs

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

- `Digest: December 8`; ledger line 171; section: Pre-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **A Unified Merge Calculus for Learning-Rate Scaling on Neural Computation Graphs** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): The authors derive a graph-aware complexity coefficient C(G) unifying uniform-sum, residual-aware, concat, and weighted-fusion merge rules with an inverse-square-root (-1/2) target learning-rate scaling law, reporting short-horizon SGD slopes of -0.452 (Rw2 = 0.878) across 14 CIFAR-10 concat configurations and -0.447 (Rw2 = 0.930) across 25 CIFAR-10 residual configurations (three seeds each). On the same 25 residual configurations, the residual-aware predictor achieves R2 = 0.855 versus R2 = -1.906 for an adapted cubic path-statistic baseline, while single-anchor depth transfer from L = 16 reduces unweighted log10 learning-rate RMSE from 0.274 to 0.092 on CIFAR-10, 0.209 to 0.073 on CIFAR-100, and 0.380 to 0.172 on CINIC-10, with hybrid vision and AG News byte-level causal models yielding WLS slopes from -0.486 to -0.517. ([full text](https://arxiv.org/pdf/2612.11518v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Matters for pre-training architecture design and hyperparameter transfer by showing that merge semantics and initialization-time branch gains explain learning-rate scaling across heterogeneous DAGs where depth or path counts fail. Sharp boundaries: theory covers first-step SGD only (omitting Adam/AdamW, momentum, and schedules), all experiments select learning rates by short-horizon training loss (eight minibatches to four epochs or 500 steps) on lightweight models without normalization layers in the vision hybrids rather than full-run validation performance, and residual/hybrid variants require measuring initialization-time Jacobian gains. ([full text](https://arxiv.org/pdf/2612.11518v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Single-anchor depth transfer with C_concat reduces unweighted log10 learning-rate RMSE across CIFAR-10, CIFAR-100, and CINIC-10 compared to reusing the L = 16 anchor rate. — RMSE 0.274->0.092 (CIFAR-10), 0.209->0.073 (CIFAR-100), 0.380->0.172 (CINIC-10) (p. 8): "Relative to reusing the anchor rate, this reduces the unweighted log10 learning-rate RMSE from 0.274 to 0.092 on CIFAR-10, 0.209 to 0.073 on CIFAR-100, and 0.380 to 0.172 on CINIC-10."
- Controlled CIFAR-10 residual sweep over depth L in {8, 9, 10, 11, 12} and branch multiplicity B in {1, 2, 4, 8, 16} yields WLS slope -0.447 and Rw2 = 0.930 against log10 C_res. — 25 configs, 75 searches, WLS slope -0.447, Rw2 = 0.930 (p. 8): "We sweep L ∈ {8, 9, 10, 11, 12} and B ∈ {1, 2, 4, 8, 16}, giving 25 configurations and 75 searches, with three seeds and a 50-rate one-epoch search per configuration, using SGD and batch size 128."
- On the 25 one-epoch CIFAR-10 residual configurations, the residual-aware predictor outperforms an adapted cubic path statistic from Chen et al. when both fix the exponent at -1/2. — R2 = 0.855 vs. R2 = -1.906 (p. 9): "Figure 5 gives R2 = 0.855 for the residual-aware predictor and R2 = −1.906 for the adapted path predictor; the gray diagonal denotes exact prediction."
- Controlled CIFAR-10 weighted-fusion sweep across 21 configurations (T in {2,...,8}, alpha in {0.10, 0.25, 0.75}) matches the predicted -1/2 scaling exponent under OLS. — OLS slope -0.504, R2 = 0.617 (p. 9): "The OLS fit gives a slope of −0.504 and R2 = 0.617."

- Boundary (search pipeline): All empirical validation uses short-horizon SGD (eight minibatches to four epochs, or 500 steps on AG News) and training-loss selection rather than full convergence or validation/test accuracy; hybrid vision models omit normalization layers; weighted-fusion OLS R2 = 0.617 shows substantial residual variance; and hardware/runtime compute details are omitted per the checklist.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11518v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11518
- Versioned PDF: https://arxiv.org/pdf/2612.11518v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11518 (captured bytes SHA-256 `51e445c14c88bf2ee78a455b04c82425953bb67cdaa80fdbc9e4d64a8f567fb9`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11518.html` (SHA-256 `8708a8b0bbc30ed38dd5d6d323e3b414aca31f2eed4edd98b76aa387f2dbe294`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 171

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
