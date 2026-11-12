---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A5F164E452C58CCF
title: "TACT: Mitigating Overthinking and Overacting in Coding Agents via Activation Steering"
authors: ["Yuan Sui", "Yulin Chen", "Yibo Li", "Xue Jiang", "Yufei He", "Yihong Dong", "Xiaoxin He", "Tianyu Gao", "Bryan Hooi"]
year: 2026
doi: "10.48550/arxiv.2605.05980"
doi_type: arxiv-repository-doi
arxiv: "2605.05980v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.05980"
latest_url: "https://arxiv.org/abs/2605.05980"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4"
datacite_json_sha256: "5371e353c0f8174f1b334a314827f465c405172f0b8ec532d20f5dc368761cec"
arxiv_abs_html_sha256: "53ee6d611525328928e06670684875e4302425fa35d1d35e25c2de85efe5fe16"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# TACT: Mitigating Overthinking and Overacting in Coding Agents via Activation Steering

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

- `Digest: November 11`; ledger line 286; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **TACT: Mitigating Overthinking and Overacting in Coding Agents via Activation Steering** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing; prior search
- `Digest: November 11` finding cell (verbatim): The paper labels coding-agent trajectory steps as overthinking, overacting or calibrated, finds that their hidden states separate linearly along two drift axes pointing from calibrated behavior toward each failure mode (AUC approximately 0.9), and at test time projects each step's activation onto those axes to pull drifted steps back toward the calibrated region. It reports gains over unsteered baselines across SWE-bench Verified, Terminal-Bench 2.0 and CLAW-Eval, lifting average resolve rate by 5.8 pp on Qwen3.5-27B and 4.8 pp on Gemma-4-26B-A4B-it while cutting steps-to-resolve by up to 26%. ([abstract](https://arxiv.org/abs/2605.05980))
- `Digest: November 11` relevance and boundary cell (verbatim): It is the clearest form of the interpretability test 9D keeps demanding: a linear internal direction is used causally and the payoff is measured in task success and step count rather than in probe accuracy alone. Abstract-only: the abstract does not say whether the unsteered baseline is compute-matched, gives no labeled-dataset size or AUC estimation detail, and reports no seed variance, so durability across checkpoints and models is not established. ([abstract](https://arxiv.org/abs/2605.05980))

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

- Current record page: https://arxiv.org/abs/2605.05980
- Versioned PDF: https://arxiv.org/pdf/2605.05980v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-03.xml` (SHA-256 `267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.05980 (captured bytes SHA-256 `5371e353c0f8174f1b334a314827f465c405172f0b8ec532d20f5dc368761cec`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 286

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

