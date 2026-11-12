---
type: paper
provenance: external-literature
paper_id: PPR-DOI-06079D868CDC71BC
title: "Agentic-OPD: Recovering Forgotten Agent Capabilities via On-Policy Distillation for Agentic Tasks"
authors: ["Tingcheng Bian", "Kangye Gong", "Jinchang Luo", "MingQuan Cheng", "Feiran Liu", "Ni Li", "Xiaoling Xia", "Haiwei Wang", "Hui Li"]
year: 2026
doi: "10.48550/arxiv.2611.12799"
doi_type: arxiv-repository-doi
arxiv: "2611.12799v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12799"
latest_url: "https://arxiv.org/abs/2611.12799"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "9c8f317994268cb09a9efe01600f6d08466c3757bc18ce4dfd036466f0318350"
arxiv_abs_html_sha256: "73062bb49f438c2f320dc5b0f4941691e540eeac36756cfa492b2f7ab34af5f5"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Agentic-OPD: Recovering Forgotten Agent Capabilities via On-Policy Distillation for Agentic Tasks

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

- `Digest: November 10`; ledger line 297; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Agentic-OPD: Recovering Forgotten Agent Capabilities via On-Policy Distillation for Agentic Tasks** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper shows that in GRPO training of LLM agents the best-validation checkpoint fails on problems that earlier checkpoints from the same run had already solved, and that the union of problems solved across checkpoints far exceeds any single one, making the discarded checkpoints a teacher pool obtained at no additional training cost. Agentic-OPD mines that pool with coverage-based teacher selection and locality-aware distillation, improving over its initialization checkpoint by up to 7.4 points across five agentic task domains and 24 benchmarks and task subsets. ([abstract](https://arxiv.org/abs/2611.12799))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no per-checkpoint retention curve and no cost accounting for storing and querying the teacher pool, so the trade against simply training longer is not established. It is a direct hit on 9D's checkpoint-dependence topic, because the value of a checkpoint is not its own score but the problems only it solves, which is a coalition-style view of a training run. ([abstract](https://arxiv.org/abs/2611.12799))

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

- Current record page: https://arxiv.org/abs/2611.12799
- Versioned PDF: https://arxiv.org/pdf/2611.12799v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12799 (captured bytes SHA-256 `9c8f317994268cb09a9efe01600f6d08466c3757bc18ce4dfd036466f0318350`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 297

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

