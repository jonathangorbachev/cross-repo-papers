---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9C8CE41C9C808D64
title: "Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models"
authors: ["Boshi Zhang", "SiYuan Ma", "Yudong Gao", "Yutian Zhang", "Fenghua Zhang", "Xiaojin Huang", "Runhan Huang"]
year: 2026
doi: "10.48550/arxiv.2612.03067"
doi_type: arxiv-repository-doi
arxiv: "2612.03067v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.03067"
latest_url: "https://arxiv.org/abs/2612.03067"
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
categories: ["cs.CV"]
primary_category: "cs.CV"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5"
datacite_json_sha256: "573936832c54f1d05392a68c08cdd71ce63ad659793c763dc0ad88d8e8c4c27f"
arxiv_abs_html_sha256: "a61b15bad6a16299dd347c08233ce1c7b4c2ed69e4ff246af1a30c849eddc375"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models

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

- `Digest: November 30–December 3`; ledger line 270; section: Post-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Shallow Training, Deep Gains: Scaling Reward Fine-Tuning Across Depths in Looped Models** · P2
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: November 30–December 3` finding cell (verbatim): Evaluates reward fine-tuning across recurrent depths in open-weight looped models (Looped-DiT, Ouro, Dory, Huginn, SenseNova-Loop, and LoopVL) spanning image generation, language reasoning, and vision-language understanding. Under matched training-time budgets, shallow-depth reward training outperforms full-depth training in almost all primary image and language comparisons, generalizes across deployment depths and unseen rewards, and beats single-position substitution when the trained core is reused across all passes. ([abstract](https://arxiv.org/abs/2612.03067))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Relevant to post-training and test-time compute in looped architectures, showing shared weights allow cheap shallow reward tuning to transfer to deeper deployment rollouts. Abstract-only: provides no quantitative reward gains, training or deployment depth counts, compute budgets, or failure cases when shallow outputs lack informative signal. ([abstract](https://arxiv.org/abs/2612.03067))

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

- Current record page: https://arxiv.org/abs/2612.03067
- Versioned PDF: https://arxiv.org/pdf/2612.03067v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-20.xml` (SHA-256 `48d3c8fcd756f8d4ce7d000fb96584d1e94f3b849eea94363fc1fdf7bd5145e5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.03067 (captured bytes SHA-256 `573936832c54f1d05392a68c08cdd71ce63ad659793c763dc0ad88d8e8c4c27f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.03067.html` (SHA-256 `a61b15bad6a16299dd347c08233ce1c7b4c2ed69e4ff246af1a30c849eddc375`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 270

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
