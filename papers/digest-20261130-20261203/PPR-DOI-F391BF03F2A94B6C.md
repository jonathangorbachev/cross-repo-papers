---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F391BF03F2A94B6C
title: "Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights"
authors: ["Wei Chow", "XiuYu Zhang", "Yuxiang Wei", "Bo Chen", "Yingshuo Wang", "Xian Sun", "Yifei Dong", "Xuan Zhang", "Meng Chu", "Pengyu Li", "Xin Li", "Dongyue Lu", "Alan Liang", "Ce Zhang", "Feng Cheng", "Jason Li", "Lingdong Kong", "Leigang Qu", "Tat-Seng Chua"]
year: 2026
doi: "10.48550/arxiv.2611.39838"
doi_type: arxiv-repository-doi
arxiv: "2611.39838v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39838"
latest_url: "https://arxiv.org/abs/2611.39838"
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
categories: ["cs.CV", "cs.AI", "cs.CL"]
primary_category: "cs.CV"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "60b5441fa0b79948f1b4c322c6bd6e3f21ad7a8631a5fd46cfa54cdea7f5eb79"
arxiv_abs_html_sha256: "e61fde06271fc7e31ec346fb71deaf1edcabb27c40b3acc033927da9063e13f1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights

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

- `Digest: November 30–December 3`; ledger line 257; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Rethinking On-Policy Distillation in Diffusion Models: Phenomenology and Insights** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Analyzing diffusion on-policy distillation across generation, editing, and multi-image composition shows query count per trajectory explains 83.0% of dense methods' equal-data lead, early high-noise steps capture 80.2% of editing direction whereas 5.75x wider late solver steps favor low-noise generation supervision, and single-route RL raises teacher target scores by up to 28.2% while hurting held-out editing by up to 42.5%. PrefixOPD pairs low-noise generation queries with step-1 prefix editing rollouts and target extrapolation, skipping 81.8% of editing forwards and cutting active training time by 44.5% over full-rollout distillation while improving generation by 3.7%, eight-route editing by 9.3%, and three-route diagnostics by 15.5% (and up to 17.4% over equal-compute baselines). ([abstract](https://arxiv.org/abs/2611.39838))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides mechanistic trajectory-level insights into post-training on-policy distillation and multi-task collapse in diffusion models, translating step sensitivity into substantial compute savings. Abstract-only: does not specify backbone models, dataset sizes, evaluation judges or metrics, or whether PrefixOPD trades off sample diversity or long-tail editing fidelity. ([abstract](https://arxiv.org/abs/2611.39838))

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

- Current record page: https://arxiv.org/abs/2611.39838
- Versioned PDF: https://arxiv.org/pdf/2611.39838v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39838 (captured bytes SHA-256 `60b5441fa0b79948f1b4c322c6bd6e3f21ad7a8631a5fd46cfa54cdea7f5eb79`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39838.html` (SHA-256 `e61fde06271fc7e31ec346fb71deaf1edcabb27c40b3acc033927da9063e13f1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 257

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
