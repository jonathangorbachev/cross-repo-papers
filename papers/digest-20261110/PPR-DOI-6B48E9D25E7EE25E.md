---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B48E9D25E7EE25E
title: "Generalized Influence Functions for Better Model Change Estimates"
authors: ["Hyeonsu Lyu", "Jonggyu Jang", "Sehyun Ryu", "Hyun Jong Yang"]
year: 2023
doi: "10.48550/arxiv.2312.05586"
doi_type: arxiv-repository-doi
arxiv: "2312.05586v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2312.05586"
latest_url: "https://arxiv.org/abs/2312.05586"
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
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "394193757473f2e98d0d86cfc348a56084d9f2361530169700a0c044b94c19e9"
arxiv_abs_html_sha256: "db34a9d87dfcc7abd91db7833b8a36c76fc94f7d88193a30ae53c7147d12a17a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Generalized Influence Functions for Better Model Change Estimates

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

- `Digest: November 10`; ledger line 281; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Generalized Influence Functions for Better Model Change Estimates** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper argues that classical influence functions fail for post hoc model editing for two reasons — they update every parameter, and LiSSA iteration is destabilized by negative Hessian eigenvalues that ℓ2 damping handles only by biasing the inverse-Hessian-vector product — and proposes GIFs, which restrict edits to a data-relevant subspace, and p-LiSSA, which solves the restricted inverse-Hessian problem without damping. Across five image and text unlearning benchmarks it reports that GIFs update only 10% of the parameters yet preserve accuracy up to 2.12 percentage points better than IF-based baselines and improve unlearning by up to 2.73 percentage points, and that p-LiSSA reduces the residual by 9.6 times over existing iHVP baselines while using 19.8% less memory at comparable computation time. ([abstract](https://arxiv.org/abs/2312.05586))
- `Digest: November 10` relevance and boundary cell (verbatim): Directly targets the failure modes the data program tracks — subspace-restricted parameter updates, optimizer and curvature mismatch, and a restricted-Hessian estimator whose bias is quantified — so its 2.12 and 2.73 percentage-point margins are quoted under an unlearning objective rather than a task-accuracy objective. Abstract-only: the benchmark-to-benchmark spread, whether baselines were parameter- or compute-matched, and how subspace selection behaves at larger checkpoints are not reported, so it cannot establish that the tighter bound survives a different optimizer or model size. ([abstract](https://arxiv.org/abs/2312.05586))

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

- Current record page: https://arxiv.org/abs/2312.05586
- Versioned PDF: https://arxiv.org/pdf/2312.05586v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2312.05586 (captured bytes SHA-256 `394193757473f2e98d0d86cfc348a56084d9f2361530169700a0c044b94c19e9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 281

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

