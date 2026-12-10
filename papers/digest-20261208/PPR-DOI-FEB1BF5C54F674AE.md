---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FEB1BF5C54F674AE
title: "Do LLM Agents Know When They Will Fail? Probing Trajectory-Level Outcome Signals in Interactive Decision-Making"
authors: ["Kamal Sherawat", "Sheng Liu", "Morteza Ziyadi", "Ming Jin"]
year: 2026
doi: "10.48550/arxiv.2612.09388"
doi_type: arxiv-repository-doi
arxiv: "2612.09388v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09388"
latest_url: "https://arxiv.org/abs/2612.09388"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f"
datacite_json_sha256: "a00b782019ff327c5237fd08aeb3b3fb4213fc33dc072035207751aa698537ce"
arxiv_abs_html_sha256: "3050eea5176ea023f3a492a0bb616dac72f41cda1c8c3396204b7859d8b9ac8e"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Do LLM Agents Know When They Will Fail? Probing Trajectory-Level Outcome Signals in Interactive Decision-Making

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

- `Digest: December 8`; ledger line 256; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Do LLM Agents Know When They Will Fail? Probing Trajectory-Level Outcome Signals in Interactive Decision-Making** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Probes the residual stream of five models from two families (7B to 72B) on WebShop and ALFWorld trajectories, showing a centroid-difference probe predicts episode outcomes with AUROC 0.577 to 0.851 across all ten model-environment combinations while Layer-0 embeddings stay near chance and a five-part confound protocol rules out length, action identity, memorization, and difficulty. The signal emerges within the first three decision steps and follows a severity gradient, yet activation patching from successful trajectories into failing episodes never improves live reward, acting as a distributed summary rather than a steerable control variable. ([abstract](https://arxiv.org/abs/2612.09388))
- `Digest: December 8` relevance and boundary cell (verbatim): Demonstrates a critical dissociation between decodable internal failure representations and causal control in interactive agents, cautioning against equating linear probe decodability with steerable planning states. Abstract-only: omits per-model/environment AUROCs, exact patching layers and token windows, and trajectory sample counts. ([abstract](https://arxiv.org/abs/2612.09388))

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

- Current record page: https://arxiv.org/abs/2612.09388
- Versioned PDF: https://arxiv.org/pdf/2612.09388v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-05.xml` (SHA-256 `cd55f06b78e7af9c2f30bc757a690d16588a8d5f4b782a89fa2861942684743f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09388 (captured bytes SHA-256 `a00b782019ff327c5237fd08aeb3b3fb4213fc33dc072035207751aa698537ce`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09388.html` (SHA-256 `3050eea5176ea023f3a492a0bb616dac72f41cda1c8c3396204b7859d8b9ac8e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 256

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
