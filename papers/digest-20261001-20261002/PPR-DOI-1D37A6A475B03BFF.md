---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1D37A6A475B03BFF
title: "Training-Aware Target Coverage for Synthetic Data Selection"
authors: ["Yang Ba", "Michelle V. Mancenido", "Rong Pan"]
year: 2026
doi: "10.48550/arxiv.2610.00814"
doi_type: arxiv-repository-doi
arxiv: "2610.00814v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.00814"
latest_url: "https://arxiv.org/abs/2610.00814"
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
digest_date: October 2
digest_section: "Data learnability and training value"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "a77fb42ff62fa4d1942ccedb12d21c096a42d6a179a7041f648cde688fec3987"
datacite_json_sha256: "bb1e79d1b4ce29c67e5ec75cd23267f7982f2bf586ff8a4e5e384a699585a9e4"
arxiv_abs_html_sha256: "c1343e22c7d205c2f61c604bfaf2482aed39ca250f61f8133b2a033a5d15975e"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Training-Aware Target Coverage for Synthetic Data Selection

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

- Digest date: October 2; section: Data learnability and training value; priority: P1; review depth: targeted full text by digest author
- Digest title: Training-Aware Target Coverage for Synthetic Data Selection
- Version/evidence cell: v1; targeted full text
- Digest finding: TATC combines a local optimizer-state-aware training-effect shortlist with sequential target-direction coverage [arXiv full text](https://arxiv.org/html/2610.00814v1). At budget 128 it reports 87.34% GSM8K exact match versus 86.07% for OptimSyn and 85.19% for coverage alone, but the larger-budget comparison with OptimSyn is effectively tied within run variation [arXiv full text](https://arxiv.org/html/2610.00814v1).
- Digest relevance and boundary: This is a close comparator for signed, set-dependent data value, using a labeled target probe and saved AdamW state rather than purely intrinsic geometry [arXiv full text](https://arxiv.org/html/2610.00814v1). The LLM evidence uses one backbone and task with three training repetitions, and different generation allowances make absolute scores across its two result panels non-comparable [arXiv full text](https://arxiv.org/html/2610.00814v1).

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

- Current record page: https://arxiv.org/abs/2610.00814
- Versioned PDF: https://arxiv.org/pdf/2610.00814v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `a77fb42ff62fa4d1942ccedb12d21c096a42d6a179a7041f648cde688fec3987`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.00814 (captured bytes SHA-256 `bb1e79d1b4ce29c67e5ec75cd23267f7982f2bf586ff8a4e5e384a699585a9e4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 274

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

