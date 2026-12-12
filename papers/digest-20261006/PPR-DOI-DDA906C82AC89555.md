---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DDA906C82AC89555
title: "Capability Provenance in Language Models: A Case Study in Social Reasoning"
authors: ["Glenn Matlin", "Chandreyi Chakraborty", "Saehee Eom", "Mika Okamoto", "Rayan Castilla", "Louis Jaburi", "Alvin Deng", "Taywon Min", "Lucia Quirke", "Stella Biderman", "Mark Riedl"]
year: 2026
doi: "10.48550/arxiv.2606.19625"
doi_type: arxiv-repository-doi
arxiv: "2606.19625v5"
arxiv_version: v5
url: "https://doi.org/10.48550/arxiv.2606.19625"
latest_url: "https://arxiv.org/abs/2606.19625"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: October 6
digest_section: "Data learnability and training value"
digest_listing_type: Revision
digest_version_cell: v5
digest_priority: P2
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2"
datacite_json_sha256: "b069dbf813df6cce0467c14990f79fa2085df07b1c8b3c7f86eaca18a42752d0"
arxiv_abs_html_sha256: "164b6651e1030b1591831a169e5e6e2086338da3a1636cde5a973dcaf9f3a5d4"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Capability Provenance in Language Models: A Case Study in Social Reasoning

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

- Digest date: October 6; section: Data learnability and training value; priority: P2; review depth: abstract level by digest author
- Digest title: Capability Provenance in Language Models: A Case Study in Social Reasoning
- Digest status/evidence cell: Revision; v5; abstract
- Digest finding: TrackStar attribution over an OLMo3-7B/Dolma3 working set is aggregated into 576 topic-format bins because document-level scores are noisy. ([Capability Provenance](https://arxiv.org/abs/2606.19625)) Targeted unlearning of high-attribution topics degrades aligned social-reasoning benchmarks more than within-topic random controls, which the authors describe as partial causal validation. ([Capability Provenance](https://arxiv.org/abs/2606.19625))
- Digest relevance and boundary: Capability support from removal is distinct from the prospective gain of adding the same topic to another checkpoint or mixture. ([Capability Provenance](https://arxiv.org/abs/2606.19625)) Abstract-only: retain the within-topic random control, compare unlearning with actual omission-and-retraining where feasible, and test dose-dependent addition and delayed retention rather than assuming removal and addition are symmetric. ([Capability Provenance](https://arxiv.org/abs/2606.19625))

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

- Current record page: https://arxiv.org/abs/2606.19625
- Versioned PDF: https://arxiv.org/pdf/2606.19625v5
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-00.xml` (SHA-256 `c814975956236a541c2a0433f8ca0c8bc3df96902b57dcb41023fe15a726f8c2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.19625 (captured bytes SHA-256 `b069dbf813df6cce0467c14990f79fa2085df07b1c8b3c7f86eaca18a42752d0`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 109

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

