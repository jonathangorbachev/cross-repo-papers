---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A19C3A28015B9E4A
title: "Tracing LLM Bias across Training: an Empirical Study on Bias Emergence, Training Configurations, and Mechanisms"
authors: ["Omar Yahia", "Xuran Zhou", "Aaryan Gupta", "Julian McAuley", "Xin Xu"]
year: 2026
doi: "10.48550/arxiv.2611.41054"
doi_type: arxiv-repository-doi
arxiv: "2611.41054v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.41054"
latest_url: "https://arxiv.org/abs/2611.41054"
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
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8"
datacite_json_sha256: "643a68f9d63b082983d149c0960cd1507ad7189469953c023da7de0e3b0b1699"
arxiv_abs_html_sha256: "99baa2c8148961df1e88d8f93f518a408a17305affa75333f45c419605090184"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Tracing LLM Bias across Training: an Empirical Study on Bias Emergence, Training Configurations, and Mechanisms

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

- `Digest: November 30–December 3`; ledger line 112; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Tracing LLM Bias across Training: an Empirical Study on Bias Emergence, Training Configurations, and Mechanisms** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Studying social bias across pre-training, mid-training, and post-training over 780 model checkpoints—spanning 10 random training seeds, 25 pre-training data recipes, multiple model families, and cross-model activation patching—the authors find that biases emerge very early in pre-training and remain largely stable through mid- and post-training. Post-training mostly preserves pre-trained causal contribution patterns behind bias while producing only small, bias-type- and model-dependent shifts in stereotypical preferences. ([abstract](https://arxiv.org/abs/2611.41054))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): High-signal empirical evidence for pre/mid/post-training, safety, and mechanistic interpretability that surface alignment rarely rewrites underlying pre-trained bias circuits. Abstract-only: omits model family names, parameter scales, bias benchmarks, data recipe details, and quantitative bias or patching effect sizes. ([abstract](https://arxiv.org/abs/2611.41054))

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

- Current record page: https://arxiv.org/abs/2611.41054
- Versioned PDF: https://arxiv.org/pdf/2611.41054v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-15.xml` (SHA-256 `e7276a82f0103653aa35f2b19c10664239947f90c6f47b693ff0f79467e0f4f8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.41054 (captured bytes SHA-256 `643a68f9d63b082983d149c0960cd1507ad7189469953c023da7de0e3b0b1699`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.41054.html` (SHA-256 `99baa2c8148961df1e88d8f93f518a408a17305affa75333f45c419605090184`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 112

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
