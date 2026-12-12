---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3002CA10BE9FABD0
title: "Which Skill to Distill? SGUID: Selecting a Compact Skill Bank for Model-Skill Co-Evolution"
authors: ["Yuhan Liu", "Xiyao Ma", "Zhongkai Sun", "Xu Han", "Chengyuan Ma", "Benjamin Z. Yao", "Chenlei Guo"]
year: 2026
doi: "10.48550/arxiv.2610.12367"
doi_type: arxiv-repository-doi
arxiv: "2610.12367v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.12367"
latest_url: "https://arxiv.org/abs/2610.12367"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "df004995dd061fe34112242bcd93ff0fda842627efdf01a2c694759ea87de6a6"
datacite_json_sha256: "44f50948611f705442d19c52853613fce9f45551274410bf122f8a97f0340a03"
arxiv_abs_html_sha256: "3682a2d02bb0a6b502fe9c1b4d8ca0c43bbc2fede3d7316c33d240ac022b79ff"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Which Skill to Distill? SGUID: Selecting a Compact Skill Bank for Model-Skill Co-Evolution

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

- `Digest: October 7–8`; ledger line 427; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Which Skill to Distill? SGUID: Selecting a Compact Skill Bank for Model-Skill Co-Evolution** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Reports that in on-policy skill distillation fewer than 25% of retrieved skills provide useful distillation signals, and proposes SGUID, which retains only skills that consistently yield effective learning signals during training. ([abstract](https://arxiv.org/abs/2610.12367))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Distilling 6 selected skills matches or exceeds full-bank distillation on three of four models and on all four after a second round that selects 3 new skills, while full banks are up to 11x larger, and the loop improves Qwen3-8B from 64.3% to 66.3%. ([abstract](https://arxiv.org/abs/2610.12367))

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

- Current record page: https://arxiv.org/abs/2610.12367
- Versioned PDF: https://arxiv.org/pdf/2610.12367v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-22.xml` (SHA-256 `df004995dd061fe34112242bcd93ff0fda842627efdf01a2c694759ea87de6a6`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.12367 (captured bytes SHA-256 `44f50948611f705442d19c52853613fce9f45551274410bf122f8a97f0340a03`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 427

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

