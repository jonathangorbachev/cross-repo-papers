---
type: paper
provenance: external-literature
paper_id: PPR-DOI-48F5160765EFBB9D
title: "Hyperparameter Transfer Enables Consistent Gains of Matrix-Preconditioned Optimizers Across Scales"
authors: ["Shikai Qiu", "Zixi Chen", "Hoang Phan", "Qi Lei", "Andrew Gordon Wilson"]
year: 2025
doi: "10.48550/arxiv.2512.05620"
doi_type: arxiv-repository-doi
arxiv: "2512.05620v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2512.05620"
latest_url: "https://arxiv.org/abs/2512.05620"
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
crossref_key: "2512.05620"
crossref_found_in: ["external:web"]
crossref_role: agent-triage-not-evidence
crossref_papers_json_sha256: "48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7"
crossref_subset_sha256: "cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d"
arxiv_api_bytes_sha256: "7ff469a44310608e49bf3071bd6a41425f3892286583596fa1730ecf564c03ca"
datacite_json_sha256: "2bda2f933775abf26be38bc07f8568d737525c13b654ac141aad01844418922f"
arxiv_abs_html_sha256: "1914bdd27d30f162194521bc5c3e922d51cd2cba6a81c6c6efbe3650ca15fc52"
metadata_verified_on: 2026-10-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-crossref-small-to-large-20261015
crossref_source: "[[syntheses/crossref-small-to-large-20261015/SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-to-large crossref synthesis, 2026-10-15]]"
tags: [paper, external-literature, crossref-small-to-large-20261015, metadata-only]
---

# Hyperparameter Transfer Enables Consistent Gains of Matrix-Preconditioned Optimizers Across Scales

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

- `Crossref: small-to-large 2026-10-15`; papers.json entry 125; out_external.json entry 127; found in: external:web; crossref identity check by the agent reader: arXiv API abstract
- `Crossref: small-to-large 2026-10-15` categories (agent-assigned): C3, C8
- `Crossref: small-to-large 2026-10-15` disposition (agent-assigned): direct
- `Crossref: small-to-large 2026-10-15` transfer result (agent-assigned): mixed
- `Crossref: small-to-large 2026-10-15` small setting (verbatim): small Llama-architecture models with tuned scaling rules
- `Crossref: small-to-large 2026-10-15` large target (verbatim): 190M-1.4B models
- `Crossref: small-to-large 2026-10-15` finding (verbatim): muP-style transfer lets Muon, SOAP and Shampoo keep ~1.4x speedups over AdamW across 190M-1.4B, but finite-width drift appears and the speedup vanishes with scale under incorrect scaling.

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

- Current record page: https://arxiv.org/abs/2512.05620
- Versioned PDF: https://arxiv.org/pdf/2512.05620v2
- Official export API batch bytes: `.cache/crossref-small-to-large-20261015/arxiv/batch-04.xml` (SHA-256 `7ff469a44310608e49bf3071bd6a41425f3892286583596fa1730ecf564c03ca`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2512.05620 (captured bytes SHA-256 `2bda2f933775abf26be38bc07f8568d737525c13b654ac141aad01844418922f`)
- Frozen crossref list: `attachments/crossref-small-to-large-20261015/papers.json` SHA-256 `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7` (entry 125); selected subset `attachments/crossref-small-to-large-20261015/selected-not-in-vault.json` SHA-256 `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`
- Frozen external-screen output: `attachments/crossref-small-to-large-20261015/out_external.json` SHA-256 `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b` (entry 127)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

