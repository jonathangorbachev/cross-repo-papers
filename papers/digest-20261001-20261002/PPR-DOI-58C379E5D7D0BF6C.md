---
type: paper
provenance: external-literature
paper_id: PPR-DOI-58C379E5D7D0BF6C
title: "False Floors: LLM Safety Routing Evaluations Break Under Distribution Shift"
authors: ["Amit Singh Bhatti", "Vishal Vaddina"]
year: 2026
doi: "10.48550/arxiv.2610.01535"
doi_type: arxiv-repository-doi
arxiv: "2610.01535v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.01535"
latest_url: "https://arxiv.org/abs/2610.01535"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: October 2
digest_section: "AI safety and alignment"
digest_priority: P1
digest_role: annotated-ledger
review_depth: targeted-full-text-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74"
datacite_json_sha256: "0d7efdb81dc595e2df9d54f4a465b3c146b7a1727ec6efe6f6915fd28f40692d"
arxiv_abs_html_sha256: "95f4d81332b4eb11ff5a3830ddff5692baba242a657b92e60117c9e31d041f9b"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# False Floors: LLM Safety Routing Evaluations Break Under Distribution Shift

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

- Digest date: October 2; section: AI safety and alignment; priority: P1; review depth: targeted full text by digest author
- Digest title: False Floors: LLM Safety Routing Evaluations Break Under Distribution Shift
- Version/evidence cell: v1; targeted full text
- Digest finding: False Floors shows that choosing the best single-model safety comparator using evaluation labels creates misleading routing comparisons under distribution shift. [arXiv full text](https://arxiv.org/html/2610.01535v1) Its recognition attack is held-out template selection, but controller effects are offline counterfactuals assuming a pre-action flag, and zero-success policy settings lack a mechanically enforcing harness. [arXiv full text](https://arxiv.org/html/2610.01535v1)
- Digest relevance and boundary: Choose routing baselines on training folds and evaluate harm after an attacker adapts, not just recognition or aggregate AUC. The paper does not demonstrate a live controller defeat or verified execution gate; its policy-setting zeros are compatible with model-level refusal. [arXiv full text](https://arxiv.org/html/2610.01535v1)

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

- Current record page: https://arxiv.org/abs/2610.01535
- Versioned PDF: https://arxiv.org/pdf/2610.01535v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.01535 (captured bytes SHA-256 `0d7efdb81dc595e2df9d54f4a465b3c146b7a1727ec6efe6f6915fd28f40692d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 323

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

