---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E0E2F78D1A074FD8
title: "CoTrace: Data Recipes for Training Terminal Agents with Harness-Model Co-Evolution"
authors: ["Jixuan Chen", "Jiaxin Zhang", "Qinyuan Ye", "Yada Pruksachatkun", "Haoxiang Zhang", "Jingming Zhuo", "Yifan Zhang", "Yutong Dai", "Juntao Tan", "Xiangyu Peng", "Silvio Savarese", "Zeyuan Chen", "Lianhui Qin", "Chien-Sheng Wu"]
year: 2026
doi: "10.48550/arxiv.2610.10426"
doi_type: arxiv-repository-doi
arxiv: "2610.10426v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10426"
latest_url: "https://arxiv.org/abs/2610.10426"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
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
datacite_json_sha256: "472ba2effe2e4a544c480ba5a48ef6dab595e83aa23b2c3f72bf4c454fa4e2cf"
arxiv_abs_html_sha256: "13309ad0c17c4db912b2b63b920616f1193fd8c0add849c442cbd0b014c921b1"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# CoTrace: Data Recipes for Training Terminal Agents with Harness-Model Co-Evolution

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

- `Digest: October 7–8`; ledger line 411; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **CoTrace: Data Recipes for Training Terminal Agents with Harness-Model Co-Evolution** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): CoTrace is a harness-aware data recipe that governs trajectory routing, provenance matching, and curriculum refresh, conditioning policy training on verified rollouts matched to the adopted runtime; on the Tmax promotion split it advances Qwen3.5-9B from 78 to 88 solved tasks under supervised fine-tuning while an online reinforcement variant reaches 90. The authors report that a compact harness-matched corpus produces steady model gains at substantially lower compute than much larger corpora pooled across sibling harnesses, and that out-of-distribution transfer on Terminal-Bench 2.1 and SWE-bench Lite depends on harness compatibility. ([abstract](https://arxiv.org/abs/2610.10426))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: it supports the 9D data-learnability claim that a datapoint's value depends on the learner/environment state (here the runtime harness), with an explicit lower-compute matched-corpus comparison. Abstract-only: it reports no per-trajectory value estimates or signed harm, and the evidence is from terminal-agent benchmarks rather than a robot or the CELL memory program. ([abstract](https://arxiv.org/abs/2610.10426))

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

- Current record page: https://arxiv.org/abs/2610.10426
- Versioned PDF: https://arxiv.org/pdf/2610.10426v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10426 (captured bytes SHA-256 `472ba2effe2e4a544c480ba5a48ef6dab595e83aa23b2c3f72bf4c454fa4e2cf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 411

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

