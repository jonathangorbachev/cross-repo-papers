---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1E2CFF92BEF24B02
title: "Right Name, Wrong Address: VLMs Look Up Knowledge by What They See, Not What They Say"
authors: ["Zhiyun Shi"]
year: 2026
doi: "10.48550/arxiv.2612.20371"
doi_type: arxiv-repository-doi
arxiv: "2612.20371v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20371"
latest_url: "https://arxiv.org/abs/2612.20371"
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
categories: ["cs.CL", "cs.CV", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292"
datacite_json_sha256: "e7678ae80379ad5c6ab34d05c4fe8287b42c2ba0df7e5e1abd4c40f1fc3d0f88"
arxiv_abs_html_sha256: "36f5583c98eb3bbfceb61a74e129d47d2b3bba26c1c7caf09f35d79e20893515"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Right Name, Wrong Address: VLMs Look Up Knowledge by What They See, Not What They Say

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

- `Digest: December 15`; ledger line 206; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Right Name, Wrong Address: VLMs Look Up Knowledge by What They See, Not What They Say** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Showing that VLMs fine-tuned to rename an image reliably output the new name yet Qwen3-VL-4B answers only 16.7% of follow-up knowledge questions (rising to 72.7% when that name prefixes the answer), the author locates factual retrieval in a mid-layer visual address representation rather than downstream name readout. Transplanting mid-layer image states transfers entity facts while silencing the name does not remove them, and the proposed ReAddress method shifts this address without name supervision to reach 55.9% follow-up accuracy on Qwen3-VL-4B while outperforming all weight-editing baselines there and on Gemma-3-4B. ([abstract](https://arxiv.org/abs/2612.20371))
- `Digest: December 15` relevance and boundary cell (verbatim): Sharp mechanistic interpretability diagnosis of why surface-level fine-tuning and weight editing fail to update multimodal entity knowledge. Abstract-only: omits baseline scores, quantitative Gemma-3-4B accuracies, evaluation dataset sizes, and look-alike locality spillover rates. ([abstract](https://arxiv.org/abs/2612.20371))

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

- Current record page: https://arxiv.org/abs/2612.20371
- Versioned PDF: https://arxiv.org/pdf/2612.20371v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-04.xml` (SHA-256 `d33af794c880bc3b97dea630b992e3138af4cb35a952f677cbc5061c621b4292`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20371 (captured bytes SHA-256 `e7678ae80379ad5c6ab34d05c4fe8287b42c2ba0df7e5e1abd4c40f1fc3d0f88`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20371.html` (SHA-256 `36f5583c98eb3bbfceb61a74e129d47d2b3bba26c1c7caf09f35d79e20893515`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 206

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
