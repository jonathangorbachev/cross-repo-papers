---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9ABF1816A9E8BBF5
title: "Sufficient Before Necessary: Redundant Visual Pathways in Vision-Language Models"
authors: ["Yuanao Wang", "Isabel Papadimitriou"]
year: 2026
doi: "10.48550/arxiv.2612.08358"
doi_type: arxiv-repository-doi
arxiv: "2612.08358v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08358"
latest_url: "https://arxiv.org/abs/2612.08358"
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
categories: ["cs.CL", "cs.CV"]
primary_category: "cs.CL"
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
datacite_json_sha256: "26ad5ef27b32901e1d067d4911c8092ca66f87d35072cd69e4da4d3904654f31"
arxiv_abs_html_sha256: "02a07a6db1d7159e63372f7cdfd87e87486d430e0a81566dff9147796c2cd45f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Sufficient Before Necessary: Redundant Visual Pathways in Vision-Language Models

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

- `Digest: December 8`; ledger line 278; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Sufficient Before Necessary: Redundant Visual Pathways in Vision-Language Models** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Activation patching between real-image and blank-image runs on object recognition across Emu3-Chat, Janus-Pro, and Qwen2.5-VL shows that earlier-layer activations carry sufficient visual evidence to restore recognition in blank-image runs before later layers become locally necessary (where blank-image patching degrades outputs). This divergence stems from redundant pathways—patching either the last-token residual stream or the image-token contribution alone causes little harm whereas patching both causes large degradation—while low-rank patching reveals compact label recovery in late non-final layers whose dependence on label-readout directions holds in Janus-Pro but not Qwen2.5-VL or Emu3. ([abstract](https://arxiv.org/abs/2612.08358))
- `Digest: December 8` relevance and boundary cell (verbatim): Explains why activation patching (sufficiency) and ablation or lesioning (necessity) can disagree in VLM circuit analysis, highlighting parallel redundant streams and cross-architecture differences in readout encoding. Abstract-only: provides no quantitative accuracy or logit metrics, dataset or sample sizes, layer ranges, or model parameter scales. ([abstract](https://arxiv.org/abs/2612.08358))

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

- Current record page: https://arxiv.org/abs/2612.08358
- Versioned PDF: https://arxiv.org/pdf/2612.08358v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08358 (captured bytes SHA-256 `26ad5ef27b32901e1d067d4911c8092ca66f87d35072cd69e4da4d3904654f31`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08358.html` (SHA-256 `02a07a6db1d7159e63372f7cdfd87e87486d430e0a81566dff9147796c2cd45f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 278

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
