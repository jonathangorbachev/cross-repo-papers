---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C0CD6DD78B5C4FCC
title: "WorldBridge: Bridging Video and Action for Task Generalization in World Action Models"
authors: ["Jun Cen", "Yubo Guo", "Hao Li", "Liangkai Li", "Yaoxu Lyu", "Meng Wei", "Zeqi Xiao", "Sizhe Yang", "Yuqiang Yang", "Yifan Ye", "Shanghang Zhang", "Duo Zheng"]
year: 2026
doi: "10.48550/arxiv.2610.40748"
doi_type: arxiv-repository-doi
arxiv: "2610.40748v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2610.40748"
latest_url: "https://arxiv.org/abs/2610.40748"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892"
datacite_json_sha256: "d62a33caf73db8b3a8f4a32ca708c17bcf4615e79bf1de931b745ccf3db25546"
arxiv_abs_html_sha256: "7a8e4544ff21c068a64d571515c0bf4398988f72b7e59b9bac9d9db8afbded2f"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# WorldBridge: Bridging Video and Action for Task Generalization in World Action Models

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

- `Digest: November 9`; ledger line 263; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **WorldBridge: Bridging Video and Action for Task Generalization in World Action Models** · P1
- `Digest: November 9` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing; prior digest; prior search
- `Digest: November 9` finding cell (verbatim): Varying supervision for tasks outside an initial training set, the authors find that in-distribution video-action supervision alone gives 25.07% success on out-of-distribution RoboTwin 2.0 tasks, adding videos without action labels raises it to 55.90%, and one action-labeled demonstration per task raises it to 70.70%. WorldBridge, a world-action model with separate video and action experts joined by structured attention and joint flow matching, then reports 96.23% on the RoboTwin 2.0 full-data setting, 80.9% on clean to random, 82.8% on RoboCasa GR1 TableTop and 57.6% on DOMINO Level-1. ([abstract](https://arxiv.org/abs/2610.40748))
- `Digest: November 9` relevance and boundary cell (verbatim): The supervision ablation is direct evidence that video coverage and sparse action labels buy different parts of task transfer, which is the data-mixture question 9D faces when curating robot demonstrations. Abstract-only: the benchmarks are the authors' own configuration and the abstract reports no seed count, no compute or parameter match against the compared methods and no per-task breakdown behind the headline success rates. ([abstract](https://arxiv.org/abs/2610.40748))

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

- Current record page: https://arxiv.org/abs/2610.40748
- Versioned PDF: https://arxiv.org/pdf/2610.40748v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-11.xml` (SHA-256 `f2fdaca68c5c1ff01639e01b3ea7d3ea21bf88d879ac98f9ac1c7fc060897892`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.40748 (captured bytes SHA-256 `d62a33caf73db8b3a8f4a32ca708c17bcf4615e79bf1de931b745ccf3db25546`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 263

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

