---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3926CEF20F38D1F0
title: "When Think-with-Image Meets Safety: What Determines Multimodal Jailbreak Robustness?"
authors: ["Yuan Tian", "Bing Hu", "Fang Wu", "Xiaomin Li", "Binghang Lu", "Neil Zhenqiang Gong"]
year: 2026
doi: "10.48550/arxiv.2605.27932"
doi_type: arxiv-repository-doi
arxiv: "2605.27932v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.27932"
latest_url: "https://arxiv.org/abs/2605.27932"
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
categories: ["cs.CV", "cs.AI", "cs.CL", "cs.CR", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d"
datacite_json_sha256: "a1b1d7a81c3873a48a22520a610c196e508d700cdb44c87065ed1f8f5cb8ef37"
arxiv_abs_html_sha256: "426ab2e2ab492ab1aaee722883af4ce0e3af2e8f88dde50eafe3c2514a5e0974"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# When Think-with-Image Meets Safety: What Determines Multimodal Jailbreak Robustness?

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

- `Digest: December 8`; ledger line 320; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **When Think-with-Image Meets Safety: What Determines Multimodal Jailbreak Robustness?** · P2
- `Digest: December 8` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Across multiple vision-language models, explicit image-tool invocation reduces multimodal jailbreak attack success rate by about 36% relative on average compared to other think-with-image paradigms, yet controlled prefixes show tool-protocol exposure alone recovers most of the gain without executing a tool. Representation analyses in two model families and activation interventions on one model link this behavior to a residual shift toward a safety-relevant direction, though informed query-rewriting attacks substantially weaken robustness. ([abstract](https://arxiv.org/abs/2605.27932))
- `Digest: December 8` relevance and boundary cell (verbatim): Disentangles genuine multimodal safety from superficial prompt-protocol effects in agentic VLM inference, pairing jailbreak evaluation with representation-level diagnostics. Abstract-only: omits VLM identities, jailbreak benchmark datasets, baseline and post-attack absolute ASR numbers, query-rewriting degradation magnitudes, and activation intervention effect sizes. ([abstract](https://arxiv.org/abs/2605.27932))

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

- Current record page: https://arxiv.org/abs/2605.27932
- Versioned PDF: https://arxiv.org/pdf/2605.27932v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-01.xml` (SHA-256 `0dbdeab5eb881d7a8a03f19d12a88f1aa064b34799ac262426ba33373164fd1d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.27932 (captured bytes SHA-256 `a1b1d7a81c3873a48a22520a610c196e508d700cdb44c87065ed1f8f5cb8ef37`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2605.27932.html` (SHA-256 `426ab2e2ab492ab1aaee722883af4ce0e3af2e8f88dde50eafe3c2514a5e0974`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 320

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
