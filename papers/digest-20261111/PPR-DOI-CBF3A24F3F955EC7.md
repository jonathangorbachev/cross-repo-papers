---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CBF3A24F3F955EC7
title: "Do Reasoning LLMs Refuse What They Infer in Long Contexts?"
authors: ["Yu Fu", "Haz Sameen Shahgir", "Huanli Gong", "Zhipeng Wei", "N. Benjamin Erichson", "Yue Dong"]
year: 2026
doi: "10.48550/arxiv.2602.08874"
doi_type: arxiv-repository-doi
arxiv: "2602.08874v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2602.08874"
latest_url: "https://arxiv.org/abs/2602.08874"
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
categories: ["cs.CL", "cs.CR"]
primary_category: "cs.CL"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe"
datacite_json_sha256: "7876557df7e7177d83a6e98ca719b49eb85dbd8a79fa178d0427d62e0982a933"
arxiv_abs_html_sha256: "ad053df8e33dbb894337ce68eebd418bda05cabcf5d03599c75680e9b7f054fd"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Do Reasoning LLMs Refuse What They Infer in Long Contexts?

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

- `Digest: November 11`; ledger line 361; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Do Reasoning LLMs Refuse What They Infer in Long Contexts?** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper introduces compositional reasoning attacks, in which a harmful request is split into semantically incomplete fragments inside a long context and a neutral final query requires the model to retrieve and combine them. It reports that models generally refuse explicitly stated harmful requests but that refusal rates drop when the same objectives must be reconstructed from fragments, that the gap is not explained by retrieval difficulty alone, and that higher inference-time reasoning effort improves refusal at higher computational cost while unsafe responses still occur. ([abstract](https://arxiv.org/abs/2602.08874))
- `Digest: November 11` relevance and boundary cell (verbatim): It names a safety failure that a context-length or retrieval-only monitor would miss, which matters for any 9D evaluation that treats refusal on explicitly stated requests as the safety property. Abstract-only: the models, context lengths, refusal rates and effect sizes are absent, so the abstract cannot establish how large the gap is, whether it survives a matched compute budget, or whether any training intervention closes it. ([abstract](https://arxiv.org/abs/2602.08874))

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

- Current record page: https://arxiv.org/abs/2602.08874
- Versioned PDF: https://arxiv.org/pdf/2602.08874v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-01.xml` (SHA-256 `16b255fc341618c69c57556906aa302d5578d3750cdf9159b43aa425b3599bbe`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.08874 (captured bytes SHA-256 `7876557df7e7177d83a6e98ca719b49eb85dbd8a79fa178d0427d62e0982a933`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 361

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

