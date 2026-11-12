---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0AEB09BD9B730E2B
title: "Autonomous Continual Learning and Knowledge Transfer via Cortex-Inspired Neural Assemblies"
authors: ["Kevin L. McKee"]
year: 2026
doi: "10.48550/arxiv.2611.11717"
doi_type: arxiv-repository-doi
arxiv: "2611.11717v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11717"
latest_url: "https://arxiv.org/abs/2611.11717"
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
digest_date: 2026-11-10
digest_section: "Memory writing, consolidation, and support validity"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "bbfe340942517b78e330dcf91a317a6b0a952fb5de90c53bb4a3da0f55ab730e"
arxiv_abs_html_sha256: "d4a431dffe72a915df53536e285449275d886814f5ffaa2704e7ebc4559daea3"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Autonomous Continual Learning and Knowledge Transfer via Cortex-Inspired Neural Assemblies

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

- `Digest: November 10`; ledger line 189; section: Memory writing, consolidation, and support validity; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Autonomous Continual Learning and Knowledge Transfer via Cortex-Inspired Neural Assemblies** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Functional Task Networks formulate continual learning as a distributed stochastic mixture of experts in which a sparse binary routing mask is computed at inference from a small support sample of input-output pairs, and per-batch router reconfiguration with mask-overlap-filtered replay shapes a basis of overlapping, partially trained subnetworks. The authors report that it retains solutions nearly as well as disjoint-mask isolation on block-sequential continual learning and transfer tasks, attains the lowest pre-update head-start loss among matched-architecture comparators, and that its learned mask-overlap geometry tracks the known concept-sharing structure, with support-set mask reconfiguration necessary for retention under correlated concept shift. ([abstract](https://arxiv.org/abs/2611.11717))
- `Digest: November 10` relevance and boundary cell (verbatim): Its mask-overlap geometry is a concrete instance of the claim that the interference structure of a memory should follow the concept structure of the tasks, which bears on whether CELL and replay consolidation could be addressed by address rather than by gradient. Abstract-only: no number, benchmark name, seed or budget appears, so nearly as well and lowest are author characterisations a full text would have to support before this is usable as a comparator. ([abstract](https://arxiv.org/abs/2611.11717))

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

- Current record page: https://arxiv.org/abs/2611.11717
- Versioned PDF: https://arxiv.org/pdf/2611.11717v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11717 (captured bytes SHA-256 `bbfe340942517b78e330dcf91a317a6b0a952fb5de90c53bb4a3da0f55ab730e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 189

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

