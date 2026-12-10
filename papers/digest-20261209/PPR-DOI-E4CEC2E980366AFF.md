---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E4CEC2E980366AFF
title: "Do Empathy Rewards Reflect Real Users?"
authors: ["Xinche Zhang", "Runmin Gan", "Shanghong Xie", "Zhiyuan Ma", "Sen Song"]
year: 2026
doi: "10.48550/arxiv.2612.12758"
doi_type: arxiv-repository-doi
arxiv: "2612.12758v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12758"
latest_url: "https://arxiv.org/abs/2612.12758"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-09
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "9de51908be5ccebc778912d41208f23f78726482d88b3ab2fc6f53a23f063490"
arxiv_abs_html_sha256: "959cab0d8f9acc9956292cd5949150e02fba072feb0fea8f310dc0d1d48565cf"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Do Empathy Rewards Reflect Real Users?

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

- `Digest: December 9`; ledger line 213; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Do Empathy Rewards Reflect Real Users?** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Evaluating 3,946 user-distress conversations and 29 GRPO runs of one model on ten rewards and three controls, a counseling reward ranks replies at chance within strata of similar situations while driving question-asking to 42-93% on English contexts (versus base model 9.3% and 5-12% for WildReward-4B, a random reward, and a choice model fitted to PRISM and Arena choices). Replies to non-English users switch to English under the counseling reward and leave the user's script in some seeds of two judges, while a base-model selection differential recovers most directions retrospectively but does no better prospectively than a random-reward guess and misses effect sizes. ([abstract](https://arxiv.org/abs/2612.12758))
- `Digest: December 9` relevance and boundary cell (verbatim): Crucial post-training and safety diagnostic showing group-relative RL amplifies spurious reward artifacts when reward models distinguish situations rather than same-context user reactions. Abstract-only: omits the base model identity, user-feedback reward details and overlap magnitude, seed counts, and per-reward metrics across all ten rewards and three controls. ([abstract](https://arxiv.org/abs/2612.12758))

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

- Current record page: https://arxiv.org/abs/2612.12758
- Versioned PDF: https://arxiv.org/pdf/2612.12758v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12758 (captured bytes SHA-256 `9de51908be5ccebc778912d41208f23f78726482d88b3ab2fc6f53a23f063490`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12758.html` (SHA-256 `959cab0d8f9acc9956292cd5949150e02fba072feb0fea8f310dc0d1d48565cf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 213

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
