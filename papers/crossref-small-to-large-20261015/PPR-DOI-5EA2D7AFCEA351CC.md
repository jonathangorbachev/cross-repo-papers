---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5EA2D7AFCEA351CC
title: "Emergent and Predictable Memorization in Large Language Models"
authors: ["Stella Biderman", "USVSN Sai Prashanth", "Lintang Sutawika", "Hailey Schoelkopf", "Quentin Anthony", "Shivanshu Purohit", "Edward Raff"]
year: 2023
doi: "10.48550/arxiv.2304.11158"
doi_type: arxiv-repository-doi
arxiv: "2304.11158v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2304.11158"
latest_url: "https://arxiv.org/abs/2304.11158"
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
crossref_key: "2304.11158"
crossref_found_in: ["external:web"]
crossref_role: agent-triage-not-evidence
crossref_papers_json_sha256: "48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7"
crossref_subset_sha256: "cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d"
arxiv_api_bytes_sha256: "fbf106a5a38980cbc68b3ff1be727903d22bb2c471da61e5d316500cba4e16c1"
datacite_json_sha256: "2af9b43fec7404f6d5345e607ab794ad7872f5f9606ce0a828cf3ff9d4f45726"
arxiv_abs_html_sha256: "06d6fc9d2d30c62b4bf009d424b626f923d37005fca52a1b7459a33184d40121"
metadata_verified_on: 2026-10-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-crossref-small-to-large-20261015
crossref_source: "[[syntheses/crossref-small-to-large-20261015/SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-to-large crossref synthesis, 2026-10-15]]"
tags: [paper, external-literature, crossref-small-to-large-20261015, metadata-only]
---

# Emergent and Predictable Memorization in Large Language Models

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

- `Crossref: small-to-large 2026-10-15`; papers.json entry 218; out_external.json entry 210; found in: external:web; crossref identity check by the agent reader: arXiv API abstract + paper text
- `Crossref: small-to-large 2026-10-15` categories (agent-assigned): C7, C8
- `Crossref: small-to-large 2026-10-15` disposition (agent-assigned): direct
- `Crossref: small-to-large 2026-10-15` transfer result (agent-assigned): fails
- `Crossref: small-to-large 2026-10-15` small setting (verbatim): smaller Pythia models and early checkpoints
- `Crossref: small-to-large 2026-10-15` large target (verbatim): which sequences Pythia-12B memorizes
- `Crossref: small-to-large 2026-10-15` finding (verbatim): Smaller models predict large-model memorization with high precision but very low recall, so the authors judge small-model runs not viable for this forecast; partial checkpoints are also cost-ineffective.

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

- Current record page: https://arxiv.org/abs/2304.11158
- Versioned PDF: https://arxiv.org/pdf/2304.11158v2
- Official export API batch bytes: `.cache/crossref-small-to-large-20261015/arxiv/batch-08.xml` (SHA-256 `fbf106a5a38980cbc68b3ff1be727903d22bb2c471da61e5d316500cba4e16c1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2304.11158 (captured bytes SHA-256 `2af9b43fec7404f6d5345e607ab794ad7872f5f9606ce0a828cf3ff9d4f45726`)
- Frozen crossref list: `attachments/crossref-small-to-large-20261015/papers.json` SHA-256 `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7` (entry 218); selected subset `attachments/crossref-small-to-large-20261015/selected-not-in-vault.json` SHA-256 `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`
- Frozen external-screen output: `attachments/crossref-small-to-large-20261015/out_external.json` SHA-256 `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b` (entry 210)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

