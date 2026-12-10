---
type: paper
provenance: external-literature
paper_id: PPR-DOI-21DBFDBD8E4EE7ED
title: "What Single-Prompt Accuracy Misses: A Multi-Variant Reliability Audit of Language Models"
authors: ["Ranit Karmakar", "Jayita Chatterjee"]
year: 2026
doi: "10.48550/arxiv.2605.02038"
doi_type: arxiv-repository-doi
arxiv: "2605.02038v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.02038"
latest_url: "https://arxiv.org/abs/2605.02038"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-03
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b"
datacite_json_sha256: "9e0f6dce092d824e0866201a5e247cdc0659f053cbeb338e4f79185787a338c3"
arxiv_abs_html_sha256: "dca5323c62758f1f3a17ce97dd1db9aa888f8bd65bdbe650cff4c90c03d93041"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# What Single-Prompt Accuracy Misses: A Multi-Variant Reliability Audit of Language Models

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

- `Digest: November 30–December 3`; ledger line 568; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **What Single-Prompt Accuracy Misses: A Multi-Variant Reliability Audit of Language Models** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Audits a 15-model open-weight corpus—focusing on 10 instruct models across five benchmarks and five prompt variants—for accuracy, calibration, verbal parseability, and prompt spread. Switching token Expected Calibration Error from raw to label-set-normalised shifts per-cell calibration by 0.149 on average, pairing CoT with a first-character evaluator on ARC-Challenge drops apparent accuracy by 72-88% across all five primary models (93.8% and 102.7% recovered by repair), and size-to-prompt-spread correlations span -0.244 to 0.474. ([abstract](https://arxiv.org/abs/2605.02038))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): High-value evaluation hygiene study for broad ML and safety auditing, proving evaluator parsing, calibration definitions, and prompt phrasing can dominate measured reliability in small LMs. Abstract-only: omits the exact 15 model names, remaining benchmark identities, per-model accuracy tables, and exact verbal overconfidence gaps. ([abstract](https://arxiv.org/abs/2605.02038))

Also listed in the December 4 digest (same identity; the note lives in the November 30–December 3 collection):

- `Digest: December 4`; ledger line 270; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **What Single-Prompt Accuracy Misses: A Multi-Variant Reliability Audit of Language Models** · P1
- `Digest: December 4` status/evidence cell (verbatim): Revision; v3; abstract; Fri listing; prior digest
- `Digest: December 4` finding cell (verbatim): Audits a 15-model open-weight corpus (main analyses on 10 instruct models across five benchmarks and five prompt variants), finding that switching token ECE from a raw to a label-set-normalised definition changes per-cell calibration by a mean absolute 0.149 and pairing chain-of-thought prompts with a first-character evaluator on ARC-Challenge cuts apparent accuracy by 72-88% across all five primary models (with two independent repair procedures recovering 93.8% and 102.7% of the lost performance). On MMLU-Pro, primary models verbally report confidence substantially above both accuracy and token-probability confidence on the same rows, while the correlation between model size and prompt-perturbation spread across the 10 instruct models ranges from -0.244 to 0.474 across benchmarks. ([abstract](https://arxiv.org/abs/2605.02038))
- `Digest: December 4` relevance and boundary cell (verbatim): Critical evaluation-methodology audit for post-training and reliability claims, showing how evaluator parsing, ECE normalization, and prompt variants confound capability measurements. Abstract-only: omits model names and sizes, exact definitions of the two repair procedures, the remaining benchmark names, and verbal overconfidence magnitudes. ([abstract](https://arxiv.org/abs/2605.02038))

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

- Current record page: https://arxiv.org/abs/2605.02038
- Versioned PDF: https://arxiv.org/pdf/2605.02038v3
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-00.xml` (SHA-256 `338cbe3e808ec166dfb9258599e50eb80365a2f347c23763394d3c29ad4e603b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.02038 (captured bytes SHA-256 `9e0f6dce092d824e0866201a5e247cdc0659f053cbeb338e4f79185787a338c3`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2605.02038.html` (SHA-256 `dca5323c62758f1f3a17ce97dd1db9aa888f8bd65bdbe650cff4c90c03d93041`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 568 (and 270 in the December 4 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
