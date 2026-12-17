---
type: paper
provenance: external-literature
paper_id: PPR-DOI-50B5EECB6E65CEFD
title: "Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping"
authors: ["Tristan Gallent", "Ching Fang", "Vera Sorin", "Maxwell Reynolds", "Jack Wessell", "Gian Marco Conte", "Matthew Kowal", "Jatin Nainani", "Fatih Dinc", "Neehar Kondapaneni", "Satchel Grant", "Ryo Yamamoto", "Matt Feiszli", "Chris Earls", "Andrew Lee", "Thomas Fel", "Thomas McGrath", "Owen Lewis", "Archa Jain", "Matt Redlon", "Panos Korfiatis", "Nicholas K. Wang"]
year: 2026
doi: "10.48550/arxiv.2612.26318"
doi_type: arxiv-repository-doi
arxiv: "2612.26318v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26318"
latest_url: "https://arxiv.org/abs/2612.26318"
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
digest_date: 2026-12-17
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "694c744208fae790ff6b2062544447204d03d7ff576edad1b346ceaf2c864b23"
arxiv_abs_html_sha256: "255fbed19d5f69125a3b2902d703dacf4efb085baa3fb5d42af4c7ef32181773"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping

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

- `Digest: December 17`; ledger line 160; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Controlling Feature Reliance in Radiology Foundation Models through Representation Shaping** · P2
- `Digest: December 17` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: December 17` finding cell (verbatim): Concept-invariant fine-tuning (CIFT) locates a named confound inside internal representations and penalizes decision reliance on it, improving balanced diagnostic discrimination in 214 of 222 naturally confounded chest X-ray classification tasks while preserving median overall performance, outperforming erasure and adversarial baselines, and transferring across hospitals. Across two clinical report generators, including a reasoning model, CIFT reduces text- and prompt-driven confounds. ([abstract](https://arxiv.org/abs/2612.26318))
- `Digest: December 17` relevance and boundary cell (verbatim): Relevant to safety and representation shaping by separating what a foundation model encodes from what predictions or generative outputs rely on, avoiding the collateral degradation of concept erasure on correlated features. Abstract-only: lacks backbone model names, effect sizes, exact AUC or accuracy deltas, baseline hyperparameters, and tests on unannotated or novel confounds. ([abstract](https://arxiv.org/abs/2612.26318))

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

- Current record page: https://arxiv.org/abs/2612.26318
- Versioned PDF: https://arxiv.org/pdf/2612.26318v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26318 (captured bytes SHA-256 `694c744208fae790ff6b2062544447204d03d7ff576edad1b346ceaf2c864b23`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26318.html` (SHA-256 `255fbed19d5f69125a3b2902d703dacf4efb085baa3fb5d42af4c7ef32181773`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 160

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
