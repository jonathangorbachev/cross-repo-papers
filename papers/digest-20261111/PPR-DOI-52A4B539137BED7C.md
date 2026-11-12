---
type: paper
provenance: external-literature
paper_id: PPR-DOI-52A4B539137BED7C
title: "Audited Gradients, Anchored Policies: Model-Based Reinforcement Learning for Efficient Flow Control"
authors: ["Ruige Kong", "Stefania Fresca"]
year: 2026
doi: "10.48550/arxiv.2611.13203"
doi_type: arxiv-repository-doi
arxiv: "2611.13203v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13203"
latest_url: "https://arxiv.org/abs/2611.13203"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8"
datacite_json_sha256: "a6a5d89332a21ffe0658e71c19eaa15dc3ea6a031bcfe87d1cc3e604cb0bada7"
arxiv_abs_html_sha256: "a8213c28eae64e3ea68f0700f2b8b9ea84ec161b300ec56f22b1cd0a1326f137"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Audited Gradients, Anchored Policies: Model-Based Reinforcement Learning for Efficient Flow Control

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

- `Digest: November 11`; ledger line 260; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Audited Gradients, Anchored Policies: Model-Based Reinforcement Learning for Efficient Flow Control** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper audits a differentiable surrogate's action gradient against a central finite-difference estimate from the high-fidelity solver on held-out states, under acceptance criteria fixed before the comparison, and anchors a neural policy to a feedback law fitted to whichever estimate passes. Across four test cases the resulting controllers outperform or match a model-free baseline using 3 to 156 times fewer high-fidelity solver interactions, while one surrogate predicts the objective at correlation 0.9996 but its action gradient at only 0.459, and another whose gradient agrees at 0.996 makes the objective 0.52% worse when the policy is optimized through it without the anchor penalty. ([abstract](https://arxiv.org/abs/2611.13203))
- `Digest: November 11` relevance and boundary cell (verbatim): It is adjacent for 9D's measurement question: prediction accuracy does not identify a usable surrogate, an accurate local gradient alone does not give a working controller, and a pass at one action does not carry to the actions the controller applies, the same local-validity problem as auditing an internal measurement. Abstract-only: the abstract reports no per-case values, no seed or trial counts, and does not state the audit's cost against the solver interactions it saves. ([abstract](https://arxiv.org/abs/2611.13203))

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

- Current record page: https://arxiv.org/abs/2611.13203
- Versioned PDF: https://arxiv.org/pdf/2611.13203v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-27.xml` (SHA-256 `de8990fb7e8a05a118f44fc5b949f31d4225ff23610227945747b21f4a37dab8`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13203 (captured bytes SHA-256 `a6a5d89332a21ffe0658e71c19eaa15dc3ea6a031bcfe87d1cc3e604cb0bada7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 260

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

