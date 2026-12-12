---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B54DAD757DACDB81
title: "Small-to-Large Generalization: Data Influences Models Consistently Across Scale"
authors: ["Alaa Khaddaj", "Logan Engstrom", "Aleksander Madry"]
year: 2025
doi: "10.48550/arxiv.2505.16260"
doi_type: arxiv-repository-doi
arxiv: "2505.16260v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2505.16260"
latest_url: "https://arxiv.org/abs/2505.16260"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: ICLR 2025"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.LG"]
primary_category: "cs.LG"
crossref_key: "2505.16260"
crossref_found_in: ["external:web", "vault:source-text-only"]
crossref_role: agent-triage-not-evidence
crossref_papers_json_sha256: "48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7"
crossref_subset_sha256: "cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d"
arxiv_api_bytes_sha256: "6d1dfa902d89db63eeb2ad6f4c82682726c9af8185cd39dd3a625cb37a86f8a2"
datacite_json_sha256: "c3b252c7ba55f119fcb2435c884f9361bf69572c8b3e23fd599917c0bad8418a"
arxiv_abs_html_sha256: "7dcd2859eb37cce95029214f5710568fbbd9c23d8b27d6540dbd9810074d9bd3"
metadata_verified_on: 2026-10-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-crossref-small-to-large-20261015
crossref_source: "[[syntheses/crossref-small-to-large-20261015/SYN-SMALL-SCALE-PREDICTS-LARGE-LM-20261015|Small-to-large crossref synthesis, 2026-10-15]]"
tags: [paper, external-literature, crossref-small-to-large-20261015, metadata-only]
---

# Small-to-Large Generalization: Data Influences Models Consistently Across Scale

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

- `Crossref: small-to-large 2026-10-15`; papers.json entry 80; out_external.json entry 72; found in: external:web, vault:source-text-only; crossref identity check by the agent reader: arXiv API abstract
- `Crossref: small-to-large 2026-10-15` categories (agent-assigned): C2, C7
- `Crossref: small-to-large 2026-10-15` disposition (agent-assigned): direct
- `Crossref: small-to-large 2026-10-15` transfer result (agent-assigned): holds
- `Crossref: small-to-large 2026-10-15` small setting (verbatim): small proxy LMs trained on varied data distributions
- `Crossref: small-to-large 2026-10-15` large target (verbatim): large LMs trained on the same distributions
- `Crossref: small-to-large 2026-10-15` finding (verbatim): Small and large LM predictions generally correlate highly across training-data choices, even when the small model is near chance, and proxy scale affects attribution and selection quality.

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

- Current record page: https://arxiv.org/abs/2505.16260
- Versioned PDF: https://arxiv.org/pdf/2505.16260v1
- Official export API batch bytes: `.cache/crossref-small-to-large-20261015/arxiv/batch-03.xml` (SHA-256 `6d1dfa902d89db63eeb2ad6f4c82682726c9af8185cd39dd3a625cb37a86f8a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2505.16260 (captured bytes SHA-256 `c3b252c7ba55f119fcb2435c884f9361bf69572c8b3e23fd599917c0bad8418a`)
- Frozen crossref list: `attachments/crossref-small-to-large-20261015/papers.json` SHA-256 `48c72709d693aba2dd1365e0c05475c58df84a86191ea8492cf1231163b63ea7` (entry 80); selected subset `attachments/crossref-small-to-large-20261015/selected-not-in-vault.json` SHA-256 `cc0e7207f84b2d6e57dfb5faaa2eddf2f49813407e12bd8f4ef5b0aa513c945d`
- Frozen external-screen output: `attachments/crossref-small-to-large-20261015/out_external.json` SHA-256 `edd06df548b30b720b47e3465f47dbd621a0770aeda2c5e1b6671042dd42826b` (entry 72)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

