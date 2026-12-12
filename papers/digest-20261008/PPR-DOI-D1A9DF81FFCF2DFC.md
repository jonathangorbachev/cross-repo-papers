---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D1A9DF81FFCF2DFC
title: "Never Look Back: Understanding Persistence in 3D Object Memory from Egocentric Videos"
authors: ["Shravan Chaudhari", "William Paul", "Suchi Saria", "Rama Chellappa", "Homanga Bharadhwaj"]
year: 2026
doi: "10.48550/arxiv.2610.10538"
doi_type: arxiv-repository-doi
arxiv: "2610.10538v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10538"
latest_url: "https://arxiv.org/abs/2610.10538"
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
categories: ["cs.CV", "cs.AI", "cs.RO"]
primary_category: "cs.CV"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "b450f957235dac6b0f9c98e5bf94afeeb505ae3129a24b303a629798c3dfd364"
arxiv_abs_html_sha256: "7120ece257a4ef44a17264d6fde13d299b065fbb6b34c35633993e1e55e3e230"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Never Look Back: Understanding Persistence in 3D Object Memory from Egocentric Videos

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

- `Digest: October 7–8`; ledger line 358; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Never Look Back: Understanding Persistence in 3D Object Memory from Egocentric Videos** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The authors present Ledger, a persistent 3D object memory from egocentric video that combines object locations, histories, and contextual descriptions, associates observations across a recording, retains objects after they leave view, and records a move only after repeated evidence. Ledger raises HD-EPIC accuracy from 29.7% to 42.6% and UCS-Bench accuracy from 33.8% to 38.5%, localizes Ego4D objects with a 0.99 m median error on returned predictions, and on 100 stitched multi-scene streams exposes failures in both retrieval and construction, with per-scene construction partially recovering performance lost across scene changes. ([abstract](https://arxiv.org/abs/2610.10538))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: Ledger is a persistent-memory comparator for the 9D World 3 / long-horizon-memory program, including evidence-gated writes and retention of off-view objects. Abstract-only: it is scored by video question-answering accuracy rather than closed-loop behavior, and the abstract gives no ablation isolating which memory components cause the gains. ([abstract](https://arxiv.org/abs/2610.10538))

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

- Current record page: https://arxiv.org/abs/2610.10538
- Versioned PDF: https://arxiv.org/pdf/2610.10538v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10538 (captured bytes SHA-256 `b450f957235dac6b0f9c98e5bf94afeeb505ae3129a24b303a629798c3dfd364`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 358

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

