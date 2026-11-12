---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B6F99CDDD8F4E8EA
title: "QCVS: Question-Contrastive Visual Steering for Multimodal Reasoning"
authors: ["Tong Fu"]
year: 2026
doi: "10.48550/arxiv.2611.09982"
doi_type: arxiv-repository-doi
arxiv: "2611.09982v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09982"
latest_url: "https://arxiv.org/abs/2611.09982"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580"
datacite_json_sha256: "db0860ede3e61834110fab731926df24c64396b815d78c007f12d1ddc5b59e3e"
arxiv_abs_html_sha256: "311bd45b682ea627dce119086c12b63c2ef37b4af68e21c44c2882a17d6f9c19"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# QCVS: Question-Contrastive Visual Steering for Multimodal Reasoning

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

- `Digest: November 10`; ledger line 374; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 10` paper/priority cell (verbatim): **QCVS: Question-Contrastive Visual Steering for Multimodal Reasoning** · P2 †
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): QCVS isolates task-specific intervention directions by double-differential activation probing and applies a single bounded hidden-state update only when dual-threshold gating passes, reporting repair rates up to 13.98% with collateral damage down to 0.41% across Qwen3.5 scales from 2B to 9B and DeepSeek-VL2 on DynaMath and We-Math. ([abstract](https://arxiv.org/abs/2611.09982))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant as a paired repair-versus-collateral-damage measurement for inference-time steering, which is the two-sided accounting 9D should demand of any internal-direction intervention. Abstract-only: the gating thresholds, the baselines behind the state-of-the-art claim and the full evaluation are not described, so the comparison against simpler steering is not established here. ([abstract](https://arxiv.org/abs/2611.09982))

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

- Current record page: https://arxiv.org/abs/2611.09982
- Versioned PDF: https://arxiv.org/pdf/2611.09982v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-18.xml` (SHA-256 `d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09982 (captured bytes SHA-256 `db0860ede3e61834110fab731926df24c64396b815d78c007f12d1ddc5b59e3e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 374

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

