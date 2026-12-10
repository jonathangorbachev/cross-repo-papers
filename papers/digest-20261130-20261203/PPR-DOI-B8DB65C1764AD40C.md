---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B8DB65C1764AD40C
title: "Spanner: a Weights-Only Lineage Distance for LLMs Across Architectures and Tokenizers"
authors: ["Matthew Ritch"]
year: 2026
doi: "10.48550/arxiv.2611.41556"
doi_type: arxiv-repository-doi
arxiv: "2611.41556v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.41556"
latest_url: "https://arxiv.org/abs/2611.41556"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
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
arxiv_api_bytes_sha256: "c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd"
datacite_json_sha256: "8cc622edd7d839f0dd7f9bcb8de14126de65a7cf833ef347461e17f6de7c58e0"
arxiv_abs_html_sha256: "1fa9ea6c63c0c09587140ad560ab72c9168ad5495ba7a5c6320c1c6437e6d611"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Spanner: a Weights-Only Lineage Distance for LLMs Across Architectures and Tokenizers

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

- `Digest: November 30–December 3`; ledger line 325; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Spanner: a Weights-Only Lineage Distance for LLMs Across Architectures and Tokenizers** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Spanner (D) is a weights-only, symmetry-invariant pseudometric that projects attention and MLP invariants onto shared tokens and compares layer spans with Yanai's GCD across different architectures, tokenizers, and dimensions. Squared distance D^2 tracks cumulative learning rate on Pythia (R^2 = 0.98), D achieves 0.991 AUROC on AWM and 0.889 on LLM Biometrics while separating weight descent from distillation, and computing a full distance matrix across 1,000 8B models takes about 17 hours for $30 on an l40sx1. ([abstract](https://arxiv.org/abs/2611.41556))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): High-impact tool for open-weight model forensics, training-trajectory geometry, and representation alignment across model families and tokenizers. Abstract-only: omits baseline AUROCs on AWM and LLM Biometrics, details of the shared-token probe set and layer-span alignment, and error rates in the Hugging Face Hub audit. ([abstract](https://arxiv.org/abs/2611.41556))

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

- Current record page: https://arxiv.org/abs/2611.41556
- Versioned PDF: https://arxiv.org/pdf/2611.41556v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-16.xml` (SHA-256 `c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.41556 (captured bytes SHA-256 `8cc622edd7d839f0dd7f9bcb8de14126de65a7cf833ef347461e17f6de7c58e0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.41556.html` (SHA-256 `1fa9ea6c63c0c09587140ad560ab72c9168ad5495ba7a5c6320c1c6437e6d611`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 325

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
