---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DD7BB36D1863178E
title: "With Tools or Because of Tools? Tracing Capability Gains in Multimodal Agents"
authors: ["Jiawei Guo", "Donglei Yu", "Yu Chen", "Xiang Wang", "Shuai Li", "Xinpei Zhao", "Huaxing Liu", "Qinghao Wang", "Minpeng Liao"]
year: 2026
doi: "10.48550/arxiv.2606.02357"
doi_type: arxiv-repository-doi
arxiv: "2606.02357v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.02357"
latest_url: "https://arxiv.org/abs/2606.02357"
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
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "3fa70b82a0d1cab9a1e5872090fb977e9212629f49548dd1ad0c4f1b16e3fcaa"
arxiv_abs_html_sha256: "156a514b1cd554698b6d7a8db1776c5081f46c738cb596c930ac2a37ff4377fe"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# With Tools or Because of Tools? Tracing Capability Gains in Multimodal Agents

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

- `Digest: November 11`; ledger line 303; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **With Tools or Because of Tools? Tracing Capability Gains in Multimodal Agents** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper compares two thinking-with-images agents, Thyme and DeepEyesV2, each against a tool-free counterpart and a pure-text reasoner trained from the same source pool without tool-calling trajectories, across real-world understanding, OCR, chart understanding and mathematical reasoning. It reports that tool access yields little consistent aggregate improvement, does not reliably reduce generated-token cost, and leaves only a small tool-only solved set, with 93% of DeepEyesV2's tool-solved problems and 96% of Thyme's also solved by at least one non-tool setting. ([abstract](https://arxiv.org/abs/2606.02357))
- `Digest: November 11` relevance and boundary cell (verbatim): It is the cleanest recent instance of the mechanism-versus-outcome question 9D keeps asking, since a capability gain is credited to a component only after matched non-tool and format-only ablations, and the answer here is that the trace shows tool use rather than tool contribution. Abstract-only: the benchmarks, model sizes and sample sizes are unnamed, and 93% and 96% are shares of already-solved tool problems rather than of all problems, so the abstract cannot establish the size of any overall capability gap. ([abstract](https://arxiv.org/abs/2606.02357))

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

- Current record page: https://arxiv.org/abs/2606.02357
- Versioned PDF: https://arxiv.org/pdf/2606.02357v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.02357 (captured bytes SHA-256 `3fa70b82a0d1cab9a1e5872090fb977e9212629f49548dd1ad0c4f1b16e3fcaa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 303

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

