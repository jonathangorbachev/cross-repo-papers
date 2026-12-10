---
type: paper
provenance: external-literature
paper_id: PPR-DOI-75F7C5457F3CCCD4
title: "Small Vision-Language Models See More Than They Say: Label-Free Self-Teaching from Their Own Attention"
authors: ["Haziq Mohammad Khalid", "Omar Arif"]
year: 2026
doi: "10.48550/arxiv.2612.08398"
doi_type: arxiv-repository-doi
arxiv: "2612.08398v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08398"
latest_url: "https://arxiv.org/abs/2612.08398"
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
categories: ["cs.CV", "cs.CL"]
primary_category: "cs.CV"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f"
datacite_json_sha256: "0db129bce16d57e00e171da48a1f15991de92a47918ea3fa5037a627f061f916"
arxiv_abs_html_sha256: "44989a86ceb7f4ad67752ad3d529a209e88d327a24fd0bb8e4dffd9a056b849d"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Small Vision-Language Models See More Than They Say: Label-Free Self-Teaching from Their Own Attention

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

- `Digest: December 8`; ledger line 247; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Small Vision-Language Models See More Than They Say: Label-Free Self-Teaching from Their Own Attention** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Extracting pseudo-labels from a single frozen forward pass's attention maps via a fixed geometric rule to train one input-independent answer-position vector—without gold labels for training or model selection—gains up to +16.8 points on CV-Bench and EmbSpatial-Bench across four VLM families (0.8B-9B, retaining 58-96% of gold-label gains when the attention oracle beats the base model), lifts label-free Qwen3.5-9B to match frozen Qwen3.5-27B on EmbSpatial-2D (88.5% vs. 88.9%), transfers to 12 of 16 unseen spatial benchmarks, and extends to 3D distance (+14.2 points on CV-Bench Distance). Across scale, the attention-oracle versus model-output gap narrows from +20.7 points at 2B to +2.4 at 27B, indicating readout failures shrink with scale. ([abstract](https://arxiv.org/abs/2612.08398))
- `Digest: December 8` relevance and boundary cell (verbatim): Bridges interpretability and label-free post-training by turning a VLM's internal attention localization into a self-teaching signal that diagnoses and fixes readout bottlenecks in smaller models. Abstract-only: does not name the other three VLM families, specify training step counts or per-benchmark baselines, or show gains beyond 27B. ([abstract](https://arxiv.org/abs/2612.08398))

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

- Current record page: https://arxiv.org/abs/2612.08398
- Versioned PDF: https://arxiv.org/pdf/2612.08398v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08398 (captured bytes SHA-256 `0db129bce16d57e00e171da48a1f15991de92a47918ea3fa5037a627f061f916`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08398.html` (SHA-256 `44989a86ceb7f4ad67752ad3d529a209e88d327a24fd0bb8e4dffd9a056b849d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 247

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
