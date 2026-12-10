---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C0E3FA2D10FDD1A1
title: "Under the Influence - of What? A Controlled Evaluation of Influence Functions"
authors: ["Johannes Gabriel Sindlinger", "Arzu Burcu Güven", "Rob van der Goot", "Anna Rogers"]
year: 2026
doi: "10.48550/arxiv.2611.34373"
doi_type: arxiv-repository-doi
arxiv: "2611.34373v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.34373"
latest_url: "https://arxiv.org/abs/2611.34373"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e"
datacite_json_sha256: "ef1cad14d6f05136f3487f1cde7a27b19d2792845a34139752c7d3db77786249"
arxiv_abs_html_sha256: "aa9f1d15e623a3def1fd03f28af863c8486e8183d682055b166462cce89bcf27"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Under the Influence - of What? A Controlled Evaluation of Influence Functions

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

- `Digest: November 30–December 3`; ledger line 386; section: Mechanistic interpretability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Under the Influence - of What? A Controlled Evaluation of Influence Functions** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior digest
- `Digest: November 30–December 3` finding cell (verbatim): Using controlled data-split retraining on GPT-2 models (68M-5.6B training tokens), the authors test whether examples ranked as influential by GradSim, TrackStar, and K-FAC actually carry properties relevant to target linguistic phenomena and factual knowledge. On average, influential examples are relevant, but they do not always bear the target properties directly, and both the ratio and kind of relevance vary by setting. ([abstract](https://arxiv.org/abs/2611.34373))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Audits the faithfulness of Hessian-based pretraining data attribution methods used in interpretability and data-centric ML. Abstract-only: reports no quantitative relevance ratios, per-method comparisons among GradSim, TrackStar, and K-FAC, or model parameter sizes. ([abstract](https://arxiv.org/abs/2611.34373))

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

- Current record page: https://arxiv.org/abs/2611.34373
- Versioned PDF: https://arxiv.org/pdf/2611.34373v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-07.xml` (SHA-256 `ea502c601d5d133afd53226dd802f446d0e0286de8f8ab9378596f8ee89a1d8e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.34373 (captured bytes SHA-256 `ef1cad14d6f05136f3487f1cde7a27b19d2792845a34139752c7d3db77786249`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.34373.html` (SHA-256 `aa9f1d15e623a3def1fd03f28af863c8486e8183d682055b166462cce89bcf27`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 386

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
