---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FDC238FFDF746FC3
title: "Which Computations Drive Visual-to-Text Transfer? A Causal Ledger for Vision-Language Models"
authors: ["Zuming Mei", "Ruixin Liu", "Daliang Xu", "Qi Geng", "Xin Li", "Xuanzhe Liu"]
year: 2026
doi: "10.48550/arxiv.2611.38851"
doi_type: arxiv-repository-doi
arxiv: "2611.38851v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38851"
latest_url: "https://arxiv.org/abs/2611.38851"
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
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b"
datacite_json_sha256: "43f5f99b2adb639a7fd5b11bb487ffccc8b9a861ee368ffc3b48554dece373c7"
arxiv_abs_html_sha256: "a5ea207aa9983a918e51c2c5a609a417813f1afb9e4a20c4b3c78472d11c086e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Which Computations Drive Visual-to-Text Transfer? A Causal Ledger for Vision-Language Models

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

- `Digest: November 30–December 3`; ledger line 316; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Which Computations Drive Visual-to-Text Transfer? A Causal Ledger for Vision-Language Models** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Introducing reciprocal nested interventions that replace visual rows at successive decoder boundaries while retaining text states, the authors construct an additive layerwise ledger showing that two writer blocks carry 83% and 71% of the total visual effect in Qwen3.5-0.8B and Qwen3.5-4B, and three carry 72% in LLaVA-1.5-7B. While causal closure predicts visual-token eviction for short answers and writer share guides BF16 K/V protection under quantization, evicting visual rows at closure costs 18 pp on MMStar mathematics during generation because late blocks still read them, whereas freezing the rows recovers most of that loss. ([abstract](https://arxiv.org/abs/2611.38851))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): High-precision mechanistic interpretability ledger for VLMs with direct architectural payoffs for KV quantization and distinguishing compute-stopping from token eviction during generation. Abstract-only: omits short-answer dataset names, exact post-freezing MMStar recovery figures, quantization bit-widths, and full layer-depth profiles. ([abstract](https://arxiv.org/abs/2611.38851))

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

- Current record page: https://arxiv.org/abs/2611.38851
- Versioned PDF: https://arxiv.org/pdf/2611.38851v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-12.xml` (SHA-256 `58574fb130ca17e8560f3b6eaff47672acd92ea07d090e452e16fb39a65ef41b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38851 (captured bytes SHA-256 `43f5f99b2adb639a7fd5b11bb487ffccc8b9a861ee368ffc3b48554dece373c7`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38851.html` (SHA-256 `a5ea207aa9983a918e51c2c5a609a417813f1afb9e4a20c4b3c78472d11c086e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 316

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
