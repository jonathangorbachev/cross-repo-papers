---
type: paper
provenance: external-literature
paper_id: PPR-DOI-39EA41AC6E43B83A
title: "EPOCH: Reliable Discovery through Evidence-Governed Search"
authors: ["Binjie Guo", "Aisheng Mo", "Ruitong Li", "Xinle Deng"]
year: 2026
doi: "10.48550/arxiv.2610.06986"
doi_type: arxiv-repository-doi
arxiv: "2610.06986v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06986"
latest_url: "https://arxiv.org/abs/2610.06986"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f"
datacite_json_sha256: "8aadf4ed769f2cfed8d5af850a323ed7dadc9f930178935a67f1b85ac62f01c0"
arxiv_abs_html_sha256: "e438ee6052b29d755376ed9d1dda18d1face90257ded9a5d0d4d935ee58937d6"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# EPOCH: Reliable Discovery through Evidence-Governed Search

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

- `Digest: October 7`; ledger line 503; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **EPOCH: Reliable Discovery through Evidence-Governed Search** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces EPOCH, an evidence-governed discovery architecture combining explicit task contracts, typed memory, active falsification, admission checks, and independent replay so each candidate is evaluated against the strength and scope of the claim it supports. It reports state-of-the-art aggregate performance on AlgoTune (mean normalized score 0.65 versus 0.53 for the strongest baseline), the highest mean score on an internal Math14 suite (0.57), favorable held-out behavior under official-test replay, and task-specific advances across ten discovery problems. ([abstract](https://arxiv.org/abs/2610.06986))
- `Digest: October 7` relevance and boundary cell (verbatim): Adjacent to the 9D formal-reasoning and research-automation interests: the targeted failure, conflating benchmark improvements, finite certificates, and theorem-level claims, is an evidence-governance problem 9D audits in its own pipelines. Abstract-only: advances are not itemized, AlgoTune and Math14 details are absent, and no ablation isolates which governance component drives the gains. ([abstract](https://arxiv.org/abs/2610.06986))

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

- Current record page: https://arxiv.org/abs/2610.06986
- Versioned PDF: https://arxiv.org/pdf/2610.06986v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-03.xml` (SHA-256 `cd67dc9d9dbf3bd64bb182e86770b6b47d14a1012b0dc9b4d387de18120d5f4f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06986 (captured bytes SHA-256 `8aadf4ed769f2cfed8d5af850a323ed7dadc9f930178935a67f1b85ac62f01c0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 503

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

