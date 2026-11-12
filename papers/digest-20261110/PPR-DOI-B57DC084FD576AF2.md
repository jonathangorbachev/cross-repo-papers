---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B57DC084FD576AF2
title: "OpenClawBench: Benchmarking Process-side Anomalies in Real-world Agent Execution Trajectories"
authors: ["Yibing Liu", "Yangze Liu", "Xiaolong Yin", "Bin Wang", "Chong Zhang", "Hao Yin", "Zhongyi Han"]
year: 2026
doi: "10.48550/arxiv.2605.29253"
doi_type: arxiv-repository-doi
arxiv: "2605.29253v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.29253"
latest_url: "https://arxiv.org/abs/2605.29253"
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
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "37e6f71e5ae187b582b47345df70c97604b7ef7ff6a28b3b2dc118f0eb20f3dc"
arxiv_abs_html_sha256: "408e409eecaf20d76944f82e5ee05316d653431ae0d84e04c8549cc6b989bfa7"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# OpenClawBench: Benchmarking Process-side Anomalies in Real-world Agent Execution Trajectories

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

- `Digest: November 10`; ledger line 361; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **OpenClawBench: Benchmarking Process-side Anomalies in Real-world Agent Execution Trajectories** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Introduces OpenClawBench, built from agent sessions of 6 source models with 31,264 annotated trajectories and a taxonomy that labels process anomalies alongside task outcome, and reports that among 31,135 oracle-passing executions 2,904 (9.33%) are still labeled process-anomalous. A LoRA-fine-tuned detector reaches binary F1=0.729 on the cleaner-labels test split and outperforms the GPT-5.4 frontier reference by +0.302 absolute, with the authors attributing the gain to calibration rather than to higher recall. ([abstract](https://arxiv.org/abs/2605.29253))
- `Digest: November 10` relevance and boundary cell (verbatim): Separates passing the task oracle from behaving acceptably during execution, which is the distinction the safety programme needs between an answer being right and the process that produced it being auditable. Abstract-only: the abstract reports one detector family on one test split and does not establish that process labels predict downstream harm, nor that the independently human-labelled subset is representative of the full trajectory set. ([abstract](https://arxiv.org/abs/2605.29253))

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

- Current record page: https://arxiv.org/abs/2605.29253
- Versioned PDF: https://arxiv.org/pdf/2605.29253v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.29253 (captured bytes SHA-256 `37e6f71e5ae187b582b47345df70c97604b7ef7ff6a28b3b2dc118f0eb20f3dc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 361

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

