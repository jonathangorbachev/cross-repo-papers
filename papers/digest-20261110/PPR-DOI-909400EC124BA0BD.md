---
type: paper
provenance: external-literature
paper_id: PPR-DOI-909400EC124BA0BD
title: "How Far Does Second-Order Linear Response Predict Quantization Mismatch? Pre-Registered Measurements on Five Language Models"
authors: ["Dezhen Lu", "Zixiang Ni"]
year: 2026
doi: "10.48550/arxiv.2611.12634"
doi_type: arxiv-repository-doi
arxiv: "2611.12634v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12634"
latest_url: "https://arxiv.org/abs/2611.12634"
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
categories: ["cs.CL", "cs.CR", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "91c34498e1bd129777d1552d176f57f7b93503b6b5e9ac67bfec43da99519a58"
arxiv_abs_html_sha256: "86106676300cd787800080d70738fff1f4e4b687a3a36582036c722b3d040ef4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# How Far Does Second-Order Linear Response Predict Quantization Mismatch? Pre-Registered Measurements on Five Language Models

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

- `Digest: November 10`; ledger line 316; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **How Far Does Second-Order Linear Response Predict Quantization Mismatch? Pre-Registered Measurements on Five Language Models** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper tests whether a second-order screen, half the perturbation transpose times the Fisher information times the perturbation, predicts the KL divergence a quantized model actually incurs, across channel-wise int8, per-tensor fp8 and group-wise int4 on five language models. It reports that relative predictions hold across a 16-fold range of perturbation scales and group sizes while absolute predictions are heavy-tailed, that a trimmed average brings 10 of 12 cells on Qwen3-4B and OLMo-2 within 15% of measured KL, and that bf16 per-sequence gradients can cause fourfold prediction errors that fp32 removes. ([abstract](https://arxiv.org/abs/2611.12634))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the screen is validated on quantized-model KL, not on training-time influence or data value, so any analogy to 9D's Hessian-based estimators is structural rather than demonstrated. The decision-relevant lesson is the numerical floor, where changes in reduction order introduce a floor of 0.17-0.22 nats per sequence below which a second-order prediction cannot be trusted. ([abstract](https://arxiv.org/abs/2611.12634))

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

- Current record page: https://arxiv.org/abs/2611.12634
- Versioned PDF: https://arxiv.org/pdf/2611.12634v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12634 (captured bytes SHA-256 `91c34498e1bd129777d1552d176f57f7b93503b6b5e9ac67bfec43da99519a58`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 316

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

