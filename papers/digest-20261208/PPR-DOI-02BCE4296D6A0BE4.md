---
type: paper
provenance: external-literature
paper_id: PPR-DOI-02BCE4296D6A0BE4
title: "Beyond Task-Based Data for Low-Resource Languages: Language Adaptation of LLMs for Maltese"
authors: ["Kurt Micallef", "Gabriel Hili", "Claudia Borg", "Albert Gatt"]
year: 2026
doi: "10.48550/arxiv.2612.09926"
doi_type: arxiv-repository-doi
arxiv: "2612.09926v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09926"
latest_url: "https://arxiv.org/abs/2612.09926"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "4103ce06cb24409f1f34fd543de006a44ac468c22822fba3eee016b31c01d9c3"
arxiv_abs_html_sha256: "9382439460a7cf83536c16d7b1350115d87a69f40f9804a4f65fd66cd2d2b0a1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Beyond Task-Based Data for Low-Resource Languages: Language Adaptation of LLMs for Maltese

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

- `Digest: December 8`; ledger line 183; section: Mid-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Beyond Task-Based Data for Low-Resource Languages: Language Adaptation of LLMs for Maltese** · P3
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): For Maltese LLM language adaptation, the authors curate Korpus Malti v4.3 (approaching 1 billion tokens) alongside two instruction-tuning datasets built from MELABench labels and machine-translated Alpaca pairs. Continued training on specific datasets substantially improves task benchmarks over base models, whereas instruction-tuning on a broader mixture yields substantially better LLM-as-a-judge and human preference ratings—approaching closed-source performance—at the cost of a few percentage points on task benchmarks. ([abstract](https://arxiv.org/abs/2612.09926))
- `Digest: December 8` relevance and boundary cell (verbatim): Useful pre/mid/post-training comparator for low-resource language adaptation, illustrating a tradeoff between narrow benchmark scores and open-ended preference quality. Abstract-only: omits all base and closed-source model names, quantitative benchmark scores, preference win rates, and compute budgets. ([abstract](https://arxiv.org/abs/2612.09926))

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

- Current record page: https://arxiv.org/abs/2612.09926
- Versioned PDF: https://arxiv.org/pdf/2612.09926v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09926 (captured bytes SHA-256 `4103ce06cb24409f1f34fd543de006a44ac468c22822fba3eee016b31c01d9c3`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09926.html` (SHA-256 `9382439460a7cf83536c16d7b1350115d87a69f40f9804a4f65fd66cd2d2b0a1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 183

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
