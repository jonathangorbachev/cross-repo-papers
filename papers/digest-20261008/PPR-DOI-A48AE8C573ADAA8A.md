---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A48AE8C573ADAA8A
title: "Gated Memory: Admission-Controlled Memory Formation for Conversational AI"
authors: ["Preeti Saraswat", "Divya Neelagiri", "Ajay Manoj"]
year: 2026
doi: "10.48550/arxiv.2610.11270"
doi_type: arxiv-repository-doi
arxiv: "2610.11270v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11270"
latest_url: "https://arxiv.org/abs/2610.11270"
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
categories: ["cs.CL", "cs.AI", "cs.IR", "cs.LG"]
primary_category: "cs.CL"
digest_date: October 7–8
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "8d892cef75ce0cefd5eacd1fd758b39aa1b0f0430af765bf744e8c90138d4fcc"
arxiv_abs_html_sha256: "c2b625c98703cad029bdb99ef961466ea524af03102ae5df81647d3c86e4961b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Gated Memory: Admission-Controlled Memory Formation for Conversational AI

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

- `Digest: October 7–8`; ledger line 264; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Gated Memory: Admission-Controlled Memory Formation for Conversational AI** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: the paper argues memory quality is bottlenecked at formation - the moment a fact is first written to storage - where context (such as a permanent user attribute versus a transient situation) is lost once extraction produces a subject-relation-object triple. Gated Memory interposes an admission gate before extraction plus a conditional enrichment stage that decomposes admitted content into atomic facts tagged with provenance and scope, and the authors report an overall +2.6% relative improvement in LLM-judge accuracy over a baseline with identical retrieval and generation on the LoCoMo-10 benchmark. ([abstract](https://arxiv.org/abs/2610.11270))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Relevant to memory writing/formation (admission gating, provenance, grounded writes) in the CELL/9D memory program. Abstract-only: a single benchmark and one judge-based metric under identical retrieval/generation give no mechanism ablation, and no comparison to an energy- or posterior-based write shows whether admission control is the causal factor. ([abstract](https://arxiv.org/abs/2610.11270))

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

- Current record page: https://arxiv.org/abs/2610.11270
- Versioned PDF: https://arxiv.org/pdf/2610.11270v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11270 (captured bytes SHA-256 `8d892cef75ce0cefd5eacd1fd758b39aa1b0f0430af765bf744e8c90138d4fcc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 264

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

