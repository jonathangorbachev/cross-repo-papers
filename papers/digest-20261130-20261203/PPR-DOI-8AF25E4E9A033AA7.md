---
type: paper
provenance: external-literature
paper_id: PPR-DOI-8AF25E4E9A033AA7
title: "Large Language Models as Nonlinear Dynamical Systems: The Three Clocks of Depth, Training, and Generation"
authors: ["Maor Farid"]
year: 2026
doi: "10.48550/arxiv.2611.21983"
doi_type: arxiv-repository-doi
arxiv: "2611.21983v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.21983"
latest_url: "https://arxiv.org/abs/2611.21983"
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
categories: ["cs.LG", "cs.CL", "math.DS", "nlin.CD"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Model dynamics and physics"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b"
datacite_json_sha256: "9f799d48bdf0d85b1c6d1243eecd727381d1e4e62e7ad20dea73bb408d665356"
arxiv_abs_html_sha256: "ef8d053421ec1e8cf03ae17497f50bd16f0d8f9a88f9c93e1c9b9d929beb9925"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Large Language Models as Nonlinear Dynamical Systems: The Three Clocks of Depth, Training, and Generation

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

- `Digest: November 30–December 3`; ledger line 488; section: Model dynamics and physics; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Large Language Models as Nonlinear Dynamical Systems: The Three Clocks of Depth, Training, and Generation** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: November 30–December 3` finding cell (verbatim): Condensing roughly 200 papers into a Three-Clock Dictionary mapping fifteen nonlinear-dynamics concepts across layer depth, training steps, and generation tokens, the author pairs reduced-order models with laptop-CPU experiments on GPT-2 and Pythia. Repetition-loop escape obeys an Arrhenius law with the logit gap as barrier—implying escape temperature falls as 1/ln N with generation length N and rises with model size—while training makes Pythia layers more expansive and a small transformer trains at a multi-mode edge of stability. ([abstract](https://arxiv.org/abs/2611.21983))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly advances model dynamics and physics by unifying scattered LLM phenomena into testable reduced-order dynamical laws verified on open checkpoints. Abstract-only: omits quantitative goodness-of-fit statistics, exact Pythia/GPT-2 sizes and training steps examined, and notes the derived escape controllers do not yet outperform fixed temperature. ([abstract](https://arxiv.org/abs/2611.21983))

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

- Current record page: https://arxiv.org/abs/2611.21983
- Versioned PDF: https://arxiv.org/pdf/2611.21983v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-06.xml` (SHA-256 `5d45863dda7853efd95f7aed103f096dffa48e11133fc86e9b8cdbf907f70c6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.21983 (captured bytes SHA-256 `9f799d48bdf0d85b1c6d1243eecd727381d1e4e62e7ad20dea73bb408d665356`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.21983.html` (SHA-256 `ef8d053421ec1e8cf03ae17497f50bd16f0d8f9a88f9c93e1c9b9d929beb9925`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 488

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
