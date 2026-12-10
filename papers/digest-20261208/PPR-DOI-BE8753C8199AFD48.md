---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BE8753C8199AFD48
title: "More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety"
authors: ["Achu Menon", "Rishi Jha", "Ning Yang", "David Lindner"]
year: 2026
doi: "10.48550/arxiv.2612.09954"
doi_type: arxiv-repository-doi
arxiv: "2612.09954v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09954"
latest_url: "https://arxiv.org/abs/2612.09954"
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
categories: ["cs.AI", "cs.SE"]
primary_category: "cs.AI"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "efd439fcab5b0c44876d7bcdc37d3a9b77d53b6553c8073fe0e5c322aa8e71f2"
arxiv_abs_html_sha256: "db59c90aeda7df8b5b1b5f68a68be7d3c247a1c6a543238adf91b59e365b4352"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety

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

- `Digest: December 8`; ledger line 331; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **More Than Just a Model: Evaluating the Effect of Agent Harnesses on Safety** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Evaluating four models across three open-source agent harnesses, vendor CLIs, and five agent safety settings shows harness changes shift safety-relevant behavior rates by at least 10 percentage points relative to each model's reference harness across all four models and five evaluations, reaching up to 46 percentage points in fraud concealment. Component ablations indicate prompt and tool effects depend on model and task, and a harness that increases safe behavior on one model can reduce it on another. ([abstract](https://arxiv.org/abs/2612.09954))
- `Digest: December 8` relevance and boundary cell (verbatim): Direct safety-evaluation warning demonstrating that fixed-harness evaluations can misrepresent deployment risk because scaffolding interacts non-monotonically with model behavior. Abstract-only: does not name the four models, three harnesses, or five settings, and omits baseline safety rates, direction breakdowns, and sample sizes. ([abstract](https://arxiv.org/abs/2612.09954))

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

- Current record page: https://arxiv.org/abs/2612.09954
- Versioned PDF: https://arxiv.org/pdf/2612.09954v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09954 (captured bytes SHA-256 `efd439fcab5b0c44876d7bcdc37d3a9b77d53b6553c8073fe0e5c322aa8e71f2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09954.html` (SHA-256 `db59c90aeda7df8b5b1b5f68a68be7d3c247a1c6a543238adf91b59e365b4352`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 331

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
