---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9CE002D4E4F6DAAB
title: "Discovering formally verified quantum programs with AI"
authors: ["Sergey Shirobokov", "Ben Jaderberg", "Katerina Hristova", "George Tsoukalas", "Johannes Bausch", "Eric Wieser", "Francisco J. H. Heras", "Nicholas C. Rubin", "Guang Hao Low", "Sébastien Racanière", "Nenad Tomašev", "Lei M. Zhang", "James D. Watson", "Tanuj Khattar", "Aws Albarghouthi", "Stavan Jain", "Harun Khan", "Leopoldo Sarra", "Andrew W. Senior", "Michael Broughton", "Hussain Masoom", "Sergio Boixo", "Ryan Babbush", "Swarat Chaudhuri", "Pushmeet Kohli"]
year: 2026
doi: "10.48550/arxiv.2611.09822"
doi_type: arxiv-repository-doi
arxiv: "2611.09822v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.09822"
latest_url: "https://arxiv.org/abs/2611.09822"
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
categories: ["quant-ph", "cs.AI", "cs.PL"]
primary_category: "quant-ph"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922"
datacite_json_sha256: "de9819acf5cc12c69117298e3bb06297c955cb3d633d8bc6e5a8d4719a3b9d47"
arxiv_abs_html_sha256: "3eef81406916e3e53f37df929c4affce03620497b39172a943572f8ab86efc99"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Discovering formally verified quantum programs with AI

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

- `Digest: November 10`; ledger line 462; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Discovering formally verified quantum programs with AI** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing; prior search
- `Digest: November 10` finding cell (verbatim): Gemini 4 agents synthesized quantum programs against formal specifications in a Lean library and verified their correctness and cost, and the authors report improvements over prior baselines of up to 2.55x for parallel search, 290x for quantum arithmetic, and 11x, 8x and 2.5x for simulations relevant to fusion, photochemistry and drug metabolism. ([abstract](https://arxiv.org/abs/2611.09822))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant to formal-reasoning infrastructure as evidence that a Lean-checked synthesis loop with multi-agent knowledge sharing can produce programs whose correctness and cost are machine-verified rather than benchmark-scored. Abstract-only: the library, the specification coverage and the comparator baselines are not described, so the reported multiples cannot be read as proof-search gains on mathematical targets. ([abstract](https://arxiv.org/abs/2611.09822))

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

- Current record page: https://arxiv.org/abs/2611.09822
- Versioned PDF: https://arxiv.org/pdf/2611.09822v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-17.xml` (SHA-256 `5935e6e6ba2368a49cd98c1f05f34acee89c030ca9c930010ca703f340990922`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09822 (captured bytes SHA-256 `de9819acf5cc12c69117298e3bb06297c955cb3d633d8bc6e5a8d4719a3b9d47`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 462

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

