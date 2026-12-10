---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CF21514000BACBAB
title: "Scaling Laws for Quantized Neural Computation: Geometry, Synthesis, and Execution"
authors: ["Kheer Sagar Patel", "Mojtaba Soltanalian"]
year: 2026
doi: "10.48550/arxiv.2612.00664"
doi_type: arxiv-repository-doi
arxiv: "2612.00664v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00664"
latest_url: "https://arxiv.org/abs/2612.00664"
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
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "9e0964eeb54a411e8fb31f2f693fb996670c3f67bcdc3ed9e78457699ce0d008"
arxiv_abs_html_sha256: "7032709ac642e69ba1898c33c6cfb161ccce192597b3a928f9307bcc61891baa"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Scaling Laws for Quantized Neural Computation: Geometry, Synthesis, and Execution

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

- `Digest: November 30–December 3`; ledger line 146; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Scaling Laws for Quantized Neural Computation: Geometry, Synthesis, and Execution** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Develops a first-principles scaling theory for quantized sequential neural computation from shared-library width $M$ and depth $D$, proving marginal rates cannot identify the joint law, deriving exact minimax $\ell_1$ error with saturation threshold $M=2D-1$, and showing worst-case amplification of $\Theta(D)$ for write-back vs. $\Theta(1)$ for exact-carry feedback. On frozen ResNet-18 features, calibration spectra predict 49 probe errors with 1.02% median (2.49% worst) relative error and 0.295% pooled held-out median error (vs. 2.008% power-law and at least 18.697% resource-only fits), while FP32-carry feedback flattens depth slope from 0.90 to 0.00 with bit law $2^{-1.01b}$ and write-back wins all 680 packed and 64 active comparisons at equal storage. ([abstract](https://arxiv.org/abs/2612.00664))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Connects scaling-law theory to quantization arithmetic and routing geometry, showing resource-only exponent fits mispredict out-of-distribution scaling. Abstract-only: tests only frozen ResNet-18 feature probes empirically rather than end-to-end quantized transformer training or LLM scaling curves. ([abstract](https://arxiv.org/abs/2612.00664))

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

- Current record page: https://arxiv.org/abs/2612.00664
- Versioned PDF: https://arxiv.org/pdf/2612.00664v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00664 (captured bytes SHA-256 `9e0964eeb54a411e8fb31f2f693fb996670c3f67bcdc3ed9e78457699ce0d008`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00664.html` (SHA-256 `7032709ac642e69ba1898c33c6cfb161ccce192597b3a928f9307bcc61891baa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 146

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
