---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5C48AC95CB71ABF1
title: "Same Answer, Different Future: Dissociating Belief Content and Evidence Weight in Language Models"
authors: ["Weihan Li", "Junhao Wu", "Xinlei Chen", "Tianshi Zheng"]
year: 2026
doi: "10.48550/arxiv.2611.07913"
doi_type: arxiv-repository-doi
arxiv: "2611.07913v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.07913"
latest_url: "https://arxiv.org/abs/2611.07913"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8"
datacite_json_sha256: "5fc649828c54595adcf3cf600ece0124f0a116daec5030b7ceb2578cd1512639"
arxiv_abs_html_sha256: "1cc0e112fcfcc9f30dd4118f77b25d3d36af3956698d4a61201788a3aa027120"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Same Answer, Different Future: Dissociating Belief Content and Evidence Weight in Language Models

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

- `Digest: December 7`; ledger line 207; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Same Answer, Different Future: Dissociating Belief Content and Evidence Weight in Language Models** · P1
- `Digest: December 7` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing; prior digest
- `Digest: December 7` finding cell (verbatim): Separates belief content from evidence weight on a coin-flip task with an exact Bayesian reference across six open-weight models (8 to 32B), showing that observation records and count summaries producing the same initial answer diverge after new observations in five of six models, with 8 to 12B models weakly tracking summary counts and 27 to 32B models over-weighting them. Three mechanistic tests indicate models reconstruct weight by re-reading context rather than storing a running count: sixteen observations erase steered answers in both 8B models, masking early record positions removes both content and weight, and writing counts via reasoning makes 64 observations worth 58 to 67 in either form. ([abstract](https://arxiv.org/abs/2611.07913))
- `Digest: December 7` relevance and boundary cell (verbatim): Important for mechanistic interpretability and belief-steering evaluation, demonstrating that matching a model's single-turn answer does not ensure matched belief firmness under new evidence. Abstract-only: omits specific model names, prompt templates, sample sizes, and quantitative divergence metrics across the five diverging models. ([abstract](https://arxiv.org/abs/2611.07913))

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

- Current record page: https://arxiv.org/abs/2611.07913
- Versioned PDF: https://arxiv.org/pdf/2611.07913v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-01.xml` (SHA-256 `add37e2b04d6d5ccc0bd5033cd4920635c5ea637187924c2798bf838a99f29c8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.07913 (captured bytes SHA-256 `5fc649828c54595adcf3cf600ece0124f0a116daec5030b7ceb2578cd1512639`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2611.07913.html` (SHA-256 `1cc0e112fcfcc9f30dd4118f77b25d3d36af3956698d4a61201788a3aa027120`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 207

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
