---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C21E4DA7FFA56440
title: "Learning without Overwriting: A Theory of Self-Distillation and Supervised Fine-Tuning in Continual Reasoning"
authors: ["Shinichi Uemura", "Taiji Suzuki"]
year: 2026
doi: "10.48550/arxiv.2610.05200"
doi_type: arxiv-repository-doi
arxiv: "2610.05200v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.05200"
latest_url: "https://arxiv.org/abs/2610.05200"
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
digest_date: October 6
digest_section: "Data learnability and training value"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "d632646748b3f0ce2f664038e43be25b03620e796251a8b67516d5ccc0e65078"
datacite_json_sha256: "ddcf3e5ee2fa23872500352743f37d3b9eaaa5a9fc3b3663661a204a9f903058"
arxiv_abs_html_sha256: "fe3e1501b86910e77adfefde065f6d1effed9c1fb5988a1138888bdb4906ee7c"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# Learning without Overwriting: A Theory of Self-Distillation and Supervised Fine-Tuning in Continual Reasoning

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
- Digest title: Learning without Overwriting: A Theory of Self-Distillation and Supervised Fine-Tuning in Continual Reasoning
- Digest status/evidence cell: New; v1; abstract
- Digest finding: In a directed-acyclic-graph reasoning model, correct-output hints induce sparse self-distillation updates that can preserve prior reasoning, whereas SFT can overwrite it through denser path updates. ([Continual-reasoning theory](https://arxiv.org/abs/2610.05200)) The analysis also assigns pretraining diversity a role in reaching correct outputs from intermediate states. ([Continual-reasoning theory](https://arxiv.org/abs/2610.05200))
- Digest relevance and boundary: This is a mechanism hypothesis under a formal reasoning model, not an unconditional guarantee that practical on-policy self-distillation avoids forgetting. ([Continual-reasoning theory](https://arxiv.org/abs/2610.05200)) Abstract-only: compare the predicted update locality and retention directly against donor-grafting and SFT under the same task sequence rather than resolving empirical method choice from the theorem alone. ([Continual-reasoning theory](https://arxiv.org/abs/2610.05200))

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

- Current record page: https://arxiv.org/abs/2610.05200
- Versioned PDF: https://arxiv.org/pdf/2610.05200v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-03.xml` (SHA-256 `d632646748b3f0ce2f664038e43be25b03620e796251a8b67516d5ccc0e65078`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.05200 (captured bytes SHA-256 `ddcf3e5ee2fa23872500352743f37d3b9eaaa5a9fc3b3663661a204a9f903058`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 117

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

