---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2CE8BD00D4C41499
title: "SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness"
authors: ["Yuanwei Wu", "Kanye Ye Wang", "Yicheng Li", "Nanjun Zhou", "Yunlong Mao", "Sheng Zhong"]
year: 2026
doi: "10.48550/arxiv.2612.05583"
doi_type: arxiv-repository-doi
arxiv: "2612.05583v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05583"
latest_url: "https://arxiv.org/abs/2612.05583"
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
categories: ["cs.CR", "cs.CL"]
primary_category: "cs.CR"
digest_date: 2026-12-04
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "5f7749edd8d84f7c7e10b8fdf0b8d6f57b1f8da84627a503f5b4f6936501a661"
arxiv_abs_html_sha256: "bac7a9339429dd821a0927c893091a77bf1ab8df10fb2dfe0123d478ba615004"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness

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

- `Digest: December 4`; ledger line 247; section: AI safety and alignment; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **SoK: Understanding the Gap Between Jailbreak Evaluation Scores and Attack Effectiveness** · P3
- `Digest: December 4` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Reviewing 100 papers on jailbreak attack evaluation, this SoK develops a unifying framework and demonstrates via diagnostic cases and experiments that incomplete criteria and sensitivity to irrelevant text changes cause existing evaluators to inflate scores without increasing a response's contribution to the attack goal. The authors derive evaluation requirements and propose a mixed evaluation procedure linking success judgments to task-specific evidence. ([abstract](https://arxiv.org/abs/2612.05583))
- `Digest: December 4` relevance and boundary cell (verbatim): Relevant to AI safety evaluation reliability, diagnosing how brittle jailbreak judges conflate superficial text perturbations with substantive policy violations. Abstract-only: reports no quantitative judge failure rates, inter-evaluator agreement metrics, model or judge identities, or empirical validation results for the proposed mixed procedure. ([abstract](https://arxiv.org/abs/2612.05583))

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

- Current record page: https://arxiv.org/abs/2612.05583
- Versioned PDF: https://arxiv.org/pdf/2612.05583v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05583 (captured bytes SHA-256 `5f7749edd8d84f7c7e10b8fdf0b8d6f57b1f8da84627a503f5b4f6936501a661`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05583.html` (SHA-256 `bac7a9339429dd821a0927c893091a77bf1ab8df10fb2dfe0123d478ba615004`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 247

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
