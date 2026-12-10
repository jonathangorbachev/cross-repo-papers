---
type: paper
provenance: external-literature
paper_id: PPR-DOI-188FE11FE542EBF7
title: "Flow Matching Reinforcement Learning via SDE Inference"
authors: ["Maojiang Su", "Tsung-En Lin", "Jerry Yao-Chieh Hu", "Guo Ye", "Haoran Lu", "Shang Wu", "Zhaoran Wang", "Han Liu"]
year: 2026
doi: "10.48550/arxiv.2611.40316"
doi_type: arxiv-repository-doi
arxiv: "2611.40316v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.40316"
latest_url: "https://arxiv.org/abs/2611.40316"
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
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb"
datacite_json_sha256: "b4c7e4ef2c65dae25478cb06ae6246450c641217f89771ade8f959db8c7c5bac"
arxiv_abs_html_sha256: "ddcc627135442a664b478c51f1ce24af52913040f38912866aa2de3ba66a48f8"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Flow Matching Reinforcement Learning via SDE Inference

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

- `Digest: November 30–December 3`; ledger line 280; section: Post-training; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Flow Matching Reinforcement Learning via SDE Inference** · P3
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Develops a unified flow-based reinforcement learning framework grounded in diffusion-flow duality that trains with stochastic SDE inference for exploration while deploying deterministically via ODEs, subsuming several existing flow-RL methods. Proves that SDE-trained policy improvements transfer to deterministic ODE deployment when the pretrained model is well-trained, validated on synthetic and continuous-control tasks. ([abstract](https://arxiv.org/abs/2611.40316))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides theoretical transfer guarantees for post-training RL on flow-matching policies, addressing the gap between stochastic exploration and deterministic deployment. Abstract-only: reports no quantitative rewards, baseline comparisons, task counts, or explicit error bounds for the transfer theorem. ([abstract](https://arxiv.org/abs/2611.40316))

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

- Current record page: https://arxiv.org/abs/2611.40316
- Versioned PDF: https://arxiv.org/pdf/2611.40316v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-14.xml` (SHA-256 `de93e5c8823518e8a6a0592a2f880574f4617481ad6d6a425821c9872b8e3ccb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.40316 (captured bytes SHA-256 `b4c7e4ef2c65dae25478cb06ae6246450c641217f89771ade8f959db8c7c5bac`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.40316.html` (SHA-256 `ddcc627135442a664b478c51f1ce24af52913040f38912866aa2de3ba66a48f8`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 280

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
