---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D6CF20F28B9955BD
title: "Attention as Conditioning: What Classical Learning Theory Predicts About Linear Transformers"
authors: ["Mu Qiao"]
year: 2025
doi: "10.48550/arxiv.2508.08289"
doi_type: arxiv-repository-doi
arxiv: "2508.08289v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2508.08289"
latest_url: "https://arxiv.org/abs/2508.08289"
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
categories: ["cs.LG", "cs.AI", "q-bio.NC"]
primary_category: "cs.LG"
digest_date: 2026-12-04
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d"
datacite_json_sha256: "f7ca32102142ba1cd932fbc9a28e6221185f09a47241d39737515a5507af9b5d"
arxiv_abs_html_sha256: "6af6a7b137bc06b6ca4db5e464880a1cdf2a2a38dd020a25b073a82724800a63"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Attention as Conditioning: What Classical Learning Theory Predicts About Linear Transformers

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

- `Digest: December 4`; ledger line 166; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Attention as Conditioning: What Classical Learning Theory Predicts About Linear Transformers** · P1
- `Digest: December 4` status/evidence cell (verbatim): Revision; v4; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Maps linear-attention write rules (unnormalized linear attention, DeltaNet, Gated DeltaNet, linear-memory Titans, and MesaNet) to classical conditioning models and shows models trained solely on generic in-context association exhibit forward blocking across two readouts up to key cosine 0.55, re-pairing persistence of 0.065 in DeltaNet versus 0.676-0.689 in contiguity and softmax, and +38.8% to +43.8% ABA context renewal in softmax. Proves and measures a capacity gap between reconstruction (Theta(d_k)) and identification (Omega(d_k^2 / log d_k)), and introduces Pearce-Hall PH-attention with a 1.75x volatility rate ratio and a +0.0033 gain at 0.10 noise (null at 0.35). ([abstract](https://arxiv.org/abs/2508.08289))
- `Digest: December 4` relevance and boundary cell (verbatim): Connects model dynamics and in-context associative memory mechanisms in linear and softmax attention to formal conditioning interventions and capacity bounds. Abstract-only: omits model scales, sequence lengths, training budgets, seed counts, and downstream language-modeling evaluations. ([abstract](https://arxiv.org/abs/2508.08289))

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

- Current record page: https://arxiv.org/abs/2508.08289
- Versioned PDF: https://arxiv.org/pdf/2508.08289v4
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-00.xml` (SHA-256 `505c54c8d4f1f9f761ff61bac28b48b7e3270d2f972b75203b881612ab82f98d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2508.08289 (captured bytes SHA-256 `f7ca32102142ba1cd932fbc9a28e6221185f09a47241d39737515a5507af9b5d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2508.08289.html` (SHA-256 `6af6a7b137bc06b6ca4db5e464880a1cdf2a2a38dd020a25b073a82724800a63`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 166

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
