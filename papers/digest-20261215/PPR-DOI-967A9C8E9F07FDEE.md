---
type: paper
provenance: external-literature
paper_id: PPR-DOI-967A9C8E9F07FDEE
title: "Auditing Answer Containment under Cross-Model Activation Replacement: A Pythia Case Study"
authors: ["Peiyan Zhang", "Jason Xin"]
year: 2026
doi: "10.48550/arxiv.2606.03280"
doi_type: arxiv-repository-doi
arxiv: "2606.03280v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.03280"
latest_url: "https://arxiv.org/abs/2606.03280"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "897953a7a7d2cfb52b0f1d2ef0e798e5631f466a5df63883a007131152484139"
datacite_json_sha256: "b509031f5934e8b1e4d2196358d5099a7fc3223ea2cd8fd76a8e363357c0f06d"
arxiv_abs_html_sha256: "e469e8da6883dd1e4c04003b7ccd4aeeee017b171053de5bb184de232f03fdba"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Auditing Answer Containment under Cross-Model Activation Replacement: A Pythia Case Study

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

- `Digest: December 15`; ledger line 195; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Auditing Answer Containment under Cross-Model Activation Replacement: A Pythia Case Study** · P1
- `Digest: December 15` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Audits a single linear layer translating hidden states from Pythia-160M to frozen Pythia-410M on 396 multi-hop prompts, showing that despite high offline scores (mean normalized R^2 ~ 0.88, cosine ~ 0.97), replacing receiver states collapses word-boundary answer containment from 8.84% (35 of 396) to 0.25% across three seeds (0.76% with norm matching, and 14.11% to 0.40% or 1.21% on 248 prompts without decoder three-token repetition blocking). Across 1149 evaluations on 383 prompts at native norm, matched prompt translations yield 8 hits versus 6 for mismatched same-length prompts (+0.17 percentage points, 90% interval [-0.43,+0.78]) and 0 for random directions. ([abstract](https://arxiv.org/abs/2606.03280))
- `Digest: December 15` relevance and boundary cell (verbatim): Delivers a sharp mechanistic-interpretability warning that high offline activation reconstruction (R^2 and cosine) fails to guarantee causal preservation of answer generation under cross-model patching. Abstract-only: restricted to one linear map between Pythia-160M and Pythia-410M with zero exact match throughout, archived generations, and unspecified intervention layers or prompt positions. ([abstract](https://arxiv.org/abs/2606.03280))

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

- Current record page: https://arxiv.org/abs/2606.03280
- Versioned PDF: https://arxiv.org/pdf/2606.03280v3
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-00.xml` (SHA-256 `897953a7a7d2cfb52b0f1d2ef0e798e5631f466a5df63883a007131152484139`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.03280 (captured bytes SHA-256 `b509031f5934e8b1e4d2196358d5099a7fc3223ea2cd8fd76a8e363357c0f06d`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2606.03280.html` (SHA-256 `e469e8da6883dd1e4c04003b7ccd4aeeee017b171053de5bb184de232f03fdba`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 195

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
