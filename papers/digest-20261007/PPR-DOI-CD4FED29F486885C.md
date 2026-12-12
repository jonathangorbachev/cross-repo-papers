---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD4FED29F486885C
title: "From Local Evidence to Safety Verdicts: Causal Tracing in Vision-Language Models"
authors: ["Faezeh Dehghan Tarzjani", "Mevan Wijewardena", "Alexander Romanus", "Sampad Mohanty"]
year: 2026
doi: "10.48550/arxiv.2610.07514"
doi_type: arxiv-repository-doi
arxiv: "2610.07514v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07514"
latest_url: "https://arxiv.org/abs/2610.07514"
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
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "eeaaf595bc133ab30cf8229505a6ba3a8f3d3be072bcf2ae8834148a1f8820f6"
arxiv_abs_html_sha256: "78e7f263ebb2d6fef79b0105ea4eef373c419327f66668d984a4b4a60ae41506"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# From Local Evidence to Safety Verdicts: Causal Tracing in Vision-Language Models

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

- `Digest: October 7`; ledger line 448; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **From Local Evidence to Safety Verdicts: Causal Tracing in Vision-Language Models** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces SSU-Bench, a dataset of matched safe and unsafe image-text combinations constructed using single-item prompt edits or image edits with annotated intended regions, and reports across three vision-language models that transferring internal states between paired inputs changes the safety verdict: interventions at the changed input positions are effective in earlier decoder layers while interventions at the final input token become effective later. A linear readout of the final-token state predicts the model's own verdict, including incorrect judgments, and cross-model comparisons reveal similarities in the patterns of counterfactual change. ([abstract](https://arxiv.org/abs/2610.07514))
- `Digest: October 7` relevance and boundary cell (verbatim): Matters for 9D's monitoring and interpretability themes: it locates where a joint safety judgment is causally influenceable and distinguishes a readable model decision from a correct safety judgment. Abstract-only: effect sizes, layer-boundary robustness, and whether the reported transition maps onto behavioral control beyond the constructed matched pairs are not established. ([abstract](https://arxiv.org/abs/2610.07514))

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

- Current record page: https://arxiv.org/abs/2610.07514
- Versioned PDF: https://arxiv.org/pdf/2610.07514v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07514 (captured bytes SHA-256 `eeaaf595bc133ab30cf8229505a6ba3a8f3d3be072bcf2ae8834148a1f8820f6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 448

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

