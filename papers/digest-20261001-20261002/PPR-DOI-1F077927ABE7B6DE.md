---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1F077927ABE7B6DE
title: "How Much Is an AI Token Worth? Scaling Laws for Wild AI-Generated Web Text"
authors: ["Jenna Russell", "Ben Glickenhaus", "Katherine Thai", "John Wieting", "Mohit Iyyer", "Max Spero", "Bradley Emi"]
year: 2026
doi: "10.48550/arxiv.2609.40295"
doi_type: arxiv-repository-doi
arxiv: "2609.40295v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2609.40295"
latest_url: "https://arxiv.org/abs/2609.40295"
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
digest_date: October 1
digest_section: "Data learnability and training value"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "0983d9456c134e1dd912f030c67d2b408d0582e44dbd7df627a5c02819436ff0"
datacite_json_sha256: "7e9e2bebd3370019fe8f1ea66eb59f0839e970c341a4fa719b16a06221275d7f"
arxiv_abs_html_sha256: "9bb0b74ad62859d242119d1259b6053f61ff5e5b86a944594a4e8e48a4066cdf"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# How Much Is an AI Token Worth? Scaling Laws for Wild AI-Generated Web Text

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

- Digest date: October 1; section: Data learnability and training value; priority: P1; review depth: targeted full text by digest author
- Digest title: How Much Is an AI Token Worth? Scaling Laws for Wild AI-Generated Web Text
- Version/evidence cell: v1; targeted full text
- Digest finding: Across 800 models of 19.9M to 973M parameters, adding wild AI web text can improve human-text loss at low human-data budgets and worsen it at larger budgets [arXiv full text](https://arxiv.org/html/2609.40295v1). The benefit-plus-harm scaling law is fit through 268M and tested through 973M, while mixed validation often conceals harm on human-labeled text [arXiv full text](https://arxiv.org/html/2609.40295v1).
- Digest relevance and boundary: This is a concrete example of signed value changing with dose and target distribution, not a universal prohibition on synthetic data [arXiv full text](https://arxiv.org/html/2609.40295v1). The study is English-web pretraining with detector-derived provenance and next-token-loss endpoints, so curated synthetic instruction data and downstream task superiority remain separate questions [arXiv full text](https://arxiv.org/html/2609.40295v1).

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

- Current record page: https://arxiv.org/abs/2609.40295
- Versioned PDF: https://arxiv.org/pdf/2609.40295v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `0983d9456c134e1dd912f030c67d2b408d0582e44dbd7df627a5c02819436ff0`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.40295 (captured bytes SHA-256 `7e9e2bebd3370019fe8f1ea66eb59f0839e970c341a4fa719b16a06221275d7f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 136

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

