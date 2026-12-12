---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B05907C3C2A46DAB
title: "Pooling Helps, Learned Weighting Hurts In-Context: Decomposing Group Attention"
authors: ["Michael Fore", "James Mason Inder", "Mrishika Nair", "Praneetha Vaddamanu", "Sharlina Keshava"]
year: 2026
doi: "10.48550/arxiv.2610.01831"
doi_type: arxiv-repository-doi
arxiv: "2610.01831v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.01831"
latest_url: "https://arxiv.org/abs/2610.01831"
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
digest_section: "Mechanistic interpretability"
digest_priority: P2
digest_role: annotated-ledger
review_depth: abstract-level-by-digest-author
digest_sha256: "01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d"
arxiv_api_bytes_sha256: "239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74"
datacite_json_sha256: "41b85a8404b72846ce6e0f45a9c787bac063d8c6c398f878cdfb139ebbd8e2cd"
arxiv_abs_html_sha256: "d87031bbd9a1ad8099df3f2cc52767bfc74601ccf1b347e50069d5e636e1144f"
metadata_verified_on: 2026-10-03
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: user-nominated-all-topics-arxiv-digest-digest-20261001-20261002
digest_source: "[[syntheses/digest-20261001-20261002/SYN-ALL-TOPICS-ARXIV-DIGEST-20261001-20261002|October 1-2 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-digest-20261001-20261002, metadata-only]
---

# Pooling Helps, Learned Weighting Hurts In-Context: Decomposing Group Attention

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

- Digest date: October 2; section: Mechanistic interpretability; priority: P2; review depth: abstract level by digest author
- Digest title: Pooling Helps, Learned Weighting Hurts In-Context: Decomposing Group Attention
- Version/evidence cell: v1; abstract
- Digest finding: Inference-time attention-matrix edits decompose Chronos-2 group attention into value/output pooling and query/key weighting. [arXiv:2610.01831](https://arxiv.org/abs/2610.01831) Uniform pooling is broadly helpful in the tested sensor-network configurations, whereas learned weighting harms many in-context configurations and first-block uniformization improves every tested in-context configuration. [arXiv:2610.01831](https://arxiv.org/abs/2610.01831)
- Digest relevance and boundary: Use pooling-only and learned-weighting ablations as cheap mechanism controls before attributing gains to learned attention selection. The abstract's positive result is bounded to the tested forecasting model and configurations, not a general argument against learned attention. [arXiv:2610.01831](https://arxiv.org/abs/2610.01831)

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

- Current record page: https://arxiv.org/abs/2610.01831
- Versioned PDF: https://arxiv.org/pdf/2610.01831v1
- Official export API batch bytes: `.cache/arxiv-digest-20261001-20261002/arxiv/` (SHA-256 `239b16095fa4a3d6764c67031146e1bad1e58c76b18de4b0a9faa79219f5cb74`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.01831 (captured bytes SHA-256 `41b85a8404b72846ce6e0f45a9c787bac063d8c6c398f878cdfb139ebbd8e2cd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261001-20261002/digest.md` SHA-256 `01c587040cdf589647c94d4c82f6bf58348e386f3400e0ce005d99100d71182d`
- Digest ledger line: 311

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

