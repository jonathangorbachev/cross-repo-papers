---
type: paper
provenance: external-literature
paper_id: PPR-DOI-80565FAB1D59B65A
title: "Open-HumanWAM: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models"
authors: ["Juncheng Ma", "Jiaxin Li", "Jiankai Tu", "Bo Liang", "Guodong Lv", "Yufan Deng", "Junzhe Tang", "Liangzhu Yang", "Chen Bian", "Shukai Gong", "Ye Huang", "Yintianrun Zhang", "Zicong Cao", "Baohao Zhu", "Jianxin Bi", "Tengfei Yan", "Yinyuan Zhang", "Kewei Zhang", "Xinglong Chen", "Kaiqi Chen", "Duomin Wang", "Xiaotian Tang", "Liang Tan", "Li Li", "Yuan Xu", "Haosen Yang", "Yuqi Wang", "Jingfei Xia", "Songyan Huang", "Zhiyang Dou", "Zhen Dong", "Enze Xie", "Wojciech Matusik", "Tat-Seng Chua", "Daquan Zhou"]
year: 2026
doi: "10.48550/arxiv.2611.06817"
doi_type: arxiv-repository-doi
arxiv: "2611.06817v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.06817"
latest_url: "https://arxiv.org/abs/2611.06817"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-11-09
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: Cross-list
digest_version_cell: v2
digest_priority: P1
digest_dagger: true
digest_listing: Mon listing
digest_prior_coverage_flag: true
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a"
datacite_json_sha256: "eacac9c5e4c7729651df4a1e671e31d49532cb64d4cd6f4d84bc17159d6aec98"
arxiv_abs_html_sha256: "d0f41eac90efd580ecceb9e632d6fc04792698efb9e4b369dd943f40159c564d"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Open-HumanWAM: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models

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

- `Digest: November 9`; ledger line 264; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 9` paper/priority cell (verbatim): **Open-HumanWAM: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models** · P1 †
- `Digest: November 9` status/evidence cell (verbatim): Cross-list; v2; abstract; Mon listing; prior digest; prior search
- `Digest: November 9` finding cell (verbatim): Open-HumanWAM releases a curated 50,000-hour egocentric video corpus annotated with hand motion and natural language, and reports an empirical log-linear scaling law linking pretraining data hours to downstream robot success. HumanWAM-Vanilla, pretrained only on 50k hours of egocentric human video, reaches 92.08% on RoboTwin 2.0 Clean2Clean and 68.88% on Clean2Random after robot post-training, while joint human-robot pretraining with HumanWAM-Goal reaches 92.70% and 84.60% on the same settings. ([abstract](https://arxiv.org/abs/2611.06817))
- `Digest: November 9` relevance and boundary cell (verbatim): A measured hours-to-success scaling relation for egocentric human video is directly usable as a data-budget prior, and the gap between video-only and hybrid pretraining speaks to how 9D should value human versus robot demonstrations. Abstract-only: the scaling law is empirical and the abstract reports no fitted exponents, no confidence intervals, no seed count and no compute-matched comparison with robot-only pretraining. ([abstract](https://arxiv.org/abs/2611.06817))

Also listed in the November 11 digest (same identity; the note lives in the November 9 collection):

- `Digest: November 11`; ledger line 217; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Open-HumanWAM: An Open Recipe for Scaling Human and Robot Experience for Embodied Foundation Models** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): Open-HumanWAM releases a curated 50,000-hour egocentric video corpus with hand-motion and language annotation and reports an empirical log-linear scaling law linking pretraining data hours to downstream robot success rates through closed-loop simulation evaluation. HumanWAM-Vanilla, pretrained only on the 50k hours, reaches 92.08% success on RoboTwin 2.0 Clean2Clean and 68.88% on Clean2Random after robot post-training, and the joint human-robot HumanWAM-Goal reaches 92.70% and 84.60% on the same two settings. ([abstract](https://arxiv.org/abs/2611.06817))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct comparator for 9D's data-value work in robotics, because it states a data-hours-to-success relation rather than a single-budget result and releases the corpus and pipelines. Abstract-only: the abstract reports no fit statistics for the scaling law, no matched-compute comparison against robot-only pretraining at equal hours, and no separation of curation effects from the added human data volume. ([abstract](https://arxiv.org/abs/2611.06817))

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

- Current record page: https://arxiv.org/abs/2611.06817
- Versioned PDF: https://arxiv.org/pdf/2611.06817v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-12.xml` (SHA-256 `d541cf176e9f4e7c642b8c476b9a2a007b0bac21d2a8769bf2d17a5bc459ac8a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.06817 (captured bytes SHA-256 `eacac9c5e4c7729651df4a1e671e31d49532cb64d4cd6f4d84bc17159d6aec98`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 264 (and 217 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

