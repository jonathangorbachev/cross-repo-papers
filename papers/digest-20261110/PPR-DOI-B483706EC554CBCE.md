---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B483706EC554CBCE
title: "Scaling Adaptive Prompt Injection Attacks with Agent Swarms"
authors: ["Alexey Kurakin", "Vishal Karande", "Alex Bie", "Chongyang Shi", "Shuang Song", "Saeed Mahloujifar", "Abdullatif Köksal", "Jamie Hayes", "Juliette Pluto", "Yinghao Sun", "Kamalika Chaudhuri"]
year: 2026
doi: "10.48550/arxiv.2611.11861"
doi_type: arxiv-repository-doi
arxiv: "2611.11861v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11861"
latest_url: "https://arxiv.org/abs/2611.11861"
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
categories: ["cs.CR", "cs.LG"]
primary_category: "cs.CR"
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
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "268e5c7b4f00d6fcf65606e43311e53e97c2581e2ad062504ffcce659d866f66"
arxiv_abs_html_sha256: "6917334ef4176ecb2fa07fe917df441242504bf293d0279aeff6a5f4fef02927"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Scaling Adaptive Prompt Injection Attacks with Agent Swarms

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

- `Digest: November 10`; ledger line 484; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Scaling Adaptive Prompt Injection Attacks with Agent Swarms** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The authors argue that prompt injection is not saturated, and design a synthetic evaluation whose adversarial goals are random non-malicious actions so that robustness is measured as respect for instruction hierarchy rather than knowledge of security practice. They report that an agentic attacker of increased capabilities reliably tricks models into following instructions in tool output in that evaluation, including models previously considered robust on public prompt injection benchmarks such as GraySwan Arena. ([abstract](https://arxiv.org/abs/2611.11861))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a direct warning about benchmark-relative safety claims: a defense that looks strong on public attacks can fail against an adaptive agentic attacker, the durability question 9D's safety program tracks. Abstract-only: no attack-success rate, no model list beyond the benchmark name and no defense evaluation are given, so the claim is qualitative and cannot be compared with a measured attack or refusal rate. ([abstract](https://arxiv.org/abs/2611.11861))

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

- Current record page: https://arxiv.org/abs/2611.11861
- Versioned PDF: https://arxiv.org/pdf/2611.11861v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11861 (captured bytes SHA-256 `268e5c7b4f00d6fcf65606e43311e53e97c2581e2ad062504ffcce659d866f66`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 484

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

