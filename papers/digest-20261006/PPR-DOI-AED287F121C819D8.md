---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AED287F121C819D8
title: "A Step Towards Forgetting: Optimiser History and the Loss of Answer Mass"
authors: ["Valeria Ruscio", "Seth Nabarro", "Keiran Thompson"]
year: 2026
doi: "10.48550/arxiv.2610.03940"
doi_type: arxiv-repository-doi
arxiv: "2610.03940v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.03940"
latest_url: "https://arxiv.org/abs/2610.03940"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: October 6
digest_section: "Memory and continual learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2"
arxiv_api_bytes_sha256: "cad05812a6baa344d62e0f94e3fa3a9d19ddf3c7a729a88e96601652bfdf92a4"
datacite_json_sha256: "6daffbd85342dc8f5e6de64ca3a2d47a8b98335d98f753584fd12436f6087da3"
arxiv_abs_html_sha256: "e72811dcf3da85864e86e724e53cde1eea90744c22af8b0f9686b16ebadc018e"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# A Step Towards Forgetting: Optimiser History and the Loss of Answer Mass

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

- Digest date: October 6; section: Memory and continual learning; priority: P1; review depth: abstract level by digest author
- Digest title: A Step Towards Forgetting: Optimiser History and the Loss of Answer Mass
- Digest status/evidence cell: New; v1; abstract
- Digest finding: The paper separates old-answer discrimination from probability mass assigned to the answer set, finding that optimizer history can increase leakage while the current gradient opposes it. [A Step Towards Forgetting](https://arxiv.org/abs/2610.03940) Momentum-reset interventions matched on initial update norm improve final old-task loss in longer Adam continuations, mainly through recovered answer mass. [A Step Towards Forgetting](https://arxiv.org/abs/2610.03940)
- Digest relevance and boundary: A model-relative retention estimate should condition on optimizer state as well as weights, because a nominally protective current gradient need not predict the applied update's effect. [A Step Towards Forgetting](https://arxiv.org/abs/2610.03940) The reported immediate reset effect is state-dependent, so the abstract supports a controlled test rather than a blanket reset-momentum recommendation. [A Step Towards Forgetting](https://arxiv.org/abs/2610.03940)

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

- Current record page: https://arxiv.org/abs/2610.03940
- Versioned PDF: https://arxiv.org/pdf/2610.03940v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-01.xml` (SHA-256 `cad05812a6baa344d62e0f94e3fa3a9d19ddf3c7a729a88e96601652bfdf92a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.03940 (captured bytes SHA-256 `6daffbd85342dc8f5e6de64ca3a2d47a8b98335d98f753584fd12436f6087da3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 188

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

