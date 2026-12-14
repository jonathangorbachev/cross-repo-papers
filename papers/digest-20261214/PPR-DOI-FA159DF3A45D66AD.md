---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FA159DF3A45D66AD
title: "Project Ariadne: A Neuro-Symbolic Causal Audit of Reasoning-Trace Faithfulness in LLMs"
authors: ["Sourena Khanzadeh", "Marjan Alirezaie", "Hossein Rahnama"]
year: 2026
doi: "10.48550/arxiv.2601.02314"
doi_type: arxiv-repository-doi
arxiv: "2601.02314v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2601.02314"
latest_url: "https://arxiv.org/abs/2601.02314"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Mechanistic interpretability"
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
datacite_json_sha256: "13dd3130367a7e87248dc2060246fb2b422782333144e5287b63cec8dea39f58"
arxiv_abs_html_sha256: "67c15b727448c6059a8c09abb273c4bf234d1e0a3524648d3c3aa798c2bf0ffd"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Project Ariadne: A Neuro-Symbolic Causal Audit of Reasoning-Trace Faithfulness in LLMs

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

- `Digest: December 14`; ledger line 131; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Project Ariadne: A Neuro-Symbolic Causal Audit of Reasoning-Trace Faithfulness in LLMs** · P1
- `Digest: December 14` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: December 14` finding cell (verbatim): Auditing 17 models on multi-step arithmetic via black-box do-interventions on single trace steps mapped to symbolic program nodes finds that trace-confined errors propagate to the final answer, whereas a misread premise in the final step is fixed by rewriting the step usually without flagging it, with the fix left unwritten only when forced to answer at once. On program traces, models asked to continue an edited program often quietly restore the original answer, showing traces reliably account for answers only when executed by an interpreter rather than continued by the model. ([abstract](https://arxiv.org/abs/2601.02314))
- `Digest: December 14` relevance and boundary cell (verbatim): Relevant to reasoning safety and black-box causal auditing by offering an exact critic-free protocol to distinguish executed reasoning from unfaithful continuation. Abstract-only: omits the 17 model names, sample counts, per-model propagation or rewrite rates, and non-arithmetic task domains. ([abstract](https://arxiv.org/abs/2601.02314))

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

- Current record page: https://arxiv.org/abs/2601.02314
- Versioned PDF: https://arxiv.org/pdf/2601.02314v2
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.02314 (captured bytes SHA-256 `13dd3130367a7e87248dc2060246fb2b422782333144e5287b63cec8dea39f58`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2601.02314.html` (SHA-256 `67c15b727448c6059a8c09abb273c4bf234d1e0a3524648d3c3aa798c2bf0ffd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 131

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
