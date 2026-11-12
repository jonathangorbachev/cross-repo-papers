---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1EBFF78CB6DC4A64
title: "Spatial Representation Distillation and Knowledge Routing for Vision-Language-Action Models"
authors: ["Jungin Park", "Chaoran Zhu", "Changjae Oh", "Kwanghoon Sohn"]
year: 2026
doi: "10.48550/arxiv.2611.10443"
doi_type: arxiv-repository-doi
arxiv: "2611.10443v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10443"
latest_url: "https://arxiv.org/abs/2611.10443"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a"
datacite_json_sha256: "fbb82c75d259474b31bfaf258961e75955b3c5c90d8ec26816b63af3e3f99477"
arxiv_abs_html_sha256: "177c7c86d16ccac3a72da9edb5f361f320c645199d8d4f638935dd2f4772e845"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Spatial Representation Distillation and Knowledge Routing for Vision-Language-Action Models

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

- `Digest: November 10`; ledger line 255; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Spatial Representation Distillation and Knowledge Routing for Vision-Language-Action Models** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): SPARK-VLA distils 3D understanding from a frozen 3D expert into a LoRA-adapted visual branch by aligning attention responses while preserving the original visual pathway, and routes action-relevant visual tokens to the language model using supervision derived from action-loss gradients. ([abstract](https://arxiv.org/abs/2611.10443))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant to VLA post-training as a parameter-efficient route to spatial awareness that keeps the pretrained visual-semantic pathway intact, which is the preservation question that matters when a specialist signal is added. Abstract-only: no success rates are given, and the LIBERO-family benchmarks are saturated in much of the literature, so the margin over a matched baseline is not established here. ([abstract](https://arxiv.org/abs/2611.10443))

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

- Current record page: https://arxiv.org/abs/2611.10443
- Versioned PDF: https://arxiv.org/pdf/2611.10443v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-20.xml` (SHA-256 `c3e8bcd4430039cdd36f2f35267f2bb4f776163b0004d53f8b03d94297d3f41a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10443 (captured bytes SHA-256 `fbb82c75d259474b31bfaf258961e75955b3c5c90d8ec26816b63af3e3f99477`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 255

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

