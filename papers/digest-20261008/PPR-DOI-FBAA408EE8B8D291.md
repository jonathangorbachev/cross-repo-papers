---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FBAA408EE8B8D291
title: "A Geometry-Based Capacity Theory for Finite-Feature Associative Memory"
authors: ["Jianhai Zhang", "Donghao Zhang", "Pattarawut Charatpangoon", "Bijoy Menon", "M. Ethan MacDonald", "Wu Qiu", "Aravind Ganesh"]
year: 2026
doi: "10.48550/arxiv.2610.09056"
doi_type: arxiv-repository-doi
arxiv: "2610.09056v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09056"
latest_url: "https://arxiv.org/abs/2610.09056"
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
digest_date: October 7–8
digest_section: "Associative-memory comparisons and unusual adjacent ideas"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "20b7fafdfb495b9f12a9ba26a5ca829701e721f7ada7d9f2e7c5128066f5acb8"
datacite_json_sha256: "648af1f84d0ad974a996c2ded7d21d720d18c4a22f85270b249f4e17f02ee3a5"
arxiv_abs_html_sha256: "2eff92aad95338daa3d0598aeedbce8c0cc0490ba3bd2c9891f222bfde05479b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# A Geometry-Based Capacity Theory for Finite-Feature Associative Memory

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

- `Digest: October 7–8`; ledger line 289; section: Associative-memory comparisons and unusual adjacent ideas; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **A Geometry-Based Capacity Theory for Finite-Feature Associative Memory** · P2 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): A fit-free key-geometry law predicts exact-key retrieval cosine on real frozen embeddings with MAE 0.003879 (r = 0.999969) versus MAE 0.289832 for a finite-feature-only baseline, and PCA whitening cuts ResNet50 CIFAR-100 structural interference from 1.658 to 0.00835 while raising the infinite-R ceiling from 0.652 to 0.996 and reducing nominal dimension from 2048 to 256. ([full text](https://arxiv.org/pdf/2610.09056v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Directly informs CELL/9D memory: measured kernel overlap, not nominal width or effective rank, sets the capacity ceiling and separates adding features from changing the representation. But the endpoint is exact-key retrieval cosine in a fixed frozen memory - not learning, data value or closed-loop benefit - and the geometry summary partly restates the retrieval kernel. ([full text](https://arxiv.org/pdf/2610.09056v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Fit-free key-geometry law predicts real-embedding retrieval — MAE 0.003879, RMSE 0.004838, r = 0.999969 (p. 8): "Across backbone, preprocessing, kernel scale, and R/N , the key-only theory achieves MAE 0.003879, RMSE 0.004838, and r = 0.999969 on the seed-averaged conditions."
- Structural term is necessary (finite-feature-only baseline) — MAE 0.289832 vs 0.003879 (98.66% reduction) (p. 8): "Across the same 72 seed-averaged real-representation conditions, this finite-feature-only baseline has MAE 0.289832, compared with 0.003879 for the geometry-aware law, corresponding to a 98.66% reduction in MAE."
- Geometry intervention on ResNet50 CIFAR-100 — Istruct 1.658 -> 0.0498 -> 0.00835; ceiling 0.652 -> 0.979 -> 0.996; dim 2048 -> 256 (p. 7): "Raw ResNet50 CIFAR-100 embeddings have nominal dimension 2048 but effective rank about 6.5, with RMS cosine 0.392. The mean item-wise structural interference is 1.658, while the separately averaged item-wise infinite-R ceiling is 0.652."
- Matched-N same-patient clustering lowers the infinite-R ceiling — 7/8 conditions 100/100; pelvis CT-CLIP 96/100 (p. 9): "Seven of eight conditions show the expected C∞ decrease in all 100 constructions; pelvis CT–CLIP shows the same direction in 96/100."
- Correlated values require joint key-value geometry — key-only MAE 0.113460 vs joint 0.004209 (p. 11): "Across CIFAR-10 and STL-10, the key-only theory has MAE 0.113460, RMSE 0.152437, and r = 0.865286, whereas the joint formulation has MAE 0.004209, RMSE 0.007842, and r = 0.999500."
- Covariance-aware crossover prediction — closer in all 20 subsets; overall MAE reduced 84.5% (p. 12): "The covariance-aware prediction is closer to the empirical crossover in all 20 subsets and reduces overall MAE by 84.5%."

- Boundary (search pipeline): Does not establish that any internal geometry measure improves a learner's actual training, data selection or closed-loop benefit: the endpoint is exact-key retrieval cosine in a fixed memory with frozen features, no model is trained and no deployment outcome is measured. The capacity ceiling and design-selection claims follow from the paper's own derived quantities agreeing with its own measurements, not from an external or held-out task. No comparison to modern dense Hopfield/attention memories on a shared task.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09056v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09056
- Versioned PDF: https://arxiv.org/pdf/2610.09056v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-12.xml` (SHA-256 `20b7fafdfb495b9f12a9ba26a5ca829701e721f7ada7d9f2e7c5128066f5acb8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09056 (captured bytes SHA-256 `648af1f84d0ad974a996c2ded7d21d720d18c4a22f85270b249f4e17f02ee3a5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 289

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

