---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2E46E6E539FC2BB8
title: "What the Final Model Hides: Identifying the Stability Gap in Machine Unlearning"
authors: ["Dominik Galus", "Gido M. van de Ven", "Przemysław Spurek", "Patryk Krukowski"]
year: 2026
doi: "10.48550/arxiv.2612.13291"
doi_type: arxiv-repository-doi
arxiv: "2612.13291v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13291"
latest_url: "https://arxiv.org/abs/2612.13291"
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
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "5a865b6a405d55f60a614152271cd59dd1fbfac9320cc551cacfb73e677f0f10"
arxiv_abs_html_sha256: "a42fe3db1ff2b6b2171231479c2aaf60e3fa7f0e07af369637a72921383a7399"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# What the Final Model Hides: Identifying the Stability Gap in Machine Unlearning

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

- `Digest: December 9`; ledger line 222; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **What the Final Model Hides: Identifying the Stability Gap in Machine Unlearning** · P2
- `Digest: December 9` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): This work identifies the stability gap in machine unlearning across discriminative and generative models, where retained knowledge suffers transient degradation before recovering later during optimization. To address this, the authors introduce trajectory-level evaluation metrics and propose GRIP (Gradient-balanced Retention of Initial-model Performance), reporting reduced transient forgetting and fewer updates needed to reach the target unlearned state. ([abstract](https://arxiv.org/abs/2612.13291))
- `Digest: December 9` relevance and boundary cell (verbatim): Relevant to post-training safety, unlearning, and optimization dynamics, warning that endpoint-only unlearning evaluations conceal mid-trajectory capability collapse. Abstract-only: provides no quantitative effect sizes, datasets, model families, unlearning baselines, or relearning durability tests. ([abstract](https://arxiv.org/abs/2612.13291))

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

- Current record page: https://arxiv.org/abs/2612.13291
- Versioned PDF: https://arxiv.org/pdf/2612.13291v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13291 (captured bytes SHA-256 `5a865b6a405d55f60a614152271cd59dd1fbfac9320cc551cacfb73e677f0f10`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.13291.html` (SHA-256 `a42fe3db1ff2b6b2171231479c2aaf60e3fa7f0e07af369637a72921383a7399`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 222

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
