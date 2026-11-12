---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D7AAB33784DCEEAB
title: "Review the Episodes, Refine the Lessons: Simple Memory Evolution for Embodied Agents"
authors: ["Yifei Yao", "Yude Zou", "Xing Gao", "Guanbo Jiao", "Yukai Wang", "Jianming Ma", "Weinan Zhang", "Chunhua Shen"]
year: 2026
doi: "10.48550/arxiv.2611.11509"
doi_type: arxiv-repository-doi
arxiv: "2611.11509v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11509"
latest_url: "https://arxiv.org/abs/2611.11509"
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
categories: ["cs.RO", "cs.AI", "cs.LG"]
primary_category: "cs.RO"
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
arxiv_api_bytes_sha256: "ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45"
datacite_json_sha256: "2227af484d90671681c8c5805a62c48fb15f3b1afa987fa17515d6f12f3ab450"
arxiv_abs_html_sha256: "5501e69d54c6db6413fe69361e09029b60a3ffedfca78cc2494b6458bf7011a6"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Review the Episodes, Refine the Lessons: Simple Memory Evolution for Embodied Agents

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

- `Digest: November 10`; ledger line 236; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Review the Episodes, Refine the Lessons: Simple Memory Evolution for Embodied Agents** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): SimplEvo gives a frontier MLLM a task memory written once from a single demonstration and a bounded working memory built on training episodes only and refined after each episode with lessons on procedure, completion and recovery, with both memories fixed at test time and no weight updates. The authors report that on EBench it raises GPT-6-Astra's success rate from 46.7% to 81.7%, tops the RoboDojo leaderboard at 69.63% success rate and a score of 75.32, matches memories that also store past visual frames using fewer tokens, generalizes to unseen layouts, and transfers the working memory unchanged to weaker MLLMs. ([abstract](https://arxiv.org/abs/2611.11509))
- `Digest: November 10` relevance and boundary cell (verbatim): This is close to a direct comparator for the 9D memory program: frozen weights, self-written text memory, a strict train-test split, and an explicit test of whether the working memory transfers to another model. Abstract-only: the gains are the authors' own benchmark success rates, and with no episode counts, seeds or ablation that removes the refinement step, consolidation is not established as the cause rather than the larger prompt context. ([abstract](https://arxiv.org/abs/2611.11509))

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

- Current record page: https://arxiv.org/abs/2611.11509
- Versioned PDF: https://arxiv.org/pdf/2611.11509v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-23.xml` (SHA-256 `ba2d30e8ab219e4164c38fbb2c159c61cdada4e672f6f747a21ade491e4afc45`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11509 (captured bytes SHA-256 `2227af484d90671681c8c5805a62c48fb15f3b1afa987fa17515d6f12f3ab450`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 236

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

