---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EA6FD87A30059A8B
title: "Multi-agent Scaling Across Disjunctive and Compensatory Tasks"
authors: ["Carolina Fortuna", "Blaz Bertalanic"]
year: 2026
doi: "10.48550/arxiv.2609.31563"
doi_type: arxiv-repository-doi
arxiv: "2609.31563v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.31563"
latest_url: "https://arxiv.org/abs/2609.31563"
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
categories: ["cs.AI", "cs.MA"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "f7b9af871bc943e28941f95b390c85893e8aa686f82f84196577b2cc81845b52"
arxiv_abs_html_sha256: "be8f624cf8e3345a5927d816d8fe37062c6fe607ce011e647d6c6f8c810ca5ab"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Multi-agent Scaling Across Disjunctive and Compensatory Tasks

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. This digest is **first-party**: produced by this vault's own
> literature-window-digests pipeline (screening and annotation drafted by agent readers, parent-verified),
> not supplied by an outside author; its cells remain triage, not evidence. The paper text, tables, figures,
> methods and results have **not** been audited for this note. Repository DOI establishes no journal
> publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment, title or abstract bytes).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Digest-reported triage (NOT verified by this note)

- `Digest: December 14`; ledger line 181; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Multi-agent Scaling Across Disjunctive and Compensatory Tasks** · P1
- `Digest: December 14` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: December 14` finding cell (verbatim): Introduces Steiner's group-task taxonomy to analyze multi-agent LLM scaling across 13 open-weight models and teams of up to 30 agents, modeling conditionally independent agents to derive large-team limits where plurality voting converges to the modal answer and averaging converges to item-level bias. On disjunctive tasks, at-least-one-correct probability grows 5-20 points while direct plurality voting realizes almost none of it (matching the conditional-independence model's prediction within 0.5 points on average) and multi-round revision gains nearly as much from one peer as 29; on Fermi estimation, shared item-level biases account for about 87% of squared error so averaging cuts error by only about 6%, while combining model families helps on Fermi estimation without surpassing the strongest member on disjunctive tasks. ([abstract](https://arxiv.org/abs/2609.31563))
- `Digest: December 14` relevance and boundary cell (verbatim): Directly relevant to post-training inference scaling and broad ML, demonstrating why single-family multi-agent scaling saturates on both disjunctive and compensatory tasks. Abstract-only: omits the 13 model names, specific disjunctive benchmarks, token/compute costs of multi-round revision, and variance across prompts or seeds. ([abstract](https://arxiv.org/abs/2609.31563))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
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

- Current record page: https://arxiv.org/abs/2609.31563
- Versioned PDF: https://arxiv.org/pdf/2609.31563v2
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.31563 (captured bytes SHA-256 `f7b9af871bc943e28941f95b390c85893e8aa686f82f84196577b2cc81845b52`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2609.31563.html` (SHA-256 `be8f624cf8e3345a5927d816d8fe37062c6fe607ce011e647d6c6f8c810ca5ab`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 181

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
