---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B12C2E095BB92E55
title: "Steering by Influence: Curvature Aware Data Weighting for Activation Steering"
authors: ["James A. E. Dixon", "Stephen J. Roberts", "Francesco Quinzan"]
year: 2026
doi: "10.48550/arxiv.2610.06383"
doi_type: arxiv-repository-doi
arxiv: "2610.06383v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.06383"
latest_url: "https://arxiv.org/abs/2610.06383"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: October 6
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900"
datacite_json_sha256: "c4787a2de3d88cb9dfb73d0859fa5fdaa80019c91579d633b11cfc6798e5eab9"
arxiv_abs_html_sha256: "ad3814cfe05ef272f0ff65b8dfa5925cde0adc9f485138ae38245a044cda34bf"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Steering by Influence: Curvature Aware Data Weighting for Activation Steering

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label.
> The paper text, tables, figures, methods and results have **not** been audited for this note. The digest row is
> user-supplied triage by the digest author, not evidence and not a quotation from the paper. Repository DOI
> establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- Digest date: October 6; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by digest author
- Digest title: Steering by Influence: Curvature Aware Data Weighting for Activation Steering
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: Curvature-aware example weights improve some activation-transport interventions: on Llama toxicity, IF-LinEAS lowers the LLM-judge toxicity rate from 0.101 to 0.052 relative to LinEAS while both retain 0.554 MMLU. [Paper](https://arxiv.org/html/2610.06383v1) The closed-form IF-Act alternative can severely damage capability: on Llama OneSec its concept score is 0.029 versus 0.251 for AcT, with WikiText perplexity about 185,000 versus 38.60. [Paper](https://arxiv.org/html/2610.06383v1)
- Digest relevance and boundary: Treat this as model-relative selection of steering examples, not demonstrated prospective training-data value: its EK-FAC reference uses 100 Wikipedia extracts and its intervention changes activations rather than retraining the backbone. [Paper](https://arxiv.org/html/2610.06383v1) The cheap activation proxy is compared through ranking correlation, not an equal-budget downstream utility contest, and matched-capability comparisons are explicitly future work; include uncurved-gradient, shuffled-weight, and equal-cost controls before attributing value to curvature. [Paper](https://arxiv.org/html/2610.06383v1)

The digest's finding and boundary cells are frozen user-supplied triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2610.06383
- Versioned PDF: https://arxiv.org/pdf/2610.06383v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-05.xml` (SHA-256 `4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.06383 (captured bytes SHA-256 `c4787a2de3d88cb9dfb73d0859fa5fdaa80019c91579d633b11cfc6798e5eab9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 134

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

