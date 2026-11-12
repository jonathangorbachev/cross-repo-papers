---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DD65F02C352B0C9E
title: "A Comprehensive Survey of Agent Distillation across Models, Artifacts, and Harnesses"
authors: ["Ziluowen Luo", "Senzhang Wang", "Chaozhuo Li", "Jun Yin", "Hao Yan", "Ming Cheng", "Chenxu Wang", "Songyang Liu", "Litian Zhang", "Qiwei Ye", "Zheng Liu", "Chengqi Zhang", "Philip S. Yu"]
year: 2026
doi: "10.48550/arxiv.2609.36630"
doi_type: arxiv-repository-doi
arxiv: "2609.36630v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.36630"
latest_url: "https://arxiv.org/abs/2609.36630"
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
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "3471910c244319c9328fe62b0a982c87a38738b7b7ffaabb789f0dbfcb8ad733"
arxiv_abs_html_sha256: "8335db93c159a2e0f07743d7056a9f067594397b8574cf5f21425ee9cc483c87"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# A Comprehensive Survey of Agent Distillation across Models, Artifacts, and Harnesses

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

- `Digest: November 11`; ledger line 182; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **A Comprehensive Survey of Agent Distillation across Models, Artifacts, and Harnesses** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): The survey defines Agent Distillation as persistent incorporation of teacher knowledge into a student realisation A=(M,R,H) and admits a process only when three conditions hold, so in-context learning, inference-time consultation and multi-agent collaboration fall outside the scope when their effects end with the episode. It arranges transfer on a 3 × 3 source-destination matrix whose six off-diagonal paths form three pairs, and specifies component-restoration and four-way interaction tests for attributing a retained capability to model, artifact or harness. ([full text](https://arxiv.org/pdf/2609.36630v2))
- `Digest: November 11` relevance and boundary cell (verbatim): For 9D it is a checklist for two decisions: whether a claimed capability really persists after the teacher is withdrawn, and which component - weights, store or controller - a gain should be credited to. It reports no measurement of its own, so it cannot show that its attribution tests change a data-value or memory decision, and its substrate assignment is an organising choice that no experiment in the survey tests. ([full text](https://arxiv.org/pdf/2609.36630v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Scope: three conditions must hold, and episode-bound interaction is excluded — 3 conditions; in-context learning, inference-time consultation and multi-agent collaboration excluded when effects end with the episode (p. 9): "in-context learning [7], inference-time consultation [64], and multi-agent collaboration [49, 106] do not constitute Agent Distillation when their effects end with the current episode."
- Taxonomy: three principal knowledge substrates — 3 substrates: parametric model, reusable artifacts, execution harness (p. 4): "Under this view, we distinguish three principal knowledge substrates."
- Cross-substrate transfer structure — 3 x 3 source-destination matrix; six off-diagonal paths in three pairs (p. 22): "The three substrates define a 3 × 3 source–destination matrix. Its diagonal preserves the primary form of knowledge. The six off-diagonal paths fall into three pairs."
- Interaction test between two changed components — four combinations of original and distilled versions (p. 27): "Evaluate all four combinations of their original and distilled versions."
- Survey cutoff — studies available through August 31, 2026 (p. 9): "to capture recent studies available through August 31, 2026"

- Boundary (search pipeline): It establishes no empirical claim: no method is run, no effect size is reported, and the separability of model, artifact and harness is assumed rather than tested. It gives no corpus size or coding protocol with reliability, so its coverage of the literature cannot be audited from the paper.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2609.36630v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2609.36630
- Versioned PDF: https://arxiv.org/pdf/2609.36630v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.36630 (captured bytes SHA-256 `3471910c244319c9328fe62b0a982c87a38738b7b7ffaabb789f0dbfcb8ad733`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 182

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

