---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F260FA02EDE34120
title: "COMPASS: Finding Where Reasoning Lives in Language Models"
authors: ["Pratyay Dutta", "Kowshik Thopalli", "Vivek Narayanaswamy"]
year: 2026
doi: "10.48550/arxiv.2610.07469"
doi_type: arxiv-repository-doi
arxiv: "2610.07469v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.07469"
latest_url: "https://arxiv.org/abs/2610.07469"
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
digest_date: October 7
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938"
datacite_json_sha256: "93ddf8bc29232cf79ce7b4e3e0aab2f5e66e0f79009c5a10a0a52761d099d157"
arxiv_abs_html_sha256: "985718d5d8714f254e46c0216211656d1a6aefce572e270bdd103550ac8e6c68"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# COMPASS: Finding Where Reasoning Lives in Language Models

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

- `Digest: October 7`; ledger line 432; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **COMPASS: Finding Where Reasoning Lives in Language Models** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; abstract
- `Digest: October 7` finding cell (verbatim): The authors show that the correctness of a model's own direct answer attempts supplies a latent direction that elicits reasoning, decodable within the activations of most attention heads but effectively intervenable in only a small subset, which COMPASS identifies using a logit-space attribution score and steers using only per-head activation statistics. Across three model families and multiple math benchmarks, COMPASS is reported to outperform the compared activation-steering baselines, improve GSM8K accuracy by 16 percentage points on average, approach CoT accuracy with 20 to 70% fewer generated tokens, and transfer to unseen benchmarks without refitting. ([abstract](https://arxiv.org/abs/2610.07469))
- `Digest: October 7` relevance and boundary cell (verbatim): The decodable-but-not-intervenable separation is exactly the recoverability-versus-causal-use distinction 9D's interpretability program audits, with a concrete intervention benefit attached. Abstract-only: the model families are unnamed, and steering hyperparameters, compute matching against CoT, and failure cases are not reported, so the headline gain cannot be bounded or reproduced from this source. ([abstract](https://arxiv.org/abs/2610.07469))

Also listed in the October 7–8 digest (same identity; the note lives in the October 7 collection):

- `Digest: October 7–8`; ledger line 459; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **COMPASS: Finding Where Reasoning Lives in Language Models** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing; prior digest
- `Digest: October 7–8` finding cell (verbatim): COMPASS elicits reasoning from the correctness of a model's own direct answer attempts, yielding a latent direction that is decodable within the activations of most attention heads but effectively intervenable in only a small subset identified by a logit-space attribution score. Across three model families and multiple math benchmarks it reports outperforming the compared activation-steering baselines, improving GSM8K accuracy by 16 percentage points on average, and approaching CoT accuracy with 20-70% fewer generated tokens. ([abstract](https://arxiv.org/abs/2610.07469))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no head counts, per-model table or seed variance, and intervenability is shown by ablation rather than an independent causal test. It is directly relevant to mechanistic interpretability of reasoning and to head-level steering. ([abstract](https://arxiv.org/abs/2610.07469))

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

- Current record page: https://arxiv.org/abs/2610.07469
- Versioned PDF: https://arxiv.org/pdf/2610.07469v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-04.xml` (SHA-256 `04219a26898a116b77bcb00ece8f0627e4822c31577a3c5f99ba0f59d167e938`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07469 (captured bytes SHA-256 `93ddf8bc29232cf79ce7b4e3e0aab2f5e66e0f79009c5a10a0a52761d099d157`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 432 (and 459 in the October 7–8 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

