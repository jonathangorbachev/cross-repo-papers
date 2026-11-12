---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A52FEE1D7220E990
title: "Data Density Scaling Laws for Image Self-Distillation"
authors: ["Alvard Barseghyan", "Ani Vanyan", "Hakob Tamazyan", "Hrant Khachatrian"]
year: 2026
doi: "10.48550/arxiv.2610.19013"
doi_type: arxiv-repository-doi
arxiv: "2610.19013v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.19013"
latest_url: "https://arxiv.org/abs/2610.19013"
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
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce"
datacite_json_sha256: "5b14f338a12edf1235fd7578a97fce3d8e1c6ae2d4ebe1a500f6cc46180ada18"
arxiv_abs_html_sha256: "b2465ff9195074a18650348988d4ae2e1b434a63aa6287559c6fb2092f5e3da2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Data Density Scaling Laws for Image Self-Distillation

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

- `Digest: November 11`; ledger line 245; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Data Density Scaling Laws for Image Self-Distillation** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): On Maxar at a matched budget of 200M image presentations, a random subset with U = 0.015F reaches 92.24% average kNN accuracy against 89.12% for the Full pool, a 3.11-point gain that becomes 3.57 points at 400M (92.10% versus 88.53%). The density-interaction law has the lowest held-out MAE on Maxar (0.0093), SATLAS (0.0043) and Ego4D (0.0027) but is worse than the compute-only baseline on ImageNet (0.0948 versus 0.0507). ([full text](https://arxiv.org/pdf/2610.19013v2))
- `Digest: November 11` relevance and boundary cell (verbatim): The result is a dataset-level composition effect at one seed and one model family, so it bounds how much a per-datapoint value model can assume additivity but gives no per-example value and no selection rule that avoids evaluating candidate subsets on downstream tasks. The scaling law is fitted only up to 50M presentations and fails to beat baselines on three of seven datasets. ([full text](https://arxiv.org/pdf/2610.19013v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On Maxar at C = 200M, a random subset containing about 1.5% of the pool beats Full on average kNN accuracy. — 92.24% versus 89.12% for the Full pool (p. 6): "At C = 200M, the random subset with U = 0.015F reaches 92.24% average kNN
performance, compared with 89.12% for the Full pool."
- The Maxar subset advantage grows from 3.11 to 3.57 percentage points between the 200M and 400M budgets. — 3.11 pp at 200M; 3.57 pp at 400M (p. 6): "Thus, a subset containing only 1.5% of Full improves performance by 3.11 and
3.57 percentage points at these budgets."
- On ImageNet, halving the image pool lowers frozen kNN accuracy at both 100M and 400M presentations. — -4.65 pp at 100M; -4.56 pp at 400M (p. 6): "On ImageNet,
reducing the image pool to roughly half of Full lowers kNN accuracy by 4.65 and 4.56 percentage
points at 100M and 400M presentations, respectively."
- On ImageNet the best evaluated subset depends on the budget: the half-size subset leads at 20M and trails Full at 100M. — +0.93 pp at 20M; -4.65 pp at 100M (p. 7): "On ImageNet, the half-size subset outperforms
Full by 0.93 percentage points at 20M presentations, but falls 4.65 points below Full at 100M."
- At 50M presentations on Maxar, all four 0.75M-image selection strategies beat full-data training under kNN. — random 92.02%, hierarchical 91.87%, DASSOT 92.02%, NIQE 92.16%, Full 90.15% (p. 8): "At 50M
image presentations, the 0.75M-image subsets achieve average kNN accuracies of 92.02%, 91.87%,
92.02%, and 92.16%, respectively, compared with 90.15% for full-data training."
- In Table 1's kNN held-out columns the density-interaction law has the lowest MAE on Maxar, SATLAS and Ego4D but the highest on nuPlan, ImageNet and YFCC15M. — Maxar 0.0093, SATLAS 0.0043, Ego4D 0.0027, nuPlan 0.0200, ImageNet 0.0948, YFCC15M 0.0224 (held-out MAE) (p. 10): "Density interaction 0.0032 0.0093 0.0016 0.0043 0.0015 0.0022 0.0008 0.0200 0.0012 0.0027 0.0080 0.0948 0.0019 0.0224"

- Boundary (search pipeline): It measures dataset-level composition effects on frozen-representation kNN and logistic accuracy for one model family and one seed per run. It does not assign per-datapoint value, does not show that a pruning or selection method can find the good subsets without evaluating candidates on downstream tasks, and does not establish the law's predictive superiority outside Maxar, SATLAS and Ego4D.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.19013v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.19013
- Versioned PDF: https://arxiv.org/pdf/2610.19013v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-10.xml` (SHA-256 `752bb7a4a712a2cac7c3fd385bddf25894533c45927a068988ec5a7b3a5e7bce`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.19013 (captured bytes SHA-256 `5b14f338a12edf1235fd7578a97fce3d8e1c6ae2d4ebe1a500f6cc46180ada18`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 245

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

