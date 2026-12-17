---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7B25E2C2DBE16206
title: "Senses Wide Shut: A Representation-Action Gap in Omnimodal LLMs"
authors: ["Trung Nguyen Quang", "Yiming Gao", "Fanyi Pu", "Kaichen Zhang", "Shuo Sun", "Ziwei Liu"]
year: 2026
doi: "10.48550/arxiv.2605.13737"
doi_type: arxiv-repository-doi
arxiv: "2605.13737v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.13737"
latest_url: "https://arxiv.org/abs/2605.13737"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea"
datacite_json_sha256: "61a297da1b891b980e435be77505825ad5dee7735521a96aab6be934320ffeaa"
arxiv_abs_html_sha256: "6bfc625ca88945dadef0216788e57c3ce0b62870eec14f189019adf2bc4399b0"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Senses Wide Shut: A Representation-Action Gap in Omnimodal LLMs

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

- `Digest: December 17`; ledger line 158; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Senses Wide Shut: A Representation-Action Gap in Omnimodal LLMs** · P2
- `Digest: December 17` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: December 17` finding cell (verbatim): On IMAVB—a 500-clip long-form movie benchmark with a 2x2 modality (vision, audio) by premise (standard, misleading) design—eight open-source omnimodal LLMs and Gemini 3.1 Pro exhibit a Representation-Action Gap: hidden states encode premise-perception mismatches even when outputs rarely reject false premises. The gap is prompt-resistant across seven variants, worse for audio than vision, splits into under- and over-rejection failure modes, and is consistently improved by probe-guided logit adjustment (PGLA). ([abstract](https://arxiv.org/abs/2605.13737))
- `Digest: December 17` relevance and boundary cell (verbatim): Connects mechanistic representation probing to multimodal grounding and safety, showing mismatch signals exist internally without driving decoding decisions. Abstract-only: gives no rejection rates, probe AUCs, PGLA gain magnitudes, or ordinary-comprehension trade-off numbers. ([abstract](https://arxiv.org/abs/2605.13737))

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

- Current record page: https://arxiv.org/abs/2605.13737
- Versioned PDF: https://arxiv.org/pdf/2605.13737v3
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-00.xml` (SHA-256 `cf6222c2c5f0fbc7c0942535987fafa01824b49015d6fbabcf8caafa241f40ea`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.13737 (captured bytes SHA-256 `61a297da1b891b980e435be77505825ad5dee7735521a96aab6be934320ffeaa`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2605.13737.html` (SHA-256 `6bfc625ca88945dadef0216788e57c3ce0b62870eec14f189019adf2bc4399b0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 158

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
