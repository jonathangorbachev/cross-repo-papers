---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CD0DBA41F8CB855F
title: "Mitigating Agentic Deception via Evaluation-Side Partially Observable Games"
authors: ["Hanxiao Li", "Shutong Liu", "Yongjia Ma", "Jiaming Ji", "Juntao Dai", "Shuning Zhang", "Kejian Shi", "Kai Chen", "Pu Feng", "Yuqing Ma", "Qi Dou", "Yaodong Yang", "Xianglong Liu", "Simin Li"]
year: 2026
doi: "10.48550/arxiv.2611.12835"
doi_type: arxiv-repository-doi
arxiv: "2611.12835v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.12835"
latest_url: "https://arxiv.org/abs/2611.12835"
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
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771"
datacite_json_sha256: "b3b87c7f165ef1f208f136e32bbd045120f6de2201ab0dafa2a99d532294381a"
arxiv_abs_html_sha256: "7b8db086837983933c7b0f0b412d9fd7e1859cd60e976229a9ecd7b74bb6cf57"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Mitigating Agentic Deception via Evaluation-Side Partially Observable Games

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

- `Digest: November 10`; ledger line 491; section: Safety, alignment, and other standing foundations; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Mitigating Agentic Deception via Evaluation-Side Partially Observable Games** · P2
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): The paper formulates deception mitigation as an evaluation-side partially observable extensive-form game in which an agent maximizes reward, a monitor minimizes the agent's payoff by exposing deception from the full interaction trajectory, and a fixed verifier converts the monitor's claims into penalties, with a subgame-perfect oversight equilibrium proved to exist in finite games. With Gemma3-4B-IT and Qwen3-4B/8B on Agentic Role-Playing, SearchQA and WebShop it reports gains of 26.0% in deception mitigation and up to 39.8% in task success over the strongest baselines. ([abstract](https://arxiv.org/abs/2611.12835))
- `Digest: November 10` relevance and boundary cell (verbatim): Abstract-only: the guarantee needs a perfect verifier or errors that do not reverse the ranking of monitor actions, and the abstract gives no estimate of how often that condition holds in the experiments. It is the most decision-shaped safety result here for 9D, because it makes the monitor's information and the verifier's accuracy part of the game rather than an after-the-fact score. ([abstract](https://arxiv.org/abs/2611.12835))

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

- Current record page: https://arxiv.org/abs/2611.12835
- Versioned PDF: https://arxiv.org/pdf/2611.12835v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-26.xml` (SHA-256 `de3a418adb5f5956a3c4e5953ef22e1bc83cfa4066fd6ac3170ffe305815c771`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.12835 (captured bytes SHA-256 `b3b87c7f165ef1f208f136e32bbd045120f6de2201ab0dafa2a99d532294381a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 491

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

