---
type: paper
provenance: external-literature
paper_id: PPR-DOI-EE864B6E8E0E899C
title: "Does Target Alignment Mean Target Recovery? An Evidence-Ladder Study of Adversarial Claims on Contrastive Encoders"
authors: ["Tao Yang", "Jianying Zhou"]
year: 2026
doi: "10.48550/arxiv.2610.11938"
doi_type: arxiv-repository-doi
arxiv: "2610.11938v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11938"
latest_url: "https://arxiv.org/abs/2610.11938"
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
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551"
datacite_json_sha256: "63f8160174832901c11f7e3175a43de035e97bd97ef8795dc9c7d5a2a2fc29f6"
arxiv_abs_html_sha256: "6418ea919936273fc8c5acc6f232ba431de83b53399b3a400e01b0d9ecf6277c"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Does Target Alignment Mean Target Recovery? An Evidence-Ladder Study of Adversarial Claims on Contrastive Encoders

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

- `Digest: October 7–8`; ledger line 450; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Does Target Alignment Mean Target Recovery? An Evidence-Ladder Study of Adversarial Claims on Contrastive Encoders** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): The abstract asks whether victim-space target alignment predicts recovery of the target by an independent model, building supervised judges outside the attacked geometry, real-target blend controls, shuffled-target negatives and a reference level derived from a 50% target-image blend. Two preregistered studies compare six contrastive encoders under a matched attack at three perturbation budgets: robustly trained encoders transfer substantially more independent evidence than vanilla CLIP or SigLIP and all eight contrasts reject at the bootstrap floor, but no cell reaches the reference level and the three best cells fall within its replication band, while per-sample alignment gain correlates with evidence gain at 0.24-0.51 within robust encoders and is consistent with zero within vanilla CLIP. ([abstract](https://arxiv.org/abs/2610.11938))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct measurement-validity audit - whether a proxy score predicts independent target recovery - closely matching 9D's interest in probes versus causal use and mechanism versus outcome. Abstract-only: it establishes alignment-to-evidence relations, not a selection or training-data remedy that improves a learner. ([abstract](https://arxiv.org/abs/2610.11938))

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

- Current record page: https://arxiv.org/abs/2610.11938
- Versioned PDF: https://arxiv.org/pdf/2610.11938v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-20.xml` (SHA-256 `c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11938 (captured bytes SHA-256 `63f8160174832901c11f7e3175a43de035e97bd97ef8795dc9c7d5a2a2fc29f6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 450

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

