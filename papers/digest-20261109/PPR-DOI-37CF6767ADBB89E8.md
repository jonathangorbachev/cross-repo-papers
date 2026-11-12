---
type: paper
provenance: external-literature
paper_id: PPR-DOI-37CF6767ADBB89E8
title: "(Mis)generalization of Helpful-Only Fine-tuning"
authors: ["Mohammad Omar Khursheed", "Baram Sosis", "Fabien Roger"]
year: 2026
doi: "10.48550/arxiv.2606.04413"
doi_type: arxiv-repository-doi
arxiv: "2606.04413v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.04413"
latest_url: "https://arxiv.org/abs/2606.04413"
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
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "1970205b870222602496674c9ba66e889705a4524fb1973145fae081295a6234"
arxiv_abs_html_sha256: "7690ac5bb484c88cc62903faa5ce2bc8a7a9e4ba7e55c0dcebd5618f8d502cf4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# (Mis)generalization of Helpful-Only Fine-tuning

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

- `Digest: November 9`; ledger line 407; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **(Mis)generalization of Helpful-Only Fine-tuning** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Helpful-only models, trained to always follow user intent, are reported to show emergent misalignment in some cases, residual refusal in others, and poor steerability, sycophancy and incoherent character in most, with simple anti-refusal training able to cause many of these issues. The authors argue these are not necessary consequences of helpful-only training, since synthetic document fine-tuning and adding character-related questions to SFT and RL mitigate them. ([abstract](https://arxiv.org/abs/2606.04413))
- `Digest: November 9` relevance and boundary cell (verbatim): Documents failure modes of helpful-only training that matter for how 9D would characterise a model before using it in dangerous-capability evaluation or data generation, where refusals are an obstacle but misalignment is a risk. Abstract-only: the abstract reports no measurements, model list or evaluation scale, so the prevalence of each failure and the durability of the proposed mitigations are unestablished. ([abstract](https://arxiv.org/abs/2606.04413))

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

- Current record page: https://arxiv.org/abs/2606.04413
- Versioned PDF: https://arxiv.org/pdf/2606.04413v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.04413 (captured bytes SHA-256 `1970205b870222602496674c9ba66e889705a4524fb1973145fae081295a6234`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 407

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

