---
type: paper
provenance: external-literature
paper_id: PPR-DOI-990C3A7D3EC9C2EE
title: "ViDAL: A Visual Dynamics-Grounded Action Latent Space for Vision-Language-Action Models"
authors: ["Yuan Xu", "Yixiang Chen", "Qisen Ma", "Jiabing Yang", "Peiyan Li", "Kai Wang", "Jianhua Yang", "Jianlou Si", "Jun Huang", "Jing Liu", "Nianfeng Liu", "Yan Huang", "Liang Wang"]
year: 2026
doi: "10.48550/arxiv.2610.08150"
doi_type: arxiv-repository-doi
arxiv: "2610.08150v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.08150"
latest_url: "https://arxiv.org/abs/2610.08150"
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
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b"
datacite_json_sha256: "bc194c8d49bd5380c35922d83783042a56350315f70666aed3da876785b08d33"
arxiv_abs_html_sha256: "700aeaad0c9c46291ec99d958d159d89882d5377ce7169752c3b64d51a41199c"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# ViDAL: A Visual Dynamics-Grounded Action Latent Space for Vision-Language-Action Models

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

- `Digest: October 7`; ledger line 373; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **ViDAL: A Visual Dynamics-Grounded Action Latent Space for Vision-Language-Action Models** · P1
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): Introduces ViDAL, an Action VAE whose continuous action latents are anchored in future scene dynamics and serve as a plug-in interface for multiple VLA architectures, reporting 98.1% average success on LIBERO; on RoboTwin 2.0 over 50 dual-arm tasks it improves a multi-task pi0.5 policy from 54.3% to 65.5% (Clean) and from 33.2% to 43.1% (Random), and it yields 20.0% and 23.4% absolute success-rate gains on real-world single-arm Franka and dual-arm ARX platforms. ([abstract](https://arxiv.org/abs/2610.08150))
- `Digest: October 7` relevance and boundary cell (verbatim): A direct comparator for the 9D robot-data program: an action-latent representation grounded in visual dynamics, evaluated on pi0.5, a model the program curates demonstrations for. Abstract-only: no seed counts, baseline details, or matched-compute accounting are given, so whether dynamics grounding rather than added capacity drives the gains cannot be judged. ([abstract](https://arxiv.org/abs/2610.08150))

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

- Current record page: https://arxiv.org/abs/2610.08150
- Versioned PDF: https://arxiv.org/pdf/2610.08150v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-07.xml` (SHA-256 `ee594e12483822fb31ead0f2a78bb9848cd39069e346688d91a8c94c8f15912b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.08150 (captured bytes SHA-256 `bc194c8d49bd5380c35922d83783042a56350315f70666aed3da876785b08d33`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 373

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

