---
type: paper
provenance: external-literature
paper_id: PPR-DOI-17735DB78EF239FD
title: "Library of Hands: Fix the Hands, Not the World Model"
authors: ["Hasaan Ahmad", "Qizhen Ying", "Yuxuan Sun", "Tianjin Huang", "Guangming Wang"]
year: 2026
doi: "10.48550/arxiv.2611.12678"
doi_type: arxiv-repository-doi
arxiv: "2611.12678v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12678"
latest_url: "https://arxiv.org/abs/2611.12678"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "09851d315b2b4180c1aab9e979a284884a241e5fd374e9523005ff9b818d7c60"
arxiv_abs_html_sha256: "cd7d22e2eb3647ef05c5f8faab2a3b1c69ac4ad2bcd07d190cb3c4a871061eeb"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Library of Hands: Fix the Hands, Not the World Model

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

- `Digest: November 10`; ledger line 244; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Library of Hands: Fix the Hands, Not the World Model** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Library of Hands keeps the world model frozen and corrects only the map from commands to applied actions, reading that map through the frozen model by finding the action that best explains the change between two camera images, and storing every hand so a returning set-up is recognized rather than relearned. It reports that a frozen planner with the LeWM world model falls from 77.5% to 7.8% success when commands are turned by 90 degrees, and that LoH more than doubles success on three simulated tasks from 28.6% to 62.3% while losing only 0.6 percentage points when nothing changes. ([abstract](https://arxiv.org/abs/2611.12678))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the abstract does not say how many readings or episodes each hand estimate needs, and the two of three real-pretrained models that work leave the condition for failure unstated. The result is a precise statement of set-up shift for 9D: the same command moves the robot differently, and storing the corrected hand is a memory write with a clear revisit test. ([abstract](https://arxiv.org/abs/2611.12678))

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

- Current record page: https://arxiv.org/abs/2611.12678
- Versioned PDF: https://arxiv.org/pdf/2611.12678v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12678 (captured bytes SHA-256 `09851d315b2b4180c1aab9e979a284884a241e5fd374e9523005ff9b818d7c60`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 244

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

