---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9079B9D3B8D11CEB
title: "RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments"
authors: ["Zhiqin Yang", "Chenxin Li", "Xiaomeng Hu", "Yibin Liu", "Weidong Huang", "Jiankai Sun", "Haitao Li", "Zijian Wu", "Yuzhi Huang", "Fanding Huang", "Hanwen Sun", "Jiashun Liu", "Jingqi Tong", "Mingxin Huang", "Shaoli Hu", "Shijue Huang", "Tianyi Bai", "Xinyuan Wang", "Yunlong Lin", "Zhengyang Tang", "Zhexin Zhang", "Zhuo Chen", "Xierui Song", "Juntao Dai", "Boyuan Chen", "Jiaming Ji", "Fangneng Zhan", "Mengkang Hu", "Wei Xue", "Yonggang Zhang", "Han Hu", "Tsung-Yi Ho", "Yike Guo"]
year: 2026
doi: "10.48550/arxiv.2610.10409"
doi_type: arxiv-repository-doi
arxiv: "2610.10409v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10409"
latest_url: "https://arxiv.org/abs/2610.10409"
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
categories: ["cs.RO", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "a2fb41fff952c6ebd54d80814c0acf0b8fffebe4b42896aa75ed79ed3958df1f"
arxiv_abs_html_sha256: "5b433756324f1a666a3ee72abc286c8394fea9194798d04cfbe0cf1a120ccd48"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments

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

- `Digest: October 7–8`; ledger line 355; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **RobotWorld: Benchmarking Multimodal Agents for Robot Use Across Diverse Tasks and Embodiments** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): RobotWorld is a simulation testbed of 84 tasks spanning manipulation, mobile manipulation, locomotion, driving, and aerial control, with explicit interaction budgets and executable success checks, used to evaluate multimodal agents that turn instructions and observations into physical task execution through robot interfaces. By analysing task outcomes alongside execution traces, the authors report that current agents construct sophisticated perception and control workflows yet fail to compose them into successful behaviour, and that transfer differs across models: Astra succeeds more often on spatial and constrained-contact goals whereas Opus 5.5 succeeds more often on continuous-balance and timed-interaction goals. ([abstract](https://arxiv.org/abs/2610.10409))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: RobotWorld is a comparator benchmark for embodied agents that reports which digital capabilities transfer to the physical world, adjacent to the 9D robot programs. Abstract-only: it gives no per-task success rates or causal link to training data, so it cannot establish which demonstration data or curation would close the gaps. ([abstract](https://arxiv.org/abs/2610.10409))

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

- Current record page: https://arxiv.org/abs/2610.10409
- Versioned PDF: https://arxiv.org/pdf/2610.10409v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10409 (captured bytes SHA-256 `a2fb41fff952c6ebd54d80814c0acf0b8fffebe4b42896aa75ed79ed3958df1f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 355

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

