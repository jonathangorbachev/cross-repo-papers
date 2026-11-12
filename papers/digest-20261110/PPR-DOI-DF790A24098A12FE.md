---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DF790A24098A12FE
title: "Improving Analytic Constants via Interpretable AI-Guided Lean Proof Refinement"
authors: ["Rahul Saha", "Alan Li", "Anton Xue", "Swarat Chaudhuri", "Adam Klivans", "Pravesh K. Kothari", "Raghu Meka"]
year: 2026
doi: "10.48550/arxiv.2611.10961"
doi_type: arxiv-repository-doi
arxiv: "2611.10961v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.10961"
latest_url: "https://arxiv.org/abs/2611.10961"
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
categories: ["cs.AI", "cs.LG", "math.NA"]
primary_category: "cs.AI"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed"
datacite_json_sha256: "fb175d1df98ca75d40ee6320bcadde87f0bff97d8db789866889941865ac76e1"
arxiv_abs_html_sha256: "be27d8d06d680af36b8a7891609f2d57c5f526b5c2dbbfd7ae2029df0437c862"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Improving Analytic Constants via Interpretable AI-Guided Lean Proof Refinement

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

- `Digest: November 10`; ledger line 477; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Improving Analytic Constants via Interpretable AI-Guided Lean Proof Refinement** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The authors represent proofs as partially formalized Lean blueprints, dependency graphs of definitions, lemmas and theorems, and let an agent refine the Lean code while preserving that structure so that local tightenings propagate to a verified final bound. They report an explicit improvement to Grothendieck's constant, K_G <= pi/(2 log(1+sqrt(2))) - 10^-17 over Krivine's 1977 bound, and Korenblum's constant K_K >= 0.356565 over Wang's 2025 bound of 0.3554. ([abstract](https://arxiv.org/abs/2611.10961))
- `Digest: November 10` relevance and boundary cell (verbatim): It is the clearest Lean-side demonstration in the batch that slack in intermediate lemmas can be tightened locally, which is the structure a formal-reasoning program can exploit without rebuilding an argument. Abstract-only: the blueprint construction, the agent loop and the verification checks are not described in enough detail to reproduce, and two improved constants do not show that the method generalizes beyond these bounds. ([abstract](https://arxiv.org/abs/2611.10961))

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

- Current record page: https://arxiv.org/abs/2611.10961
- Versioned PDF: https://arxiv.org/pdf/2611.10961v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-21.xml` (SHA-256 `36d94f4f8a188930a6af6d5566b7105cdd40d5096f59c20990232a60dccd08ed`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.10961 (captured bytes SHA-256 `fb175d1df98ca75d40ee6320bcadde87f0bff97d8db789866889941865ac76e1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 477

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

