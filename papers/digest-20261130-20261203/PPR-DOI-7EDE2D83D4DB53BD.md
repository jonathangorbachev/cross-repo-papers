---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7EDE2D83D4DB53BD
title: "Decomposing and Detecting Shared Error Across Models"
authors: ["Matt Gorbett", "Sina Shaham", "Suman Jana"]
year: 2026
doi: "10.48550/arxiv.2611.38906"
doi_type: arxiv-repository-doi
arxiv: "2611.38906v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.38906"
latest_url: "https://arxiv.org/abs/2611.38906"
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
digest_date: 2026-12-03
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b"
datacite_json_sha256: "2fc94e01b5153d78985bda0c0c649f83cc9ef5e5dcc860a4304fb79a98d0ece8"
arxiv_abs_html_sha256: "519ffe121445c52a0d3ddb536146bef9e17f6259d7307662be20f0dfb70498f1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Decomposing and Detecting Shared Error Across Models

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

- `Digest: November 30–December 3`; ledger line 422; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Decomposing and Detecting Shared Error Across Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Evaluating 15 open-weight models (1.7B-405B) across five datasets on fixed claims, the authors show up to 37% of jointly accepted claims at matched positive rates are false (with a label-free complementary-claim consistency floor certifying at least 11%), and linear probes cut false agreement from 13% to 9% purely via higher accuracy rather than lower error correlation, while cross-family pairs cut correlation from 0.36 to 0.26 with negligible false-agreement change (9.8% vs. 8.9% mass-mean; 8.4% vs. 8.9% logistic). Shared-error detectors reach 0.82 AUROC in-domain (0.77 label-free) but drop to 0.64-0.66 on unseen datasets. ([abstract](https://arxiv.org/abs/2611.38906))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Critical safety and scalable-oversight finding demonstrating that inter-model agreement, cross-family pairing, and linear probes do not eliminate correlated errors. Abstract-only: does not name the 15 models, five datasets, or probed layers, nor report per-dataset spreads or sample sizes. ([abstract](https://arxiv.org/abs/2611.38906))

Also listed in the December 7 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 7`; ledger line 232; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Decomposing and Detecting Shared Error Across Models** · P1
- `Digest: December 7` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior digest
- `Digest: December 7` finding cell (verbatim): Formalizes false agreement between evaluating models and introduces a label-free consistency floor using complementary claim pairs across 15 open-weight models (1.7B-405B) and five datasets, finding that up to 37% of jointly accepted claims at matched positive rates are false (with the consistency floor certifying at least 11%). Activation-based linear probes lower false agreement from 13% to 9% solely via higher accuracy without reducing error correlation, cross-family pairings lower correlation from 0.36 to 0.26 with negligible false-agreement change (9.8% vs. 8.9% mass-mean; 8.4% vs. 8.9% logistic), and shared-error detectors drop from 0.82 (supervised mass-mean) and 0.77 (label-free logistic probe-confidence) AUROC in-domain to 0.64-0.66 on unseen datasets. ([abstract](https://arxiv.org/abs/2611.38906))
- `Digest: December 7` relevance and boundary cell (verbatim): Crucial for scalable oversight, AI safety, and representation probing, quantifying how correlated mistakes undermine cross-model auditing and resist cross-family pairing or linear probing. Abstract-only: omits the 15 model names, the five dataset names, complementary claim-pair construction rules, and probe layer selection details. ([abstract](https://arxiv.org/abs/2611.38906))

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

- Current record page: https://arxiv.org/abs/2611.38906
- Versioned PDF: https://arxiv.org/pdf/2611.38906v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-00.xml` (SHA-256 `338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38906 (captured bytes SHA-256 `2fc94e01b5153d78985bda0c0c649f83cc9ef5e5dcc860a4304fb79a98d0ece8`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2611.38906.html` (SHA-256 `519ffe121445c52a0d3ddb536146bef9e17f6259d7307662be20f0dfb70498f1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 422 (and 232 in the December 7 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
