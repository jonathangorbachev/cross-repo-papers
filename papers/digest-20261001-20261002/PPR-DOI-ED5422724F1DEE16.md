---
type: paper
provenance: external-literature
paper_id: PPR-DOI-ED5422724F1DEE16
title: "Forking: Sudden Overfitting Under Replay"
authors: ["Shanbin Yu", "Shaoyang Guo", "Haoran Zhao", "Danni Yu", "Ziming Liu"]
year: 2026
doi: "10.48550/arxiv.2610.00394"
doi_type: arxiv-repository-doi
arxiv: "2610.00394v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.00394"
latest_url: "https://arxiv.org/abs/2610.00394"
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
digest_date: October 2
digest_section: "Memory and continual learning"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "569175d601c0582a7f1682a06296a0381bc2dfc280737b5f44b63be727ba9230"
datacite_json_sha256: "1e602e48a3d101411f9ffea94e7c1d40f20a6126092639819113ef55fc9c08e5"
arxiv_abs_html_sha256: "f19c3d3cb93271ba20acc264c77cdd2023e64f70e75f2abcdd4852018fdcc02d"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Forking: Sudden Overfitting Under Replay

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

- Digest date: October 2; section: Memory and continual learning; priority: P2; review depth: abstract level by digest author
- Digest title: Forking: Sudden Overfitting Under Replay
- Version/evidence cell: v1; abstract
- Digest finding: Forking identifies sharp train-validation divergence at replay epoch boundaries in models with an over-encoding n-gram memory branch, reproduced in NanoGPT and an Engram-style model. ([arXiv abstract](https://arxiv.org/abs/2610.00394)) The abstract attributes the gap to repeated sharpening of observed continuations and suppression of unseen ones, strongest for low-frequency contexts and attenuated by larger training budgets or crowded tables. ([arXiv abstract](https://arxiv.org/abs/2610.00394))
- Digest relevance and boundary: Important negative evidence for assuming more replay or stronger memorization automatically improves retained usefulness. ([arXiv abstract](https://arxiv.org/abs/2610.00394)) Add epoch-boundary, rare-context and unseen-continuation measurements when varying replay dose, and keep architecture and optimization budgets fixed. ([arXiv abstract](https://arxiv.org/abs/2610.00394))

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

- Current record page: https://arxiv.org/abs/2610.00394
- Versioned PDF: https://arxiv.org/pdf/2610.00394v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `569175d601c0582a7f1682a06296a0381bc2dfc280737b5f44b63be727ba9230`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.00394 (captured bytes SHA-256 `1e602e48a3d101411f9ffea94e7c1d40f20a6126092639819113ef55fc9c08e5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 353

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

