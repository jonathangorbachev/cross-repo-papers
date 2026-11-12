---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5A8F8EAD4F9FF9A7
title: "Reconstructing LLM Lineage Trees via Fine-Tuning Path Inference"
authors: ["Sota Ogawa", "Shojiro Yamabe", "Daiki Nishiyama", "Jun Sakuma"]
year: 2026
doi: "10.48550/arxiv.2611.08866"
doi_type: arxiv-repository-doi
arxiv: "2611.08866v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08866"
latest_url: "https://arxiv.org/abs/2611.08866"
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
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "95922c99daa0fb5f929869dab81e70ea6483fe6688fcd7ed570c22dfd0aa93bd"
arxiv_abs_html_sha256: "acecf553df658182c56125d11c9ee5621cade8ca84b357c921838edcfbf9655a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Reconstructing LLM Lineage Trees via Fine-Tuning Path Inference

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

- `Digest: November 9`; ledger line 321; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Reconstructing LLM Lineage Trees via Fine-Tuning Path Inference** · P3
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): TRACE-Edge treats the asymmetric per-task log-likelihood deviation between two models as a trace of fine-tuning history and exactly solves for the maximum spanning directed tree over the resulting edge weights, using only teacher-forced log-likelihoods. On five configurations totalling 25 model trees built from three base models and seven tasks, it reaches a parent-match accuracy of 0.74 when probed with the fine-tuning examples and on average beats an output-similarity baseline. ([abstract](https://arxiv.org/abs/2611.08866))
- `Digest: November 9` relevance and boundary cell (verbatim): Directional provenance from log-likelihood shifts is a cheap attribution signal of the same family 9D would need to audit which data or checkpoint produced a capability. Abstract-only: the abstract reports no held-out-task accuracy beyond same-distribution probes, no comparison to white-box lineage methods and no tree-depth error analysis, so the 0.74 is a bounded estimate. ([abstract](https://arxiv.org/abs/2611.08866))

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

- Current record page: https://arxiv.org/abs/2611.08866
- Versioned PDF: https://arxiv.org/pdf/2611.08866v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08866 (captured bytes SHA-256 `95922c99daa0fb5f929869dab81e70ea6483fe6688fcd7ed570c22dfd0aa93bd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 321

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

