---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2238689F5BFEE9E7
title: "When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs"
authors: ["Davide Bucciarelli", "Chongzhe Zhang", "Driton Salihu", "Marcella Cornia", "Lorenzo Baraldi", "Feng Liu"]
year: 2026
doi: "10.48550/arxiv.2612.04517"
doi_type: arxiv-repository-doi
arxiv: "2612.04517v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04517"
latest_url: "https://arxiv.org/abs/2612.04517"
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
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "32a0d65988d2d0c2c9cf2eba5845bebe731691db98736b01f776b72f219dad3a"
arxiv_abs_html_sha256: "09a3be2a5e4e60f823f80e0d7add29b78feb3bac95009fd0e00938c25b7cb375"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs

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

- `Digest: December 4`; ledger line 221; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **When Text Lies, Patches Don't: Jacobian Lenses for Object Hallucination Detection in Multimodal LLMs** · P2
- `Digest: December 4` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Proposes a closed-form Jacobian lens that maps intermediate visual hidden states to vocabulary space via the sensitivity of supervised textual outputs, overcoming the loss-masking misalignment that breaks standard representation lenses on visual tokens. Pairing multi-layer Jacobian visual evidence with a text-side decoding state in a lightweight linear classifier (JAMES) reaches up to 95.6 AUROC on COCO object hallucination detection and transfers zero-shot to Objects365 and Pascal VOC, outperforming 14 competitors across six MLLM backbones. ([abstract](https://arxiv.org/abs/2612.04517))
- `Digest: December 4` relevance and boundary cell (verbatim): Practical mechanistic interpretability method extending logit-lens inspection to visual tokens for multimodal hallucination detection and safety. Abstract-only: omits the six MLLM backbone identities, per-backbone AUROC spread, Jacobian runtime overhead, and semantic segmentation accuracy numbers. ([abstract](https://arxiv.org/abs/2612.04517))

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

- Current record page: https://arxiv.org/abs/2612.04517
- Versioned PDF: https://arxiv.org/pdf/2612.04517v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04517 (captured bytes SHA-256 `32a0d65988d2d0c2c9cf2eba5845bebe731691db98736b01f776b72f219dad3a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04517.html` (SHA-256 `09a3be2a5e4e60f823f80e0d7add29b78feb3bac95009fd0e00938c25b7cb375`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 221

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
