---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B44DEC2C360CC7C6
title: "Which Way Did It Move? Diagnosing and Overcoming Directional Motion Blindness in Video-LLMs"
authors: ["Jongseo Lee", "Hyuntak Lee", "Sunghun Kim", "Sooa Kim", "Jihoon Chung", "Jinwoo Choi"]
year: 2026
doi: "10.48550/arxiv.2605.22823"
doi_type: arxiv-repository-doi
arxiv: "2605.22823v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.22823"
latest_url: "https://arxiv.org/abs/2605.22823"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5"
datacite_json_sha256: "5c90a61ae925d1704b19f077b46a34567d11d28907c216cadeb122fb2ac3f0c9"
arxiv_abs_html_sha256: "531fecdade6db50e0c7f02b277016f3bb3a33c13b81936a06f8db1b4948e7659"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Which Way Did It Move? Diagnosing and Overcoming Directional Motion Blindness in Video-LLMs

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

- `Digest: October 7–8`; ledger line 453; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Which Way Did It Move? Diagnosing and Overcoming Directional Motion Blindness in Video-LLMs** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Most evaluated Video-LLMs perform near chance on simple single-object motion-direction videos, a failure the authors call directional motion blindness, while motion direction remains linearly accessible from the vision encoder, projector, and LLM hidden states and the readout fails to bind it to the correct verbal answer option. Instruction tuning with DeltaDirect improves motion-direction accuracy from 25.9% to 85.9% on MoDirect-SynBench and by 21.4 points on MODIRECT-REALBENCH over the vanilla baseline without real-world tuning data. ([abstract](https://arxiv.org/abs/2605.22823))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A clean case of information being linearly present yet not bound to behavior, matching 9D's recoverability-versus-causal-use interest. Abstract-only: it is a video-understanding deficit on the authors' own benchmark family, with no independent transfer test reported. ([abstract](https://arxiv.org/abs/2605.22823))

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

- Current record page: https://arxiv.org/abs/2605.22823
- Versioned PDF: https://arxiv.org/pdf/2605.22823v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-09.xml` (SHA-256 `82d78e545dd09e75ea56ee554dc287c240ce8987c95243ba2bce5b8291822ee5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.22823 (captured bytes SHA-256 `5c90a61ae925d1704b19f077b46a34567d11d28907c216cadeb122fb2ac3f0c9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 453

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

