---
type: paper
provenance: external-literature
paper_id: PPR-DOI-242E3D98B514E5EE
title: "Learning Visual Feature-Based World Models via Residual Latent Action"
authors: ["Xinyu Zhang", "Zhengtong Xu", "Yutian Tao", "Yeping Wang", "Yu She", "Abdeslam Boularias"]
year: 2026
doi: "10.48550/arxiv.2605.07079"
doi_type: arxiv-repository-doi
arxiv: "2605.07079v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.07079"
latest_url: "https://arxiv.org/abs/2605.07079"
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
categories: ["cs.CV", "cs.AI", "cs.LG", "cs.RO"]
primary_category: "cs.CV"
digest_date: October 7
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "ac9b879c1475b43daf0abfbb4bb4f5078b6b9b9c2bb6ebff95362c812046e84f"
arxiv_abs_html_sha256: "1b70e341c46a72a5ac5b2274c3e49d7f9f311487c5b4ebb0292eaa0f2faccc75"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Learning Visual Feature-Based World Models via Residual Latent Action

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

- `Digest: October 7`; ledger line 359; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Learning Visual Feature-Based World Models via Residual Latent Action** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): The authors report that a Residual Latent Action representation learned from DINO residuals is predictive, generalizable and encodes temporal progression, and build RLA-WM, which predicts RLA values via flow matching and outperforms state-of-the-art feature-based and video-diffusion world models on simulation and real-world datasets while being orders of magnitude faster than video diffusion. They further report two robot learning techniques using RLA-WM: a minimalist world action model learning from actionless videos that improves a VLA on LIBERO and a real robot, and a visual RL framework trained entirely inside a world model learned from offline videos only, using a video-aligned reward and no online interactions. ([abstract](https://arxiv.org/abs/2605.07079))
- `Digest: October 7` relevance and boundary cell (verbatim): It matters to the latent-world-model and robot topics as a feature-space alternative to pixel generation, with residual latent actions as a self-supervised latent-transition target and downstream policy evidence from actionless video. Abstract-only: no benchmark names, metric values, model scales or matching details are given, so the superiority claims and their transfer to policy learning cannot be assessed. ([abstract](https://arxiv.org/abs/2605.07079))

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

- Current record page: https://arxiv.org/abs/2605.07079
- Versioned PDF: https://arxiv.org/pdf/2605.07079v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.07079 (captured bytes SHA-256 `ac9b879c1475b43daf0abfbb4bb4f5078b6b9b9c2bb6ebff95362c812046e84f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 359

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

