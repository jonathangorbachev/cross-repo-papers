---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3B0B42AC4DA3462E
title: "Attenuated in-context identification in time-series foundation models: diagnosis under counterfactual inputs and repair by synthetic forced-system fine-tuning"
authors: ["Hong-In Won"]
year: 2026
doi: "10.48550/arxiv.2610.08118"
doi_type: arxiv-repository-doi
arxiv: "2610.08118v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08118"
latest_url: "https://arxiv.org/abs/2610.08118"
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
categories: ["cs.LG", "eess.SY"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b"
datacite_json_sha256: "92ede423d51d720aeadaf87729e1120c3eb9ca08903240888326f6432a6d4677"
arxiv_abs_html_sha256: "1410b1631c6a278e05e88837ea270cd01841a7578e22c4592c5dae9b2ae79f32"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Attenuated in-context identification in time-series foundation models: diagnosis under counterfactual inputs and repair by synthetic forced-system fine-tuning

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

- `Digest: October 7`; ledger line 395; section: Persistent memory, embodied intelligence, and benchmarks; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **Attenuated in-context identification in time-series foundation models: diagnosis under counterfactual inputs and repair by synthetic forced-system fine-tuning** · P3
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Tests covariate-aware time-series foundation models against exact counterfactuals on forced engineering systems, finding the default covariate interfaces of TimesFM-2.5 and TabPFN-TS are memoryless (the predicted effect of an input change is a same-time function of that change, R^2 = 1.000 for TimesFM-2.5) and that Chronos-2 identifies dynamics in context but attenuates them - predicted effect 0.33-0.80 of the true effect, wrong-shaped impulse response, and error 0.57 on a one-degree-of-freedom oscillator at 8,192 context samples where ARX fitted to 256 samples reaches 0.02. A 26-minute fine-tune on synthetic forced systems restores response magnitude (sensitivity 0.83-0.96), though the authors report classical identification remains clearly better on three of four measured plants and the fine-tuned model loses part of its univariate forecasting skill. ([abstract](https://arxiv.org/abs/2610.08118))
- `Digest: October 7` relevance and boundary cell (verbatim): Bears on 9D questions about whether readout from context recovers structured dynamics (what-if covariates versus dynamic state) and on paired-counterfactual diagnostics as a probing design for foundation models. Abstract-only: dataset and plant details are absent, and what-if error is not tied to any closed-loop control endpoint, so operational impact is unestablished. ([abstract](https://arxiv.org/abs/2610.08118))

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

- Current record page: https://arxiv.org/abs/2610.08118
- Versioned PDF: https://arxiv.org/pdf/2610.08118v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-07.xml` (SHA-256 `ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08118 (captured bytes SHA-256 `92ede423d51d720aeadaf87729e1120c3eb9ca08903240888326f6432a6d4677`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 395

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

