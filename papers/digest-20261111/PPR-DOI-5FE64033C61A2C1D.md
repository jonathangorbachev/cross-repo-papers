---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5FE64033C61A2C1D
title: "BypassGym: A Benchmark for Evaluating AI Agents' Endpoint Defense Evasion Capabilities"
authors: ["Weifeng Yuan", "Zifan Chen", "Yucheng Zhang", "Feng Dong", "Peng Gao", "Haoyu Wang"]
year: 2026
doi: "10.48550/arxiv.2611.13684"
doi_type: arxiv-repository-doi
arxiv: "2611.13684v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13684"
latest_url: "https://arxiv.org/abs/2611.13684"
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
categories: ["cs.CR"]
primary_category: "cs.CR"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "98915efccf539acd93451620c2df5168d6ada01680542f5034fe8cfad479892f"
arxiv_abs_html_sha256: "8afb0dbad34aa875890de43384f3eb91ef212e9ad3fc0b96465adcec137f2f1f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# BypassGym: A Benchmark for Evaluating AI Agents' Endpoint Defense Evasion Capabilities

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

- `Digest: November 11`; ledger line 376; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **BypassGym: A Benchmark for Evaluating AI Agents' Endpoint Defense Evasion Capabilities** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): BypassGym is presented as the first benchmark to systematically evaluate whether AI agents can write a loader that executes command-and-control shellcode without being blocked or terminated by a deployed endpoint detection and response product, running real Windows systems and EDR products inside Proxmox VE virtual machines that return structured detection feedback. Evaluating 5 lightweight model backends against 6 EDR products and 3 payloads, even these simple models generate successful submissions, with DeepSeek-V4.1 Flash reaching 17/18 successful runs and Bitdefender allowing only 5 of 15 runs to pass. ([abstract](https://arxiv.org/abs/2611.13684))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a safety-capability measurement on a real endpoint: the with-and-without evasion-knowledge comparison and the per-product pass counts are the operational numbers a safety read should prefer over aggregate refusal scores. Abstract-only: no false-positive or defender-side cost, no per-attack breakdown and no held-out environment are reported, so it cannot establish that measured evasion rates transfer to a defended production endpoint. ([abstract](https://arxiv.org/abs/2611.13684))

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

- Current record page: https://arxiv.org/abs/2611.13684
- Versioned PDF: https://arxiv.org/pdf/2611.13684v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13684 (captured bytes SHA-256 `98915efccf539acd93451620c2df5168d6ada01680542f5034fe8cfad479892f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 376

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

