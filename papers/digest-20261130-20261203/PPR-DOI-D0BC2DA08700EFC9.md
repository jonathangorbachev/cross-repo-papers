---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D0BC2DA08700EFC9
title: "SwaFlow: A Fully Open Suite for Studying Riemannian Flow Language Models Across Training and Scale"
authors: ["Daisuke Oba", "Sakae Mizuki", "Hiroya Takamura", "Naoaki Okazaki"]
year: 2026
doi: "10.48550/arxiv.2611.38244"
doi_type: arxiv-repository-doi
arxiv: "2611.38244v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38244"
latest_url: "https://arxiv.org/abs/2611.38244"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555"
datacite_json_sha256: "07cc2091fba0d04f9bb64ba1d77c96d2dc5be513ab66d0fdcfc427e197e0a308"
arxiv_abs_html_sha256: "e32e19ac9be47748e15adc2645d2e5ffa3bde5a7efdc5d0ba5481aaec36566a7"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# SwaFlow: A Fully Open Suite for Studying Riemannian Flow Language Models Across Training and Scale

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

- `Digest: November 30–December 3`; ledger line 139; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **SwaFlow: A Fully Open Suite for Studying Riemannian Flow Language Models Across Training and Scale** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): SwaFlow releases hyperspherical flow language models from 150M to 3B parameters trained on 2T tokens of Dolma 3 Mix alongside data-matched autoregressive twins and 386 checkpoints saved every 40B tokens. While standard training leaves clean-context conditioning and multiple-choice accuracy at chance across scale, a short clean-prefix mid-training stage restores conditioning at all sizes and transfers to fine-tuning. ([abstract](https://arxiv.org/abs/2611.38244))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides multi-scale, checkpoint-dense open comparators between Riemannian flow and autoregressive pretraining, identifying a mid-training fix for conditioning failure. Abstract-only: reports no exact loss, perplexity, downstream accuracy figures, or mid-training token budgets. ([abstract](https://arxiv.org/abs/2611.38244))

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

- Current record page: https://arxiv.org/abs/2611.38244
- Versioned PDF: https://arxiv.org/pdf/2611.38244v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-11.xml` (SHA-256 `74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38244 (captured bytes SHA-256 `07cc2091fba0d04f9bb64ba1d77c96d2dc5be513ab66d0fdcfc427e197e0a308`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38244.html` (SHA-256 `e32e19ac9be47748e15adc2645d2e5ffa3bde5a7efdc5d0ba5481aaec36566a7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 139

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
