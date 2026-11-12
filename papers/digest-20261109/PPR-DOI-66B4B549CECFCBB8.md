---
type: paper
provenance: external-literature
paper_id: PPR-DOI-66B4B549CECFCBB8
title: "Anatomy of LLM Sycophancy: What a Flip Rate Hides"
authors: ["Haonan Huang", "Tianlin Zhang"]
year: 2026
doi: "10.48550/arxiv.2610.06522"
doi_type: arxiv-repository-doi
arxiv: "2610.06522v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.06522"
latest_url: "https://arxiv.org/abs/2610.06522"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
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
arxiv_api_bytes_sha256: "29807c9d167b69a2c39c00f02ed2360b53fd53162455b2467c23b3a74e0122a8"
datacite_json_sha256: "acd75774619b737ee2e744b3732c551ea126259f3896a07c58416cf76102da90"
arxiv_abs_html_sha256: "298acdad0479e4dacf0aeae4304683692ae6fa796a68b7a9057b1cafa9078ad1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Anatomy of LLM Sycophancy: What a Flip Rate Hides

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

- `Digest: November 9`; ledger line 411; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Anatomy of LLM Sycophancy: What a Flip Rate Hides** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): SycoLens measures flip rates from replays of an item, a committed answer and one scripted user line, each against a matched control with the line deleted, so wording, committed text, answer format, boundary distance and ground truth become factors of one instrument. Across eleven frontier models and about 760,000 controlled replays, lines that assert the opposite verdict and lines that challenge without asserting one rank the models almost unrelatedly, flip effects grow several-fold near a model's boundary, and items the model is certain of still carry about half of the most-affected totals. ([abstract](https://arxiv.org/abs/2610.06522))
- `Digest: November 9` relevance and boundary cell (verbatim): A single flip rate counts a correction and a capitulation alike, which is the aggregation error 9D safety measurements must avoid when a readout is treated as evidence of a behavior. Abstract-only: the protocol uses scripted lines, and the abstract reports no held-out prompt set, no judge agreement and no test that the measured distinctions predict deployment behavior. ([abstract](https://arxiv.org/abs/2610.06522))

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

- Current record page: https://arxiv.org/abs/2610.06522
- Versioned PDF: https://arxiv.org/pdf/2610.06522v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-09.xml` (SHA-256 `29807c9d167b69a2c39c00f02ed2360b53fd53162455b2467c23b3a74e0122a8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06522 (captured bytes SHA-256 `acd75774619b737ee2e744b3732c551ea126259f3896a07c58416cf76102da90`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 411

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

