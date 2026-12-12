---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7AA1FE1721C454EA
title: "How (and How Not) to Use Data Augmentation in VLA Post-Training"
authors: ["Bram Grooten", "Joaquin Vanschoren"]
year: 2026
doi: "10.48550/arxiv.2610.05994"
doi_type: arxiv-repository-doi
arxiv: "2610.05994v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.05994"
latest_url: "https://arxiv.org/abs/2610.05994"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 6
digest_section: "Data learnability and training value"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900"
datacite_json_sha256: "042da6f475c2e821d9ff46acfe6093c02757c450f33258684c3cf1ec7b8fab4c"
arxiv_abs_html_sha256: "81ba6b0dee6508979e830204fa8732a96b3728ef9aae1eb98fcc03eb02922d1f"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# How (and How Not) to Use Data Augmentation in VLA Post-Training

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
- Digest title: How (and How Not) to Use Data Augmentation in VLA Post-Training
- Digest status/evidence cell: New; v1; abstract
- Digest finding: Critic-only image augmentation improves reported LIBERO-Plus out-of-distribution success by 7.8 and 10.0 points for pi-0.5 and GR00T N1.5. ([VLA augmentation](https://arxiv.org/abs/2610.05994)) Augmenting the actor instead collapses training in the reported study. ([VLA augmentation](https://arxiv.org/abs/2610.05994))
- Digest relevance and boundary: The same transformed data can help or harm depending on which learning component consumes it, a concrete limit to assigning unconditional value to augmentations. ([VLA augmentation](https://arxiv.org/abs/2610.05994)) Abstract-only: cross actor/critic placement with augmentation strength, checkpoint, and optimizer, and verify whether gains persist beyond the evaluated visual shifts. ([VLA augmentation](https://arxiv.org/abs/2610.05994))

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

- Current record page: https://arxiv.org/abs/2610.05994
- Versioned PDF: https://arxiv.org/pdf/2610.05994v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-05.xml` (SHA-256 `4e1dae2265b5044fd2c00bb0c98357fdda84cc72af98909dc4a42ae5f2af1900`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.05994 (captured bytes SHA-256 `042da6f475c2e821d9ff46acfe6093c02757c450f33258684c3cf1ec7b8fab4c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 121

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

