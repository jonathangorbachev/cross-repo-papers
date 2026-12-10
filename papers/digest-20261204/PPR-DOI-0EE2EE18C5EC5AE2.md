---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0EE2EE18C5EC5AE2
title: "Transplanting, inverting, and preventing a misalignment persona: LoRA versus full fine-tuning in Qwen2.5-32B"
authors: ["Lyndon Drake", "Zandi Eberstadt"]
year: 2026
doi: "10.48550/arxiv.2607.04510"
doi_type: arxiv-repository-doi
arxiv: "2607.04510v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2607.04510"
latest_url: "https://arxiv.org/abs/2607.04510"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Transactions on Machine Learning Research, 2026"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CL", "cs.AI", "cs.CY", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-04
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d"
datacite_json_sha256: "7b3cd93b29220044e1fe1c73975a9efc7475b7e19b394296e8c662a7bea5378b"
arxiv_abs_html_sha256: "fa49d7d1983c6f31349be348bac36ef63450f1e76a0912b526b0c5a7e9bb7b43"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Transplanting, inverting, and preventing a misalignment persona: LoRA versus full fine-tuning in Qwen2.5-32B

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

- `Digest: December 4`; ledger line 228; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Transplanting, inverting, and preventing a misalignment persona: LoRA versus full fine-tuning in Qwen2.5-32B** · P1
- `Digest: December 4` status/evidence cell (verbatim): Revision; v3; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Shows emergent misalignment (EM) in Qwen2.5-32B is mediated by a transplantable causal persona direction (2.83 +/- 0.26% misaligned vs ~1.1% random-direction floor; ablation halves broadcast from 21% to 10%) that rank-32 rs-LoRA on insecure code recruits (3.4%, seeds 1-4 pooled) while full fine-tuning does not (0.3%). Conversely, steering away from the direction during bad-medical full fine-tuning increases broadcast (~19% to ~28% in Qwen2.5-32B; ~24% to ~50% in Qwen2.5-7B across three training seeds), while inoculation eliminates recruitment (4.75% to 0.0%, code coherence 65% to 87%) and persona loss-relevance rank-orders four inducers. ([abstract](https://arxiv.org/abs/2607.04510))
- `Digest: December 4` relevance and boundary cell (verbatim): Standout bridge between post-training method choice (LoRA vs full fine-tuning), safety, and mechanistic persona geometry, demonstrating both causal EM transfer and conditional backfiring under naive direction removal. Abstract-only: omits details of the four inducers, evaluation prompt sets, orthogonal fine-tuning numbers, and replication beyond Qwen2.5. ([abstract](https://arxiv.org/abs/2607.04510))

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

- Current record page: https://arxiv.org/abs/2607.04510
- Versioned PDF: https://arxiv.org/pdf/2607.04510v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-00.xml` (SHA-256 `505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2607.04510 (captured bytes SHA-256 `7b3cd93b29220044e1fe1c73975a9efc7475b7e19b394296e8c662a7bea5378b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2607.04510.html` (SHA-256 `fa49d7d1983c6f31349be348bac36ef63450f1e76a0912b526b0c5a7e9bb7b43`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 228

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
