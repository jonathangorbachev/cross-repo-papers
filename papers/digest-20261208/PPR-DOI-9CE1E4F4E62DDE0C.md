---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9CE1E4F4E62DDE0C
title: "Geometry and Causal Effects of Truth Directions During Roleplay"
authors: ["Elliot Nelson", "Derek Shiller"]
year: 2026
doi: "10.48550/arxiv.2612.08258"
doi_type: arxiv-repository-doi
arxiv: "2612.08258v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.08258"
latest_url: "https://arxiv.org/abs/2612.08258"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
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
datacite_json_sha256: "3bb33923bfef9088b579c0e226ddefbad23eee0dae68a2c774cde561a10feaac"
arxiv_abs_html_sha256: "14cf20f15b40aefb11f3f8dd4dd2434d16ac617c52211cbde1c183e770034a99"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Geometry and Causal Effects of Truth Directions During Roleplay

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

- `Digest: December 8`; ledger line 275; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Geometry and Causal Effects of Truth Directions During Roleplay** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): In Qwen3-32B and Llama-3.3-70B-Instruct evaluated on prefilled roleplay dialogs where character stance is decorrelated from statement truth, late-layer difference-in-mean truth directions largely span a two-dimensional plane: a primary 'planned-output' axis that tracks and causally controls the upcoming answer, and a secondary 'conflict' axis active when the character's stance is false whose sign separates true-rejected from false-affirmed claims and flips a small fraction of answers when patched over a narrow layer band. Separately, logistic-regression probes find an out-of-plane direction predicting both truth and opposing character belief, though ablations indicate feature mixing and only partial cross-character transfer. ([abstract](https://arxiv.org/abs/2612.08258))
- `Digest: December 8` relevance and boundary cell (verbatim): Clarifies why truth probes remain linearly decodable during roleplay of false beliefs while cautioning against treating linear probe directions as pure, context-invariant truth representations. Abstract-only: reports no probe accuracies, causal flip percentages, layer indices, or dataset and sample counts. ([abstract](https://arxiv.org/abs/2612.08258))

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

- Current record page: https://arxiv.org/abs/2612.08258
- Versioned PDF: https://arxiv.org/pdf/2612.08258v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-03.xml` (SHA-256 `7c24452eaf77977836e9e38825cf1727887d6bf84ee015957e90ff47a5c8657f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.08258 (captured bytes SHA-256 `3bb33923bfef9088b579c0e226ddefbad23eee0dae68a2c774cde561a10feaac`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.08258.html` (SHA-256 `14cf20f15b40aefb11f3f8dd4dd2434d16ac617c52211cbde1c183e770034a99`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 275

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
