---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1C777DE0BC1F8DD2
title: "A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity"
authors: ["Shayne Longpre", "Gregory Yauney", "Emily Reif", "Katherine Lee", "Adam Roberts", "Barret Zoph", "Denny Zhou", "Jason Wei", "Kevin Robinson", "David Mimno", "Daphne Ippolito"]
year: 2023
doi: "10.48550/arxiv.2305.13169"
doi_type: arxiv-repository-doi
arxiv: "2305.13169v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2305.13169"
latest_url: "https://arxiv.org/abs/2305.13169"
identity_status: verified-arxiv-api+datacite-doi-identity-html-entity-decoded-title
doi_identity_verified: true
identity_title_comparison: "html-entity-decoded (user-approved 2026-10-15; DataCite '&amp;' vs API '&')"
datacite_title_raw: "A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, &amp; Toxicity"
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
crossref_key: "2305.13169"
crossref_found_in: ["external:web"]
crossref_role: agent-triage-not-evidence
crossref_papers_json_sha256: "48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7"
crossref_subset_sha256: "cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d"
arxiv_api_bytes_sha256: "c6a491119f65d16cd9723a0b4c629959a8bce7301a6c008294e5be7ddca217ef"
datacite_json_sha256: "f076d84b795d5e2a6d52015e50b61a9c96d11876f53ddbdc94dee04956c14a9e"
arxiv_abs_html_sha256: "b26804c0df7fbfdb31e2a1d255d7497def9a72bb473299a145f673a0461fab38"
metadata_verified_on: 2026-10-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-crossref-small-to-large-20261015
crossref_source: "[[syntheses/crossref-small-to-large-20261015/SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-to-large crossref synthesis, 2026-10-15]]"
tags: [paper, external-literature, crossref-small-to-large-20261015, metadata-only]
---

# A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity

> **Verification boundary:** identity, ordered listed authors, year, current version and landing page were
> re-derived from the retrieved official arXiv export-API bytes and DataCite bytes, with the live abstract page
> captured for the version label. The nominating cross-reference is **first-party**: a 2026-10-15 research-crossref
> run (agent readers screened a web search and checked each identity against the arXiv API; host-validated), not
> an outside author's list; its fields remain triage, not evidence. The paper text, tables, figures, methods and
> results have **not** been audited for this note. Repository DOI establishes no journal publication and no peer review.

## Record status

- **Active arXiv record** (no withdrawal statement in the retrieved API comment or live abstract page).
- Positive-evidence eligibility: **not assessed**. Scientific claim eligibility: **not assessed**.
- **Identity deviation (user-approved 2026-10-15, this id only):** the raw title check failed. DataCite title `A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, &amp; Toxicity`; API title `A Pretrainer's Guide to Training Data: Measuring the Effects of Data Age, Domain Coverage, Quality, & Toxicity`. Raw checks: datacite_record_retrieved true, title_agrees_with_apibytes false, title_agrees_exact_case false, ordered_authors_agree_with_apibytes true, publication_year_agrees_with_api_date true, landing_page_is_arxiv_abs_identity true. After `html.unescape` of the DataCite title every check passes. Every other note in this collection uses the fixed comparison without entity decoding.

## Crossref triage (NOT verified by this note)

- `Crossref: small-to-large 2026-10-15`; papers.json entry 251; out_external.json entry 91; found in: external:web; crossref identity check by the agent reader: arXiv API abstract
- `Crossref: small-to-large 2026-10-15` categories (agent-assigned): C2, C8
- `Crossref: small-to-large 2026-10-15` disposition (agent-assigned): method
- `Crossref: small-to-large 2026-10-15` transfer result (agent-assigned): not-tested
- `Crossref: small-to-large 2026-10-15` small setting (verbatim): 28 1.5B models varying age, filters and domains
- `Crossref: small-to-large 2026-10-15` large target (verbatim): pretraining-data design choices
- `Crossref: small-to-large 2026-10-15` finding (verbatim): There is no one-size-fits-all quality or toxicity filter, and filter effects are not predictable from text-domain characteristics.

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

- Current record page: https://arxiv.org/abs/2305.13169
- Versioned PDF: https://arxiv.org/pdf/2305.13169v2
- Official export API batch bytes: `.cache/crossref-small-to-large-20261015/arxiv/batch-09.xml` (SHA-256 `c6a491119f65d16cd9723a0b4c629959a8bce7301a6c008294e5be7ddca217ef`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2305.13169 (captured bytes SHA-256 `f076d84b795d5e2a6d52015e50b61a9c96d11876f53ddbdc94dee04956c14a9e`)
- Frozen crossref list: `attachments/crossref-small-to-large-20261015/papers.json` SHA-256 `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7` (entry 251); selected subset `attachments/crossref-small-to-large-20261015/selected-not-in-vault.json` SHA-256 `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`
- Frozen external-screen output: `attachments/crossref-small-to-large-20261015/out_external.json` SHA-256 `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b` (entry 91)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

