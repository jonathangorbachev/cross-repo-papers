---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E2B5D56290E72D5A
title: "Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents"
authors: ["Jingdong Zhang", "Jionghao Wang", "Zhengming Yu", "Yancheng Cai", "Wei Chow", "Chris Choy", "Zhiyang Dou", "Hang Hua", "Jiachen Li", "Zhixuan Liu", "Chen Wang", "Songlin Wei", "Siyuan Yang", "Yu Yuan", "Xiaohang Zhan", "Yucheng Zhang", "Shuhong Zheng", "Xin Li", "Lingjie Liu", "Wojciech Matusik", "Zhengzhong Tu", "Wenping Wang"]
year: 2026
doi: "10.48550/arxiv.2611.08946"
doi_type: arxiv-repository-doi
arxiv: "2611.08946v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08946"
latest_url: "https://arxiv.org/abs/2611.08946"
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
categories: ["cs.AI", "cs.CV", "cs.RO"]
primary_category: "cs.AI"
digest_date: 2026-11-09
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "89503f6e35c3acf09257dba57dac077c0039b8794efafd33dfdd21b77d6c12a7"
arxiv_abs_html_sha256: "701af83f175f4021bad3df3ff921793f999d3688835b1972bae84df279b20fe5"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents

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

- `Digest: November 9`; ledger line 446; section: Safety, alignment, and other standing foundations; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Flex-RSI: Benchmarking Recursive Self-Improvement of Frontier Agents** · P3
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Flex-RSI benchmarks recursive self-improvement of agents on vision and robotics tasks under a fixed budget: in each round an executor improves the task solution, which is kept only if it scores higher on held-out validation, and an improver then revises the harness, including the executor and itself. Evaluating closed-source and open-weight models across perception, reasoning, robot action, 3D reconstruction, visual creation and infrastructure, the paper finds that self-improvement helps most when the agent builds its own solution, that feedback recording only success or failure holds back open-weight models, and that editing the harness itself contributes to the gains. ([abstract](https://arxiv.org/abs/2611.08946))
- `Digest: November 9` relevance and boundary cell (verbatim): The unit of improvement is the agent harness rather than the weights, which is the same object a 9D agent would have to change if its memory or tool policy were to improve from its own task experience. Abstract-only: the abstract reports no effect sizes, budget accounting or safety measurement, so it cannot establish that harness self-editing is bounded, auditable or beneficial outside the benchmark's hidden test. ([abstract](https://arxiv.org/abs/2611.08946))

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

- Current record page: https://arxiv.org/abs/2611.08946
- Versioned PDF: https://arxiv.org/pdf/2611.08946v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08946 (captured bytes SHA-256 `89503f6e35c3acf09257dba57dac077c0039b8794efafd33dfdd21b77d6c12a7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 446

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

