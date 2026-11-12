---
type: paper
provenance: external-literature
paper_id: PPR-DOI-16444A390E1FB4BA
title: "Scaling Laws for Multimodal Data Mixtures"
authors: ["Aditi Khandelwal", "Ayush K. Tarun", "Yixuan Xu", "Imanol Schlag", "Golnoosh Farnadi", "Siva Reddy", "Luke Zettlemoyer", "Antoine Bosselut"]
year: 2026
doi: "10.48550/arxiv.2610.14423"
doi_type: arxiv-repository-doi
arxiv: "2610.14423v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2610.14423"
latest_url: "https://arxiv.org/abs/2610.14423"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "Energy-based datamodels and curriculum operators"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "29807c9d167b69a2c39c00f02ed2360b53fd53162455b2467c23b3a74e0122a8"
datacite_json_sha256: "1169e8d2457bd0ff3967474a74c50a3da873d1e1399252c6c1be38f93a93709e"
arxiv_abs_html_sha256: "6ca41a0a1202bdffe9cf1af13a498b2ef9aa06f0e947857981e0a51e82e0d634"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Scaling Laws for Multimodal Data Mixtures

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

- `Digest: November 10`; ledger line 408; section: Energy-based datamodels and curriculum operators; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Scaling Laws for Multimodal Data Mixtures** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing; prior digest; prior search
- `Digest: November 10` finding cell (verbatim): Using Mixture-of-Experts models, the authors run 268 experiments from 457M to 8.3B parameters on up to 150 billion tokens and derive data-mixing scaling laws for text, vision and audio, finding that compute optima are modality-specific: audio is model-heavy, favouring scaling parameters over tokens, while text and vision require balanced scaling of model size and data. Repeating vision or audio data beyond 2x yields negligible benefits, and cross-modal interactions are asymmetric, with vision strongly interfering with audio while audio's interference with learning text and vision is negligible. ([abstract](https://arxiv.org/abs/2610.14423))
- `Digest: November 10` relevance and boundary cell (verbatim): Modality-specific compute optima and asymmetric interference are budget facts a 9D pretraining or midtraining plan needs, and the paper states them as fitted laws rather than single-run wins. Abstract-only: the fits come from MoE models in one recipe, the abstract gives no confidence intervals or extrapolation error, and the repetition result is reported as a threshold without a per-modality curve. ([abstract](https://arxiv.org/abs/2610.14423))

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

- Current record page: https://arxiv.org/abs/2610.14423
- Versioned PDF: https://arxiv.org/pdf/2610.14423v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-09.xml` (SHA-256 `29807c9d167b69a2c39c00f02ed2360b53fd53162455b2467c23b3a74e0122a8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.14423 (captured bytes SHA-256 `1169e8d2457bd0ff3967474a74c50a3da873d1e1399252c6c1be38f93a93709e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 408

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

