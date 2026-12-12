---
type: paper
provenance: external-literature
paper_id: PPR-DOI-237CE74AF18CCB86
title: "Why and When Do Transformers Fail to Forecast Time Series In-Context?"
authors: ["Yufa Zhou", "Yixiao Wang", "Surbhi Goel", "Anru R. Zhang"]
year: 2025
doi: "10.48550/arxiv.2510.09776"
doi_type: arxiv-repository-doi
arxiv: "2510.09776v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2510.09776"
latest_url: "https://arxiv.org/abs/2510.09776"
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
categories: ["cs.LG", "cs.AI", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-11
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879"
datacite_json_sha256: "bfbf875d072c995f7f6e8669cb594e8825ce53c4026c2698509ff89dd3ff56d3"
arxiv_abs_html_sha256: "387f765dc6121fbb083e0b8df02c59b01a2605a2d9b7182716608e94c314b60d"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Why and When Do Transformers Fail to Forecast Time Series In-Context?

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

- `Digest: December 11`; ledger line 120; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Why and When Do Transformers Fail to Forecast Time Series In-Context?** · P2
- `Digest: December 11` status/evidence cell (verbatim): Revision; v2; abstract; Fri listing
- `Digest: December 11` finding cell (verbatim): Identifies a scale-response mismatch in in-context time series forecasting: doubling past values doubles the optimal forecast but multiplies one linear attention layer's forecast by eight, yielding excess risk of order 1/n for a single layer (context length n) and bounded below by order n^{-(3^L-1)/2} for L layers on Gaussian data, while random scales keep excess risk at a positive fraction of predictable variance. One bounded-parameter softmax layer without positional encoding shares this first-order bound, Chain-of-Thought rollout gains decay exponentially with horizon, and positional encoding, instance normalization, or a token-wise MLP mitigates the gap where attention alone trails linear regression. ([abstract](https://arxiv.org/abs/2510.09776))
- `Digest: December 11` relevance and boundary cell (verbatim): Explains a structural scaling and architectural failure mode of attention-only in-context forecasting relevant to pre-training and model dynamics. Abstract-only: omits synthetic and real-world dataset names, model sizes, parameter counts, and empirical error margins against linear regression. ([abstract](https://arxiv.org/abs/2510.09776))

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

- Current record page: https://arxiv.org/abs/2510.09776
- Versioned PDF: https://arxiv.org/pdf/2510.09776v2
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-00.xml` (SHA-256 `d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2510.09776 (captured bytes SHA-256 `bfbf875d072c995f7f6e8669cb594e8825ce53c4026c2698509ff89dd3ff56d3`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2510.09776.html` (SHA-256 `387f765dc6121fbb083e0b8df02c59b01a2605a2d9b7182716608e94c314b60d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 120

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
