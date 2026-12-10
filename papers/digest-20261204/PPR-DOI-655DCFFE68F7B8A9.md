---
type: paper
provenance: external-literature
paper_id: PPR-DOI-655DCFFE68F7B8A9
title: "Memory Inception: Latent-Space KV Cache Manipulation for Steering LLMs"
authors: ["Andy Zeyi Liu", "Michael Zhang", "Ilana Greenberg", "Adam Alnasser", "Lucas Baker", "John Sous"]
year: 2026
doi: "10.48550/arxiv.2605.06225"
doi_type: arxiv-repository-doi
arxiv: "2605.06225v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.06225"
latest_url: "https://arxiv.org/abs/2605.06225"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d"
datacite_json_sha256: "235d5dbe6e9a3e3bb2a5eba15eca7cf7b79b19336c1d8ed66ffc2d13c49ee0e6"
arxiv_abs_html_sha256: "113c4eb929e9dcbbb1213cf7d842260bb33edd9b07646ccd1a99142d9357b1fa"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Memory Inception: Latent-Space KV Cache Manipulation for Steering LLMs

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

- `Digest: December 4`; ledger line 219; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Memory Inception: Latent-Space KV Cache Manipulation for Steering LLMs** · P2
- `Digest: December 4` status/evidence cell (verbatim): Revision; v3; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Introduces memory inception (MI), a training-free steering method that injects text-derived KV banks only at selected layers, achieving the best control-drift trade-off over CAA while remaining competitive with prompting on personality steering and reaching the highest post-shift alignment on Qwen3 for mid-conversation updates. On HARDMath and PHYSICS structured reasoning, MI outperforms visible prompting in 10/12 subject-by-mode cells while cutting content-matched KV storage by up to 118x. ([abstract](https://arxiv.org/abs/2605.06225))
- `Digest: December 4` relevance and boundary cell (verbatim): Directly relevant to latent activation steering and inference-time control, offering a high-capacity alternative to CAA and full-transcript prompting. Abstract-only: omits layer-selection criteria, absolute accuracy and alignment numbers, Qwen3 model scales, and latency or drift metrics. ([abstract](https://arxiv.org/abs/2605.06225))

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

- Current record page: https://arxiv.org/abs/2605.06225
- Versioned PDF: https://arxiv.org/pdf/2605.06225v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-00.xml` (SHA-256 `505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.06225 (captured bytes SHA-256 `235d5dbe6e9a3e3bb2a5eba15eca7cf7b79b19336c1d8ed66ffc2d13c49ee0e6`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2605.06225.html` (SHA-256 `113c4eb929e9dcbbb1213cf7d842260bb33edd9b07646ccd1a99142d9357b1fa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 219

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
