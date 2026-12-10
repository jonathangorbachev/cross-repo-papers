---
type: paper
provenance: external-literature
paper_id: PPR-DOI-03E29EFDE9E38A33
title: "How Well Do Pre-Generation Answer Error Probes Transfer? Controlled Evidence in Gemma-3"
authors: ["Ali Jafar", "Abdul Ghani", "Muhammad Tayyab", "Maryam Bashir"]
year: 2026
doi: "10.48550/arxiv.2611.39575"
doi_type: arxiv-repository-doi
arxiv: "2611.39575v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.39575"
latest_url: "https://arxiv.org/abs/2611.39575"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "de7d5d28c38be6658c3e2d3359bd07428ccc540dd5a4bdfd9c88c78a9796df30"
arxiv_abs_html_sha256: "8780ee25298704d9f42ed2f068e7c3a0269e5fac5658f8a16384f5912884f789"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# How Well Do Pre-Generation Answer Error Probes Transfer? Controlled Evidence in Gemma-3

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

- `Digest: November 30–December 3`; ledger line 319; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **How Well Do Pre-Generation Answer Error Probes Transfer? Controlled Evidence in Gemma-3** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): On frozen Gemma-3-4B-IT pre-decoding hidden states across nine medical QA corpora (5,848 binary items; 4,973 cross-corpus) and five MRQA extractive corpora (3,235 items; 2,750 cross-corpus), single-source linear error probes drop from 0.624 to 0.558 AUROC on medical QA and 0.759 to 0.709 on MRQA under shift, while multi-source leave-one-corpus-out training with 250 dense features raises AUROC over all 2,560 coordinates from 0.627 to 0.689 (medical) and 0.763 to 0.807 (MRQA). Dimension-matched random masks (0.677 medical, 0.788 MRQA), zero-penalty regularization, and risk extrapolation (no AUROC gain over beta = 0) show capacity reduction and optimization regularization drive most gains, while cross-task transfer stays near chance (0.500, 0.489). ([abstract](https://arxiv.org/abs/2611.39575))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Sharp mechanistic interpretability control showing that apparent out-of-corpus probe transfer gains can stem from capacity reduction and regularization rather than invariant features, with sparse autoencoder latents and risk extrapolation failing to beat dense baselines. Abstract-only: tests only Gemma-3-4B-IT without per-corpus variance, seed counts, hyperparameter budgets, or downstream selective-prediction utility. ([abstract](https://arxiv.org/abs/2611.39575))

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

- Current record page: https://arxiv.org/abs/2611.39575
- Versioned PDF: https://arxiv.org/pdf/2611.39575v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39575 (captured bytes SHA-256 `de7d5d28c38be6658c3e2d3359bd07428ccc540dd5a4bdfd9c88c78a9796df30`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39575.html` (SHA-256 `8780ee25298704d9f42ed2f068e7c3a0269e5fac5658f8a16384f5912884f789`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 319

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
