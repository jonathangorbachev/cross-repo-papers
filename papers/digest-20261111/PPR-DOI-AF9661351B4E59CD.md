---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AF9661351B4E59CD
title: "LaST0.5: A Generalist World Action Model with Interaction-Centric Latent Reasoning"
authors: ["Xuheng Zhang", "Yiming Zhang", "Jialin Gao", "Hao Chen", "Jiaming Liu", "Ji Li", "Runzhong Huang", "Yinxi Wang", "Chenyang Gu", "Zihan Yang", "Yaowei Liu", "Zhonghao Yan", "Ziyu Guo", "Renrui Zhang", "Peng Jia", "Pheng-Ann Heng", "Shanghang Zhang"]
year: 2026
doi: "10.48550/arxiv.2611.14048"
doi_type: arxiv-repository-doi
arxiv: "2611.14048v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14048"
latest_url: "https://arxiv.org/abs/2611.14048"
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
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af"
datacite_json_sha256: "8637bd3c44e64baa9ad56d1fd7e2a7161c65296ae81161b48afca1386bd791c4"
arxiv_abs_html_sha256: "b567566c930839bbb42d4e43764a2b98990f58fb280c605c62e7d66b6cb6932a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# LaST0.5: A Generalist World Action Model with Interaction-Centric Latent Reasoning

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

- `Digest: November 11`; ledger line 234; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **LaST0.5: A Generalist World Action Model with Interaction-Centric Latent Reasoning** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Introduces LaST0.5, a world action model that learns a compact interaction-centric latent space under supervision from visual interaction cues and instantiates it as a latent expert between the world expert and the action expert in a Mixture-of-Transformers, with adaptive world-to-action transfer from jointly predicting future representations and progress values. It is pretrained on a robotic data corpus of over 14k hours and reports 99.5% on LIBERO, state-of-the-art results on ten evaluated RLBench tasks and long-horizon real-world manipulation and dexterous manipulation. ([abstract](https://arxiv.org/abs/2611.14048))
- `Digest: November 11` relevance and boundary cell (verbatim): A direct comparator for the 9D interest in world-action models: the claim is that a latent level aligned to robot-object interaction beats global scene features for manipulation. Abstract-only: no baseline is paired with a number, no real-world trial count is reported, and the 99.5% LIBERO figure comes without a compute-matched comparison in the abstract. ([abstract](https://arxiv.org/abs/2611.14048))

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

- Current record page: https://arxiv.org/abs/2611.14048
- Versioned PDF: https://arxiv.org/pdf/2611.14048v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-30.xml` (SHA-256 `ea11a7980c60835537f6e4809d037c2adbe697acc8db85b1f5a7ddb0b6de20af`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14048 (captured bytes SHA-256 `8637bd3c44e64baa9ad56d1fd7e2a7161c65296ae81161b48afca1386bd791c4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 234

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

