---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EDBFA716BE1B84CD
title: "Optimality Diagnostics for Corrected Diffusion and Flow Models"
authors: ["Jialin Li", "Zhuo Zhang", "Guipeng Lan", "Yue Cao", "Shuai Xiao", "Jiachen Yang"]
year: 2026
doi: "10.48550/arxiv.2612.07068"
doi_type: arxiv-repository-doi
arxiv: "2612.07068v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07068"
latest_url: "https://arxiv.org/abs/2612.07068"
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
categories: ["stat.ML", "cs.AI", "cs.CV"]
primary_category: "stat.ML"
digest_date: 2026-12-07
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df"
datacite_json_sha256: "185a299ad940ed4f2206be8fa5c0f3ec20a5b84b01a4a74f5899c3d2b9416c3f"
arxiv_abs_html_sha256: "1add991f973394e3596133a110d4ed3fe6c79d95faa8e8dd8ec8e251c6b66f25"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Optimality Diagnostics for Corrected Diffusion and Flow Models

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

- `Digest: December 7`; ledger line 261; section: Model dynamics and physics; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Optimality Diagnostics for Corrected Diffusion and Flow Models** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): Trajectory-based diagnostics—Hellinger endpoint factorization residuals, equivalent-law log ratio residuals, and deterministic action duality gaps—test whether guided or projected diffusion and flow processes are optimal for their induced endpoint distributions without reconstructing the unknown optimal bridge. Gaussian experiments recover exact defects through dimension 1024 with 1.08 percent mean absolute relative error, while frozen selection lowers ImageNet FID over relaxed correction by 42.7 percent for inpainting and 21.7 percent for fourfold super resolution and yields nondominated nonfull SD3 corrections on three tasks at 1024 pixels. ([abstract](https://arxiv.org/abs/2612.07068))
- `Digest: December 7` relevance and boundary cell (verbatim): Matters for model dynamics and generative transport theory by turning optimal-transport and bridge optimality into computable trajectory diagnostics that guide inference-time correction selection. Abstract-only: lacks absolute FID baselines, sampling-step budgets, and comparisons against alternative guidance or bridge-matching selectors. ([abstract](https://arxiv.org/abs/2612.07068))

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

- Current record page: https://arxiv.org/abs/2612.07068
- Versioned PDF: https://arxiv.org/pdf/2612.07068v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07068 (captured bytes SHA-256 `185a299ad940ed4f2206be8fa5c0f3ec20a5b84b01a4a74f5899c3d2b9416c3f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07068.html` (SHA-256 `1add991f973394e3596133a110d4ed3fe6c79d95faa8e8dd8ec8e251c6b66f25`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 261

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
