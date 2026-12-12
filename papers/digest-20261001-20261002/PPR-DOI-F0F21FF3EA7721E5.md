---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F0F21FF3EA7721E5
title: "CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization"
authors: ["Morgan Byrd", "Robert Wright", "Sehoon Ha"]
year: 2026
doi: "10.48550/arxiv.2610.00727"
doi_type: arxiv-repository-doi
arxiv: "2610.00727v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.00727"
latest_url: "https://arxiv.org/abs/2610.00727"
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
digest_date: October 2
digest_section: "Robotics and world models"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "37d12223dc0c6a0abc72eab4978195494351bb5ae6c5fe9c4aa67ad7e80d82dc"
datacite_json_sha256: "5af23104ab000718d84f9027351fc67b0f3bd49566ba5e78899e3d6b27e2ecd2"
arxiv_abs_html_sha256: "35319e7ae97c1751a9164ab5f2e82d6c4d8752042682a806bd2699d0ae1abed9"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization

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

- Digest date: October 2; section: Robotics and world models; priority: P1; review depth: targeted full text by digest author
- Digest title: CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization
- Version/evidence cell: v1; targeted full text
- Digest finding: CF-JEPA separates controllable and uncontrollable latents and avoids collapse across its tested distractor settings, but loses nominal performance on some tasks. [CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization](https://arxiv.org/html/2610.00727) Its OGBench Cube control can ignore current pixel observations, motivating an additional perception-dependent ManiSkill task where factorization helps. [CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization](https://arxiv.org/html/2610.00727) The evidence uses simulated tasks, three seeds in the reported distractor comparisons, and a single synthetic distractor family; the model assumes uncontrollable dynamics do not affect controllable dynamics. [CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization](https://arxiv.org/html/2610.00727)
- Digest relevance and boundary: Use factorization as a representation intervention, not proof that a latent labeled controllable identifies all causal task variables. [CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization](https://arxiv.org/html/2610.00727) Test action-dependent nuisance interactions, unseen distractor families, and perception-required controls while keeping training data and total optimization budget fixed. [CF-JEPA: Improving Robustness of JEPA World Models via Controllability Factorization](https://arxiv.org/html/2610.00727)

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

- Current record page: https://arxiv.org/abs/2610.00727
- Versioned PDF: https://arxiv.org/pdf/2610.00727v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `37d12223dc0c6a0abc72eab4978195494351bb5ae6c5fe9c4aa67ad7e80d82dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.00727 (captured bytes SHA-256 `5af23104ab000718d84f9027351fc67b0f3bd49566ba5e78899e3d6b27e2ecd2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 368

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

