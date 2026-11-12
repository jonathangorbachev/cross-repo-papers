---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9BD555F216A5DBE5
title: "Beyond Modality Preference: Controlling Multimodal Arbitration under Modality Conflict in MLLMs"
authors: ["Zhaoying Pan", "Shenyu Lu", "Jun Hui Wong", "Junyi Chai", "Xiaoqian Wang"]
year: 2026
doi: "10.48550/arxiv.2611.12883"
doi_type: arxiv-repository-doi
arxiv: "2611.12883v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12883"
latest_url: "https://arxiv.org/abs/2611.12883"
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
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "7517552fc000f097509c1ec5862ee869098c84578afe14caf6173d064458d13f"
arxiv_abs_html_sha256: "b7433ff56a60a39dbf74f8682a4f0efff047ef4ade610ee1a9d5dc64bdac4ed2"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Beyond Modality Preference: Controlling Multimodal Arbitration under Modality Conflict in MLLMs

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

- `Digest: November 10`; ledger line 392; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Beyond Modality Preference: Controlling Multimodal Arbitration under Modality Conflict in MLLMs** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper identifies a small set of attention heads that causally influence whether multimodal model predictions follow visual or textual evidence, and introduces a training-free intervention that biases those heads toward a designated trusted modality at inference time. It reports that the identified heads are stable across calibration set sizes and generalize across settings, and that steering them gives bidirectional control of modality reliance across diverse benchmarks. ([abstract](https://arxiv.org/abs/2611.12883))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no effect sizes, no head counts and no test of whether the intervention helps when neither modality is reliable. It is a compact case for 9D's interpretability standard, because a head set is identified and then used causally at inference, which is stronger evidence than a probe that only decodes modality preference. ([abstract](https://arxiv.org/abs/2611.12883))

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

- Current record page: https://arxiv.org/abs/2611.12883
- Versioned PDF: https://arxiv.org/pdf/2611.12883v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12883 (captured bytes SHA-256 `7517552fc000f097509c1ec5862ee869098c84578afe14caf6173d064458d13f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 392

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

