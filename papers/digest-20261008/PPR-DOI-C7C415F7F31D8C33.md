---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C7C415F7F31D8C33
title: "Dataset Pruning from First Principles: A Label-Free Linear Programming Approach"
authors: ["Rodrigo Schuller", "Francisco Ganacim"]
year: 2026
doi: "10.48550/arxiv.2610.10347"
doi_type: arxiv-repository-doi
arxiv: "2610.10347v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10347"
latest_url: "https://arxiv.org/abs/2610.10347"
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
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "ec6d14ab602d6f69630981ec3661904b3d304b4bf6d1a4546386dd6c8ecf2ffc"
arxiv_abs_html_sha256: "35b1de1f0195a1767689ab620c687a4928b1346d118fb987bd1642af039d9484"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Dataset Pruning from First Principles: A Label-Free Linear Programming Approach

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

- `Digest: October 7–8`; ledger line 395; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Dataset Pruning from First Principles: A Label-Free Linear Programming Approach** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The authors derive label-free geometric dataset-pruning criteria by reformulating unbiased subset selection as a variance minimization problem, characterizing unbiased subset selection algorithms as a high-dimensional polytope and using an efficient vertex walk that requires neither labels nor model training. Across CIFAR-10, MNIST, and CelebA, the method matches or exceeds uniform sampling in mean test accuracy at every evaluated budget and outperforms competing geometric methods in several settings, particularly at small selection budgets, and the same framework reduces stochastic-gradient variance by increasing diversity within mini-batches at unchanged batch size. ([abstract](https://arxiv.org/abs/2610.10347))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: it is a training-free, label-free subset-selection method directly comparable to the 9D data-learnability program's size-matched random-subset and selection baselines. Abstract-only: a uniform-sampling baseline on CIFAR-10/MNIST/CelebA cannot establish per-datapoint value for a particular robot or LLM learner, and the abstract reports no gradient-alignment or influence comparator. ([abstract](https://arxiv.org/abs/2610.10347))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10347
- Versioned PDF: https://arxiv.org/pdf/2610.10347v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10347 (captured bytes SHA-256 `ec6d14ab602d6f69630981ec3661904b3d304b4bf6d1a4546386dd6c8ecf2ffc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 395

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

