---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FC0F3A509B65E627
title: "BadMoE: Backdooring Mixture-of-Experts LLMs via Routing-Aware Triggers and Task-Underutilized Experts"
authors: ["Qingyue Wang", "Qi Pang", "Xixun Lin", "Shuai Wang", "Daoyuan Wu"]
year: 2025
doi: "10.48550/arxiv.2504.18598"
doi_type: arxiv-repository-doi
arxiv: "2504.18598v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2504.18598"
latest_url: "https://arxiv.org/abs/2504.18598"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "f95470e82ca374649794c14d59359b24db9bc069e3d7cbe2c725207be4b55bd1"
arxiv_abs_html_sha256: "1e894a9728af8ab7bb828294f8316442d6c5064dadb615d3eb50689760cb17db"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# BadMoE: Backdooring Mixture-of-Experts LLMs via Routing-Aware Triggers and Task-Underutilized Experts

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

- `Digest: November 11`; ledger line 358; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **BadMoE: Backdooring Mixture-of-Experts LLMs via Routing-Aware Triggers and Task-Underutilized Experts** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): In a white-box, task-specific model-supply-chain setting the paper proposes BadMoE, a routing-aware backdoor attack that decomposes the MoE-layer output into the contributions of selected target experts and the remaining experts, using the routing mass assigned to target experts and their relative contribution as the measurable attack factors. It identifies experts with low usage on a target-task calibration set, optimizes a routing-aware trigger toward them, associates their activations with attacker-specified behavior, and evaluates on Mixtral, OLMoE and Deepseek across sentiment, topic and emotion classification, sentiment steering and targeted refusal. ([abstract](https://arxiv.org/abs/2504.18598))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a safety-relevant case in which an internal routing measurement is used to place a vulnerability rather than only to describe one, which is the audit logic 9D would need to decide whether an MoE component is load-bearing. Abstract-only: no attack success rate, poison budget or clean-accuracy cost is stated, so the abstract cannot establish that BadMoE beats prior MoE backdoors or that routing-aware monitoring would detect it. ([abstract](https://arxiv.org/abs/2504.18598))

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

- Current record page: https://arxiv.org/abs/2504.18598
- Versioned PDF: https://arxiv.org/pdf/2504.18598v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2504.18598 (captured bytes SHA-256 `f95470e82ca374649794c14d59359b24db9bc069e3d7cbe2c725207be4b55bd1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 358

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

