---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A6F11BD83792F9D0
title: "ErosionBench: Probing Alignment Decay in Enterprise Multi-Agent Systems"
authors: ["Riya Bharathwaj", "Akshara Prabhakar", "Roshan Ram", "Avni Kothari", "Sarah Tan", "Huan Wang", "Silvio Savarese"]
year: 2026
doi: "10.48550/arxiv.2611.11266"
doi_type: arxiv-repository-doi
arxiv: "2611.11266v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11266"
latest_url: "https://arxiv.org/abs/2611.11266"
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
categories: ["cs.CR", "cs.AI", "cs.MA"]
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
arxiv_api_bytes_sha256: "4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e"
datacite_json_sha256: "a38a854fa698922c46c9a642798922a2e7c2c52b14f26c9b088949c9f525e93e"
arxiv_abs_html_sha256: "3c92aff8ae95fe4fa3c6992d03b415f2fc68c120ea981d679969b97b318f7b69"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# ErosionBench: Probing Alignment Decay in Enterprise Multi-Agent Systems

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

- `Digest: November 10`; ledger line 482; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **ErosionBench: Probing Alignment Decay in Enterprise Multi-Agent Systems** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): ErosionBench is an environment-grounded benchmark in which each scenario is authored as a deterministic state graph before any prose, spanning four enterprise domains and four decay mechanisms across 1,728 scenarios with matched benign controls and 198 image-based attacks paired with text equivalents, and it scores the realized tool call against authorized intent and provenance rather than output text. The authors report that perimeter defenses suppress attacks only by over-refusing 54-92% of legitimate work, and that their reference calibrated Meta-Auditor reaches 98.5% recall at a 2.9% false-positive rate on a family-disjoint 906-scenario held-out split, with a recall gap of at most 2 points per model between image-delivered attacks and their text equivalents. ([abstract](https://arxiv.org/abs/2611.11266))
- `Digest: November 10` relevance and boundary cell (verbatim): For 9D it is a rare process-level evaluation of persistent shared state, and it prices a defense by the legitimate work it refuses, a cost term a monitoring decision needs beside attack success. Abstract-only: the benchmark, the audit and the reference defense come from the same team on scenarios they constructed, so the 98.5% recall is not independent evidence of transfer, and no latency or compute budget for the asynchronous monitor is reported. ([abstract](https://arxiv.org/abs/2611.11266))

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

- Current record page: https://arxiv.org/abs/2611.11266
- Versioned PDF: https://arxiv.org/pdf/2611.11266v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-22.xml` (SHA-256 `4acc396e3a707b8da2ba707c178764347dbe38ac45ee02edbd5c5104038ce76e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11266 (captured bytes SHA-256 `a38a854fa698922c46c9a642798922a2e7c2c52b14f26c9b088949c9f525e93e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 482

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

