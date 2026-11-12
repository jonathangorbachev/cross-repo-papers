---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2C3E7CCC61BA24D6
title: "Correct Answers from Insufficient Histories: A Controlled Study of Agent Memory Evaluation"
authors: ["Quan Xue", "Zerui Yang", "Chaorui Zhang", "Haolin Ruan", "Xueyan Niu", "Xuanyu Zheng", "Xiyuan Wang", "Weixi Zhang", "Wei Han", "Bo Bai"]
year: 2026
doi: "10.48550/arxiv.2611.11840"
doi_type: arxiv-repository-doi
arxiv: "2611.11840v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11840"
latest_url: "https://arxiv.org/abs/2611.11840"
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
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "33266c0200236b77e081dde83ed3ec85e0f91aa025aee4a5503966d00d5187f1"
arxiv_abs_html_sha256: "8e5a2afd390adaf3524fc4c438d9ef0aac4d7d69f5394677d62b73f54a88bebe"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Correct Answers from Insufficient Histories: A Controlled Study of Agent Memory Evaluation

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

- `Digest: November 10`; ledger line 239; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Correct Answers from Insufficient Histories: A Controlled Study of Agent Memory Evaluation** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Using executable device logs, the authors separate reference agreement from certified evidence sufficiency, where an instance is insufficient when two legal histories produce byte-identical visible contexts with different answers, and from context-appropriate behavior. On 80 confirmation histories Qwen3-32B matches 87 hidden references among 203 insufficient raw-prefix instances while abstaining appropriately only seven times, a fixed-input DeepSeek-V4-Flash replication matches 85 and abstains on 21 of the same 203, and the estimated appropriateness effect of the compact CSV condition remains inconclusive at +3.16 percentage points for Qwen and +2.46 for DeepSeek, with clustered 95% intervals that fail to exclude zero. ([abstract](https://arxiv.org/abs/2611.11840))
- `Digest: November 10` relevance and boundary cell (verbatim): It is a direct methodological warning for any memory benchmark: matching the reference answer can happen when the visible history does not determine it, so sufficiency needs a certified construction rather than a held-out score. Abstract-only: the study covers two hosted reader configurations on one device-log task, the compact CSV effect is inconclusive by the authors' own intervals, and it is not established that the deterministic baseline scales beyond constructed cases. ([abstract](https://arxiv.org/abs/2611.11840))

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

- Current record page: https://arxiv.org/abs/2611.11840
- Versioned PDF: https://arxiv.org/pdf/2611.11840v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11840 (captured bytes SHA-256 `33266c0200236b77e081dde83ed3ec85e0f91aa025aee4a5503966d00d5187f1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 239

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

