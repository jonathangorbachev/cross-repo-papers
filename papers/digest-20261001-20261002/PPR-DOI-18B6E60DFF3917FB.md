---
type: paper
provenance: external-literature
paper_id: PPR-DOI-18B6E60DFF3917FB
title: "Routing Probes Can Improve Without New Information: An Exact-Null Audit of Uncertainty Beyond Model Outputs"
authors: ["Wenhao Liang", "Lin Yue", "Wei Emma Zhang", "Mingyu Guo", "Olaf Maennel", "Weitong Chen"]
year: 2026
doi: "10.48550/arxiv.2609.38956"
doi_type: arxiv-repository-doi
arxiv: "2609.38956v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.38956"
latest_url: "https://arxiv.org/abs/2609.38956"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 1
digest_section: "Mechanistic interpretability"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "e2d850530354b050fd4f2e5c8a5d8aaa3035e781e0a96b1855a93b0eef6dc603"
datacite_json_sha256: "44362b95414cca2761bf3dabdd8d14afacc1dc67780715021ec94706db0890ca"
arxiv_abs_html_sha256: "9ff55162d26788769906fffc66a49817fddc1c76125a8fcf119d6cbf8b037801"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Routing Probes Can Improve Without New Information: An Exact-Null Audit of Uncertainty Beyond Model Outputs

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

- Digest date: October 1; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by digest author
- Digest title: Routing Probes Can Improve Without New Information: An Exact-Null Audit of Uncertainty Beyond Model Outputs
- Version/evidence cell: v1; targeted full text
- Digest finding: Under an exact output-conditioned label null, accuracy-selected MLP routing probes report gains despite routing having no incremental label information; changing checkpoint selection to validation log loss removes all 528 raw detections across 1,920 evaluations. [arXiv:2609.38956](https://arxiv.org/html/2609.38956v1) The repaired comparison then detects a roughly 0.005-nat implanted signal in none of 20 replicates in either matched setting, separating false-positive control from sensitivity. [arXiv:2609.38956](https://arxiv.org/html/2609.38956v1)
- Digest relevance and boundary: Adopt exact-null labels, fixed-trajectory checkpoint-selection controls, and implanted-signal power curves when evaluating structural learnability signals against output-only baselines. Real-label conditional evidence depends on an estimated routing law, a sampler-length check fails, and the full cross-seed decision rule has unestablished power, so non-detection is not output sufficiency. [arXiv:2609.38956](https://arxiv.org/html/2609.38956v1)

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

- Current record page: https://arxiv.org/abs/2609.38956
- Versioned PDF: https://arxiv.org/pdf/2609.38956v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `e2d850530354b050fd4f2e5c8a5d8aaa3035e781e0a96b1855a93b0eef6dc603`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.38956 (captured bytes SHA-256 `44362b95414cca2761bf3dabdd8d14afacc1dc67780715021ec94706db0890ca`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 157

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

