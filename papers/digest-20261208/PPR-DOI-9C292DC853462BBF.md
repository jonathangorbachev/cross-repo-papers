---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9C292DC853462BBF
title: "Detection Is Not Protection: What Public Audits Certify After LLM Reranking"
authors: ["Zhen Zhang", "Yanliang Huang", "Wenyuan Wu", "Peng Xie", "Amr Alanwar"]
year: 2026
doi: "10.48550/arxiv.2612.11532"
doi_type: arxiv-repository-doi
arxiv: "2612.11532v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11532"
latest_url: "https://arxiv.org/abs/2612.11532"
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
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "e16ff368d6b414677ef2786433cef3247374be5f822e0ee56da432cb20707d38"
arxiv_abs_html_sha256: "6d8add84ac4ee46eca1aa78e80f40087a9ea83a3c69e2ac5427dc04607ca9286"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Detection Is Not Protection: What Public Audits Certify After LLM Reranking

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

- `Digest: December 8`; ledger line 334; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Detection Is Not Protection: What Public Audits Certify After LLM Reranking** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): On fixed candidate pools, the authors prove that the worst-case correctness floor of an LLM reranker passing a public aggregate-statistics audit can be zero even as AUROC approaches one, computable via min-cost flow. Across 60 held-out batches (12 generator-task units across four generators and three tasks), a test-label-free batch optimizer inside a 60-coordinate 95% acceptance region passes all 60 batches while losing a median 7.2 correctness points (mean-drop 95% CI 3.9-8.9), and a stateful one-prompt-at-a-time selector also passes all 60 compared with 0 and 13 for frozen rules. ([abstract](https://arxiv.org/abs/2612.11532))
- `Digest: December 8` relevance and boundary cell (verbatim): Sharp diagnostic for safety auditing and post-training inference selection, showing aggregate-statistic and cross-prompt fingerprint checks do not prevent adaptive correctness degradation. Abstract-only: restricted to fixed candidate pools and omits generator/task identities, baseline correctness levels, and live-API or human-value evaluations. ([abstract](https://arxiv.org/abs/2612.11532))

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

- Current record page: https://arxiv.org/abs/2612.11532
- Versioned PDF: https://arxiv.org/pdf/2612.11532v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11532 (captured bytes SHA-256 `e16ff368d6b414677ef2786433cef3247374be5f822e0ee56da432cb20707d38`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11532.html` (SHA-256 `6d8add84ac4ee46eca1aa78e80f40087a9ea83a3c69e2ac5427dc04607ca9286`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 334

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
