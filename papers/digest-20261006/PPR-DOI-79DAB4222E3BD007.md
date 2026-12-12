---
type: paper
provenance: external-literature
paper_id: PPR-DOI-79DAB4222E3BD007
title: "ScopeSAE: Model-Scope Feature Discovery with Interpretable Layer Selection"
authors: ["Qingwen Zeng", "Zehao Fu", "Shuyu Meng", "Linghan Huang", "Jiayi Zhang", "Chenglin Wu", "Ling Chen", "Huaming Chen"]
year: 2026
doi: "10.48550/arxiv.2610.04905"
doi_type: arxiv-repository-doi
arxiv: "2610.04905v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.04905"
latest_url: "https://arxiv.org/abs/2610.04905"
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
categories: ["cs.LG", "cs.AI"]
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
arxiv_api_bytes_sha256: "d632646748b3f0ce2f664038e43be25b03620e796251a8b67516d5ccc0e65078"
datacite_json_sha256: "5c7d81b43a3a5a943f7cee6d81ea751afce49212e1e91a0848c54a6ef1995a64"
arxiv_abs_html_sha256: "98f14d95734a8e79857a092d6479e71f3e720a3f8d92227ef946080e7a14ae7d"
metadata_verified_on: 2026-10-07
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261006
digest_source: "[[syntheses/digest-20261006/SYN-ALL-TOPICS-ARXIV-DIGEST-20261006|October 6 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261006, metadata-only]
---

# ScopeSAE: Model-Scope Feature Discovery with Interpretable Layer Selection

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
- Digest title: ScopeSAE: Model-Scope Feature Discovery with Interpretable Layer Selection
- Digest status/evidence cell: New; v1; targeted full text
- Digest finding: ScopeSAE chooses token-specific layers by prediction attribution and reports negative reconstruction delta cross-entropy, including a predicted-token control retrained over three seeds with delta CE -0.206 versus -0.197 for next-token selection. [Paper](https://arxiv.org/html/2610.04905v1) The improvement concentrates on tokens the base model already predicts correctly; predicted-token selection worsens CE by +0.167 on incorrect tokens, while reconstruction KL and MSE exceed TopK. [Paper](https://arxiv.org/html/2610.04905v1)
- Digest relevance and boundary: This is useful evidence for a prediction-aligned intervention, but better next-token loss is not equivalent to faithfully preserving the original computation or acquiring missing knowledge. [Paper](https://arxiv.org/html/2610.04905v1) Account for the backward pass and 7.91-hour 100M-token A800 training run, and treat 50-prompt-per-feature GPT-4o steering judgments as a limited downstream check rather than a comprehensive safety or semantic audit. [Paper](https://arxiv.org/html/2610.04905v1)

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

- Current record page: https://arxiv.org/abs/2610.04905
- Versioned PDF: https://arxiv.org/pdf/2610.04905v1
- Official export API batch bytes: `.cache/arxiv-digest-20261006/arxiv/batch-03.xml` (SHA-256 `d632646748b3f0ce2f664038e43be25b03620e796251a8b67516d5ccc0e65078`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.04905 (captured bytes SHA-256 `5c7d81b43a3a5a943f7cee6d81ea751afce49212e1e91a0848c54a6ef1995a64`)
- Frozen digest artifact: `attachments/arxiv-digest-20261006/digest.md` SHA-256 `0969b70ddcebb35a3b728993506f498074daf651ade313915d5fa51b6887cde2`
- Digest ledger line: 131

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

