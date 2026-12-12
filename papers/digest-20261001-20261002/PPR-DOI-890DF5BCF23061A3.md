---
type: paper
provenance: external-literature
paper_id: PPR-DOI-890DF5BCF23061A3
title: "Feature Selective Model Collapse in Diffusion Models: Total Replacement versus Fixed-Budget Training"
authors: ["Hanna Malet", "Gabriel Turinici"]
year: 2026
doi: "10.48550/arxiv.2610.01318"
doi_type: arxiv-repository-doi
arxiv: "2610.01318v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.01318"
latest_url: "https://arxiv.org/abs/2610.01318"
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
categories: ["cs.LG", "cs.AI", "math.ST"]
primary_category: "cs.LG"
digest_date: October 2
digest_section: "Data learnability and training value"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "a77fb42ff62fa4d1942ccedb12d21c096a42d6a179a7041f648cde688fec3987"
datacite_json_sha256: "c909d409cc7f30723ccb670f33020a9e9c0ade6fc3d288ba220c7c0a296976c7"
arxiv_abs_html_sha256: "6254b110261547866533d2edbffa2b4e7d41a05572ddc3cd3754deb61c7e32e6"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Feature Selective Model Collapse in Diffusion Models: Total Replacement versus Fixed-Budget Training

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

- Digest date: October 2; section: Data learnability and training value; priority: P2; review depth: abstract level by digest author
- Digest title: Feature Selective Model Collapse in Diffusion Models: Total Replacement versus Fixed-Budget Training
- Version/evidence cell: v1; abstract
- Digest finding: Diffusion models trained on fixed-size samples from an accumulating real-plus-synthetic pool can lose some features while preserving others [arXiv abstract](https://arxiv.org/abs/2610.01318). A linear-response stochastic-recursion model distinguishes this partial degradation from rapid degradation under total replacement [arXiv abstract](https://arxiv.org/abs/2610.01318).
- Digest relevance and boundary: Retention horizon, sampling budget and real-data fraction belong in the valuation estimand [arXiv abstract](https://arxiv.org/abs/2610.01318). Preserving the original data in storage does not alone describe the actual training exposure, and the reported diffusion settings should not be generalized unqualifiedly to LLMs [arXiv abstract](https://arxiv.org/abs/2610.01318).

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

- Current record page: https://arxiv.org/abs/2610.01318
- Versioned PDF: https://arxiv.org/pdf/2610.01318v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `a77fb42ff62fa4d1942ccedb12d21c096a42d6a179a7041f648cde688fec3987`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.01318 (captured bytes SHA-256 `c909d409cc7f30723ccb670f33020a9e9c0ade6fc3d288ba220c7c0a296976c7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 284

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

