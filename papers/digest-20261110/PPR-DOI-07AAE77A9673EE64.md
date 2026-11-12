---
type: paper
provenance: external-literature
paper_id: PPR-DOI-07AAE77A9673EE64
title: "Dropping Tokens Without Dropping Them: Causal Attribution for Diabetic Retinopathy"
authors: ["Pramath Girish Haritz", "Chandra Sekhar Seelamantula"]
year: 2026
doi: "10.48550/arxiv.2611.11547"
doi_type: arxiv-repository-doi
arxiv: "2611.11547v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11547"
latest_url: "https://arxiv.org/abs/2611.11547"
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
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "30b10937c1047e87813318e3d339ae7890a31c478f38f59b0c7509304a724748"
arxiv_abs_html_sha256: "55ba8d9365a9503e340e6800f11ed134e1782ce4fba15e36cb64d26dc8b613b1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Dropping Tokens Without Dropping Them: Causal Attribution for Diabetic Retinopathy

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

- `Digest: November 10`; ledger line 385; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Dropping Tokens Without Dropping Them: Causal Attribution for Diabetic Retinopathy** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The authors decompose attention into a contribution map that satisfies the completeness axiom and a pull map they argue quantifies causal explanation, define an identity characterizing when the contribution fails to capture causality, and test both by dropping and inserting tokens on MAPLES-DR with Necessity, Sufficiency and Faithfulness Correlation. The pull map reaches a faithfulness correlation of 0.53 with necessity 0.71% and sufficiency 3.0%, outperforming Attention Rollout, Grad-CAM and AttnLRP, while occlusion keeps better sufficiency at 1.6% but is about 800 times slower, and the pull map reaches 70% of the average precision of a supervised lesion segmentation model despite no pixel-level supervision. ([abstract](https://arxiv.org/abs/2611.11547))
- `Digest: November 10` relevance and boundary cell (verbatim): It supplies a concrete separation between a complete attribution and a causally faithful one with deletion and insertion metrics, the distinction 9D's interpretability program insists on before a probe score counts as evidence. Abstract-only: causal faithfulness is tested by token deletion and insertion on one retinal dataset, so it does not establish that the map identifies what drives a decision under a deployment-relevant intervention or in another modality. ([abstract](https://arxiv.org/abs/2611.11547))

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

- Current record page: https://arxiv.org/abs/2611.11547
- Versioned PDF: https://arxiv.org/pdf/2611.11547v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11547 (captured bytes SHA-256 `30b10937c1047e87813318e3d339ae7890a31c478f38f59b0c7509304a724748`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 385

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

