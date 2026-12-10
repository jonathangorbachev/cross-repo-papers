---
type: paper
provenance: external-literature
paper_id: PPR-DOI-444E985B6555DEDD
title: "What Do Converging Representations Share? A Channel-Theoretic Content Decomposition of Cross-Modal Alignment"
authors: ["Fatih Kutlu"]
year: 2026
doi: "10.48550/arxiv.2612.08354"
doi_type: arxiv-repository-doi
arxiv: "2612.08354v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08354"
latest_url: "https://arxiv.org/abs/2612.08354"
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
categories: ["cs.LG", "cs.CL", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f"
datacite_json_sha256: "fd3d87ad059bfbe66a70999d576681a09221d3096ca46e51b8296c5da484b517"
arxiv_abs_html_sha256: "44ab9078e2f98b7022eeadffe22465bf32768d03f17f2e2368db74dc774104df"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# What Do Converging Representations Share? A Channel-Theoretic Content Decomposition of Cross-Modal Alignment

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

- `Digest: December 8`; ledger line 277; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **What Do Converging Representations Share? A Channel-Theoretic Content Decomposition of Cross-Modal Alignment** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Formalizing representational alignment via Barwise-Seligman channel theory and decomposing it with exact Shapley values over 64 input-removal subsets (with impossibility certificates on controlled data), preregistered experiments pairing DINOv2 with Qwen2.5 on CLEVR-like scenes and COCO show alignment is not a shared shortcut but concentrates in a narrow slice of mutually visible, high-variance content—object size in controlled scenes and object nouns on COCO (71% of the gain over the caption skeleton). Although color is decoded accurately in both models, it contributes negligibly to cross-modal alignment (persisting on grayscale images), whereas caption length independently drives alignment and concentrates variance in a few intermediate language-model dimensions. ([abstract](https://arxiv.org/abs/2612.08354))
- `Digest: December 8` relevance and boundary cell (verbatim): Sharpens debates around the Platonic Representation Hypothesis by showing high linear decodability of a feature does not imply it drives cross-modal convergence, and isolates length confounders in intermediate LLM layers. Abstract-only: tests a single DINOv2-Qwen2.5 pair, omits raw alignment scores and model parameter sizes, and does not test alignment metrics beyond the chosen framework. ([abstract](https://arxiv.org/abs/2612.08354))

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

- Current record page: https://arxiv.org/abs/2612.08354
- Versioned PDF: https://arxiv.org/pdf/2612.08354v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08354 (captured bytes SHA-256 `fd3d87ad059bfbe66a70999d576681a09221d3096ca46e51b8296c5da484b517`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08354.html` (SHA-256 `44ab9078e2f98b7022eeadffe22465bf32768d03f17f2e2368db74dc774104df`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 277

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
