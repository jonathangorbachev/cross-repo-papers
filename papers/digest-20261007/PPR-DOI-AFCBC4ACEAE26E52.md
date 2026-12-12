---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AFCBC4ACEAE26E52
title: "Honesty over Accuracy: Trustworthy Language Models through Reinforced Hesitation"
authors: ["Mohamad Amin Mohamadi", "Tianhao Wang", "Zhiyuan Li"]
year: 2025
doi: "10.48550/arxiv.2511.11500"
doi_type: arxiv-repository-doi
arxiv: "2511.11500v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2511.11500"
latest_url: "https://arxiv.org/abs/2511.11500"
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
digest_date: October 7
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "8572370202405780fc0bacdbe17e71a9324854033d41af8d47e0e887855916b1"
arxiv_abs_html_sha256: "b4659f6ef1193ed2ce645e8cde02d131dcf8c287e47e44ded7b5c1be5ae696d2"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Honesty over Accuracy: Trustworthy Language Models through Reinforced Hesitation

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

- `Digest: October 7`; ledger line 496; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Honesty over Accuracy: Trustworthy Language Models through Reinforced Hesitation** · P2 †
- `Digest: October 7` status/evidence cell (verbatim): Revision; v3; abstract
- `Digest: October 7` finding cell (verbatim): The authors report that frontier models on GSM8K, MedQA and GPQA almost never abstain despite explicit warnings of severe penalties, and propose Reinforced Hesitation, a ternary RLVR reward (+1 correct, 0 abstention, -λ error) whose penalty sweep produces distinct models along a Pareto frontier from aggressive answerers to conservative abstainers, with the frontier holding on MATH Levels 4-5 and transferring to an unseen medical QA dataset. Two inference strategies that exploit abstention as a coordination signal, cascading and self-cascading, are reported to outperform majority voting at lower computational cost. ([abstract](https://arxiv.org/abs/2511.11500))
- `Digest: October 7` relevance and boundary cell (verbatim): It matters to the safety program as evidence about abstention and reward design under RL, including the claim that prompts cannot override training that rewards any answer over no answer. Abstract-only: model identities, dataset sizes, calibration measures and penalty values are unstated, and the evaluations are benchmark QA rather than deployment monitoring, so operational validity and durability of the calibrated honesty are not established. ([abstract](https://arxiv.org/abs/2511.11500))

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

- Current record page: https://arxiv.org/abs/2511.11500
- Versioned PDF: https://arxiv.org/pdf/2511.11500v3
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2511.11500 (captured bytes SHA-256 `8572370202405780fc0bacdbe17e71a9324854033d41af8d47e0e887855916b1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 496

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

