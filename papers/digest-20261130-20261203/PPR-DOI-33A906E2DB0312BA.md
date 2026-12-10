---
type: paper
provenance: external-literature
paper_id: PPR-DOI-33A906E2DB0312BA
title: "Projective Steering of In Situ-Identified Attention Heads Improves Directional Relation Prediction in Vision-Language Models"
authors: ["Patricia Stöhr", "Hannah Kniesel", "Timo Ropinski"]
year: 2026
doi: "10.48550/arxiv.2611.38708"
doi_type: arxiv-repository-doi
arxiv: "2611.38708v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38708"
latest_url: "https://arxiv.org/abs/2611.38708"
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
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "d930135da325f1727b72cd284c0740b3f7731e9d2bc8f28a7820f0190b4394f0"
arxiv_abs_html_sha256: "a4f30205908851909d63084cdd9dad5a4a14c3e4839eda941d84cd7590113203"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Projective Steering of In Situ-Identified Attention Heads Improves Directional Relation Prediction in Vision-Language Models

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

- `Digest: November 30–December 3`; ledger line 368; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Projective Steering of In Situ-Identified Attention Heads Improves Directional Relation Prediction in Vision-Language Models** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Using activation patching and faithfulness analysis rather than correlational probing, the authors find that 1% of language-decoder attention heads drive directional relation prediction in VLMs, and propose projective steering to amplify mean-centered head activations along a spatially discriminative direction. Steering these heads improves directional relation accuracy by 1.4, 6.5, and 7.9 percentage points on average for InternVL3.5, Ministral3, and Gemma3 without degrading general VQA, outperforming evaluated spatial inference-time baselines. ([abstract](https://arxiv.org/abs/2611.38708))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Demonstrates causal head localization paired with input-conditioned projective steering as a clean upgrade over probing-based fixed-vector steering for mech interp and VLM reliability. Abstract-only: omits specific directional and VQA benchmark names, baseline accuracies, absolute head counts, model parameter scales, and variance across prompts or seeds. ([abstract](https://arxiv.org/abs/2611.38708))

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

- Current record page: https://arxiv.org/abs/2611.38708
- Versioned PDF: https://arxiv.org/pdf/2611.38708v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38708 (captured bytes SHA-256 `d930135da325f1727b72cd284c0740b3f7731e9d2bc8f28a7820f0190b4394f0`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38708.html` (SHA-256 `a4f30205908851909d63084cdd9dad5a4a14c3e4839eda941d84cd7590113203`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 368

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
