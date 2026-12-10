---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A7C577091EFD3D45
title: "Weight-Adjusted Gradients Reveal Parameter Importance and Failure Modes in LLMs"
authors: ["Shrestha Datta", "Hongfu Liu", "Anshuman Chhabra"]
year: 2026
doi: "10.48550/arxiv.2607.10803"
doi_type: arxiv-repository-doi
arxiv: "2607.10803v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2607.10803"
latest_url: "https://arxiv.org/abs/2607.10803"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d"
datacite_json_sha256: "0b09e719f59a45a4928fbd9e915e5b19a427f288e8f83edd1d48c6980ce9966b"
arxiv_abs_html_sha256: "e7cfa4db333d01bbdffa457150ac1ee564f274c7d35918d3e3285e1268c071db"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Weight-Adjusted Gradients Reveal Parameter Importance and Failure Modes in LLMs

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

- `Digest: December 8`; ledger line 266; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Weight-Adjusted Gradients Reveal Parameter Importance and Failure Modes in LLMs** · P2
- `Digest: December 8` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Proposes Weight-Adjusted Gradients (WAG), a parameter-importance estimator capturing interactions between weights and first-order gradients that surfaces a tiny subset below 0.5 parts per million (0.00005% of model size) whose modification induces dramatic performance collapse in LLMs. Demonstrates practical utility across Mixture-of-Experts expert allocation, targeted unlearning, mixed-precision quantization, and layer selection for knowledge editing. ([abstract](https://arxiv.org/abs/2607.10803))
- `Digest: December 8` relevance and boundary cell (verbatim): Highlights extreme parameter sensitivity in LLMs relevant to quantization, knowledge editing, unlearning, and failure-mode interpretability, showing weights or gradients alone miss critical interactions. Abstract-only: omits the exact WAG formulation, evaluated model names and parameter scales, baseline comparisons, and quantitative metrics across the four applications. ([abstract](https://arxiv.org/abs/2607.10803))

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

- Current record page: https://arxiv.org/abs/2607.10803
- Versioned PDF: https://arxiv.org/pdf/2607.10803v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-01.xml` (SHA-256 `0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.10803 (captured bytes SHA-256 `0b09e719f59a45a4928fbd9e915e5b19a427f288e8f83edd1d48c6980ce9966b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2607.10803.html` (SHA-256 `e7cfa4db333d01bbdffa457150ac1ee564f274c7d35918d3e3285e1268c071db`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 266

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
