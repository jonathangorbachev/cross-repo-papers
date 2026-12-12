---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0395F68CBDF4DD9D
title: "Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling"
authors: ["Stella Biderman", "Hailey Schoelkopf", "Quentin Anthony", "Herbie Bradley", "Kyle O'Brien", "Eric Hallahan", "Mohammad Aflah Khan", "Shivanshu Purohit", "USVSN Sai Prashanth", "Edward Raff", "Aviya Skowron", "Lintang Sutawika", "Oskar van der Wal"]
year: 2023
doi: "10.48550/arxiv.2304.01373"
doi_type: arxiv-repository-doi
arxiv: "2304.01373v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2304.01373"
latest_url: "https://arxiv.org/abs/2304.01373"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
crossref_key: "2304.01373"
crossref_found_in: ["external:web"]
crossref_role: agent-triage-not-evidence
crossref_papers_json_sha256: "48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7"
crossref_subset_sha256: "cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d"
arxiv_api_bytes_sha256: "798a3405360f617ad4413d45544cdefdb1049086fedf8e1a2aee3bc57b9a4bea"
datacite_json_sha256: "83c07dc86b88c8cdaaa09f9e1ff76e239d5f9e06b6e9e7742ce1a350c864e9bd"
arxiv_abs_html_sha256: "a4ed5e7d70ff9ae90237a5421aabea072396346e2f70406e23257078d28eddf1"
metadata_verified_on: 2026-10-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-crossref-small-to-large-20261015
crossref_source: "[[syntheses/crossref-small-to-large-20261015/SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-to-large crossref synthesis, 2026-10-15]]"
tags: [paper, external-literature, crossref-small-to-large-20261015, metadata-only]
---

# Pythia: A Suite for Analyzing Large Language Models Across Training and Scaling

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. The nominating cross-reference is **first-party**: a 2026-10-15 research-crossref
> run (agent readers screened a web search and checked each identity against the arXiv API; host-validated), not
> an outside author's list; its fields remain triage, not evidence. The paper text, tables, figures, methods and
> results have **not** been audited for this note. Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment or live abstract page).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.

## Crossref triage (NOT verified by this note)

- `Crossref: small-to-large 2026-10-15`; papers.json entry 281; out_external.json entry 209; found in: external:web; crossref identity check by the agent reader: arXiv API abstract
- `Crossref: small-to-large 2026-10-15` categories (agent-assigned): C7
- `Crossref: small-to-large 2026-10-15` disposition (agent-assigned): method
- `Crossref: small-to-large 2026-10-15` transfer result (agent-assigned): not-tested
- `Crossref: small-to-large 2026-10-15` small setting (verbatim): Pythia suite 70M-12B with 154 checkpoints each
- `Crossref: small-to-large 2026-10-15` large target (verbatim): how training dynamics change with scale
- `Crossref: small-to-large 2026-10-15` finding (verbatim): Pythia provides 16 models from 70M to 12B trained on identical data order, enabling controlled study of memorization, term-frequency effects and bias across scale and training.

These fields are frozen first-party triage drafted by agent readers from abstracts, reproduced for
provenance. They are not independently extracted paper findings, and no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2304.01373
- Versioned PDF: https://arxiv.org/pdf/2304.01373v2
- Official export API batch bytes: `.cache/crossref-small-to-large-20261015/arxiv/batch-10.xml` (SHA-256 `798a3405360f617ad4413d45544cdefdb1049086fedf8e1a2aee3bc57b9a4bea`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2304.01373 (captured bytes SHA-256 `83c07dc86b88c8cdaaa09f9e1ff76e239d5f9e06b6e9e7742ce1a350c864e9bd`)
- Frozen crossref list: `attachments/crossref-small-to-large-20261015/papers.json` SHA-256 `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7` (entry 281); selected subset `attachments/crossref-small-to-large-20261015/selected-not-in-vault.json` SHA-256 `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`
- Frozen external-screen output: `attachments/crossref-small-to-large-20261015/out_external.json` SHA-256 `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b` (entry 209)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

