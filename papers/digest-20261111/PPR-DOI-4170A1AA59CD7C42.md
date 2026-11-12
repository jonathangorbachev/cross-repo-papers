---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4170A1AA59CD7C42
title: "A Factorial Ablation of a Speech-to-SFT Pipeline: Differential Effects on Data Quality and Downstream Transfer"
authors: ["Wonsup Shin", "Jingu Kim"]
year: 2026
doi: "10.48550/arxiv.2608.20394"
doi_type: arxiv-repository-doi
arxiv: "2608.20394v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2608.20394"
latest_url: "https://arxiv.org/abs/2608.20394"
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
categories: ["cs.SD", "cs.CL"]
primary_category: "cs.SD"
digest_date: 2026-11-11
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c"
datacite_json_sha256: "fd560f9f176a94f77445c2f903ac7f8c74972b466b526518f88cd18497c64e84"
arxiv_abs_html_sha256: "7c0c0be3c5eada4c05bb1b6ae079aec1825066a8368554ad07c5b00eab045e1c"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# A Factorial Ablation of a Speech-to-SFT Pipeline: Differential Effects on Data Quality and Downstream Transfer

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

- `Digest: November 11`; ledger line 256; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **A Factorial Ablation of a Speech-to-SFT Pipeline: Differential Effects on Data Quality and Downstream Transfer** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): The paper builds a production speech-to-supervised-fine-tuning pipeline with independently toggleable transcript refinement and SFT data quality refinement, yielding a two-by-two factorial design, and fine-tunes 9 models from 5 LLM families spanning 2.4B to 70B parameters on Korean medical and finance conference recordings, evaluated with 4 cross-provider LLM judges, a blind six-expert human evaluation and three downstream MCQA benchmarks. Its central finding is that under a fixed standard SFT recipe QA quality rises consistently under the 4-judge evaluation but the cross-model mean MCQA gain is not significant, with positive transfer concentrated on family-domain aligned pairs and the two frontier LLMs admitting unknown on approximately 8% of QA on average. ([abstract](https://arxiv.org/abs/2608.20394))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a useful caution for 9D's data-value program, since a data-quality improvement that every judge confirms fails to produce a uniform downstream gain, which is the objective-mismatch pattern to test before trusting a curation metric. Abstract-only: the benchmark names, effect sizes and significance values are not given, the domain is Korean medical and finance speech, and only one pipeline is ablated, so the abstract cannot establish where the family-domain-aligned transfer boundary lies or how much of the null is judge noise. ([abstract](https://arxiv.org/abs/2608.20394))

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

- Current record page: https://arxiv.org/abs/2608.20394
- Versioned PDF: https://arxiv.org/pdf/2608.20394v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-07.xml` (SHA-256 `6271b30bb6d3f7557875a64c1c55b0b1136e72ac305b85d54c2837ab57b2061c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2608.20394 (captured bytes SHA-256 `fd560f9f176a94f77445c2f903ac7f8c74972b466b526518f88cd18497c64e84`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 256

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

