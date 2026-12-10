---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7D649BE1AD5455BE
title: "What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks"
authors: ["Rohith Nama", "Sai Muralidhar Jayanthi", "Mohammad Rostami", "Rahul Nama", "Subhrangshu Nandi"]
year: 2026
doi: "10.48550/arxiv.2612.06911"
doi_type: arxiv-repository-doi
arxiv: "2612.06911v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.06911"
latest_url: "https://arxiv.org/abs/2612.06911"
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
digest_date: 2026-12-10
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567"
datacite_json_sha256: "12613b7acff3b8254b8050f1362ba1cd5b36bd2626dcf8d0fe627666e7464a5f"
arxiv_abs_html_sha256: "b9e6cf6fed8fd544ba1250a02bf97d3f1bae48d1fa7adb98e5578c2d12a9d7ce"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks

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

- `Digest: December 10`; ledger line 214; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **What Are We Actually Measuring? A Harness Sensitivity Audit (HSA) for Agent Benchmarks** · P1
- `Digest: December 10` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): The Harness Sensitivity Audit (HSA) varies 19 single-factor harness settings across seven categories while tracking task success rate (TSR) beyond unchanged-harness reruns alongside route, grounding, verification, and recovery. Across 11 models from five families on SOP-Bench, thirty look-alike tools listed after real tools cut TSR by up to 9pp (24pp when shuffled in) with one model calling them in 40% of runs without TSR loss, agents fill unobservable fields in 94-100% of runs, and a short re-query rule recovers 57-70% of success lost to transient empty results (beyond noise in two of three models). ([abstract](https://arxiv.org/abs/2612.06911))
- `Digest: December 10` relevance and boundary cell (verbatim): Important evaluation and agent-safety finding showing that harness choices and ungrounded field fabrication affect agent reliability in ways final-answer TSR alone misses. Abstract-only: omits model identities, unchanged-harness rerun thresholds, clean-run abstention costs, and per-benchmark effect sizes on τ^2-bench and the other four benchmarks. ([abstract](https://arxiv.org/abs/2612.06911))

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

- Current record page: https://arxiv.org/abs/2612.06911
- Versioned PDF: https://arxiv.org/pdf/2612.06911v2
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-01.xml` (SHA-256 `661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06911 (captured bytes SHA-256 `12613b7acff3b8254b8050f1362ba1cd5b36bd2626dcf8d0fe627666e7464a5f`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.06911.html` (SHA-256 `b9e6cf6fed8fd544ba1250a02bf97d3f1bae48d1fa7adb98e5578c2d12a9d7ce`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 214

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
