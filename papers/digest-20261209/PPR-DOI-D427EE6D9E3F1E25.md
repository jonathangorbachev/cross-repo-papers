---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D427EE6D9E3F1E25
title: "Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models"
authors: ["Runguo Li", "Zijia Wang", "Minglei Wang", "Aizierjiang Aiersilan", "Liang He", "Xi Xiao", "Zixia Wang", "Dezhen Lu", "Qingpo Wu"]
year: 2026
doi: "10.48550/arxiv.2612.02142"
doi_type: arxiv-repository-doi
arxiv: "2612.02142v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.02142"
latest_url: "https://arxiv.org/abs/2612.02142"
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
categories: ["cs.LG", "cs.AI", "cs.CV", "cs.ET", "cs.GR"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Post-training"
digest_listing_type: Cross-list
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "3ed0e8be717ccf3ffbdf0b5c8166c4e307dc2fd496489da3cb60ff91888de99c"
arxiv_abs_html_sha256: "717bf8ff0417bc12660eeda04f59eeda11d5f0633b07c395bf228291946dc978"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models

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

- `Digest: December 9`; ledger line 174; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: December 9` paper/priority cell (verbatim): **Late Activation: A Better Reward-Diversity Trade-off for RL-Tuned Flow Models** · P1 †
- `Digest: December 9` status/evidence cell (verbatim): Cross-list; v1; abstract; Wed listing
- `Digest: December 9` finding cell (verbatim): Shows that DiffusionNFT tuning on SD3.5-Medium drops held-out CLIP diversity to 38% of the base model's because early high-noise steps steer seeds toward one layout, and proposes late activation—handing over from the base model to the adapter below noise level τ with no retraining and no extra network evaluations. Late activation keeps 96% of NFT's reward gain with 25% higher CLIP diversity and 23% less drift, matches annealed guidance at half its sampling time, holds across three rewards and four RL methods, and with a stronger training tilt beats default NFT in reward and diversity across ten training seeds per arm. ([abstract](https://arxiv.org/abs/2612.02142))
- `Digest: December 9` relevance and boundary cell (verbatim): High-value post-training and sampling insight for RL-aligned flow models, pinpointing where along the noise schedule diversity collapses and offering a training-free sampling mitigation. Abstract-only: omits absolute reward/CLIP/drift values, exact τ thresholds, and the identities of the three rewards and the RL methods other than DiffusionNFT. ([abstract](https://arxiv.org/abs/2612.02142))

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

- Current record page: https://arxiv.org/abs/2612.02142
- Versioned PDF: https://arxiv.org/pdf/2612.02142v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.02142 (captured bytes SHA-256 `3ed0e8be717ccf3ffbdf0b5c8166c4e307dc2fd496489da3cb60ff91888de99c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.02142.html` (SHA-256 `717bf8ff0417bc12660eeda04f59eeda11d5f0633b07c395bf228291946dc978`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 174

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
