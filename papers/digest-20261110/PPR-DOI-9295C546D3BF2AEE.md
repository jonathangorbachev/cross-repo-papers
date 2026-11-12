---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9295C546D3BF2AEE
title: "The Geometry of Refusal: Why Post-Hoc Refusal Is Fragile and Pretraining-Time Refusal Persists"
authors: ["Srikanth Malla", "Chiho Choi", "Joon Hee Choi"]
year: 2026
doi: "10.48550/arxiv.2609.06934"
doi_type: arxiv-repository-doi
arxiv: "2609.06934v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2609.06934"
latest_url: "https://arxiv.org/abs/2609.06934"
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
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c"
datacite_json_sha256: "d384e191bb2e029126194fb61a87f405b7353c9bcd72f69dce3fac3ca7e4869c"
arxiv_abs_html_sha256: "c0e6d2a167af9bb0e16c80a5179af578f7e0edca56a309f1a7a5747636396961"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# The Geometry of Refusal: Why Post-Hoc Refusal Is Fragile and Pretraining-Time Refusal Persists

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

- `Digest: November 10`; ledger line 437; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **The Geometry of Refusal: Why Post-Hoc Refusal Is Fragile and Pretraining-Time Refusal Persists** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Measures the safety update against the curvature of a capability loss and reports that, across five model families, post-hoc safety updates are nearly orthogonal to the capability directions with their small in-subspace part concentrated on a few high-curvature ones, which the authors argue can only mask a capability rather than remove it, and that 100 benign examples cut refusal on two instruction-tuned models by 35 to 38 percentage points. Models trained from scratch with safety co-training spread across pretraining reach 87 to 98% refusal that the same attack erodes by only 2 to 14 percentage points at every scale from 410M to 6.9B, whereas a windowed schedule of equal total safety weight installs no refusal. ([abstract](https://arxiv.org/abs/2609.06934))
- `Digest: November 10` relevance and boundary cell (verbatim): The sharpest statement in this batch of the difference between installing a behaviour and making it persist, locating that difference in when the intervention is applied relative to the learned representation. Abstract-only: the abstract reports no held-out attack suite and no per-family effect sizes beyond the stated ranges, and its own harmful-completion increases of 8 to 12 and 11 to 27 percentage points mean that persistence is not the same as safer output. ([abstract](https://arxiv.org/abs/2609.06934))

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

- Current record page: https://arxiv.org/abs/2609.06934
- Versioned PDF: https://arxiv.org/pdf/2609.06934v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-07.xml` (SHA-256 `6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.06934 (captured bytes SHA-256 `d384e191bb2e029126194fb61a87f405b7353c9bcd72f69dce3fac3ca7e4869c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 437

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

