---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E7F88FDCECE69532
title: "Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights"
authors: ["Alexander Boesgaard Lorup"]
year: 2026
doi: "10.48550/arxiv.2612.01699"
doi_type: arxiv-repository-doi
arxiv: "2612.01699v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.01699"
latest_url: "https://arxiv.org/abs/2612.01699"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335"
datacite_json_sha256: "844507fdcb471f726c58ebb1cc60031381e0215fcae4f78aea91eba51c77d57c"
arxiv_abs_html_sha256: "11ec05fd4c897541474df58235603fec26d8fecb6758305861368bcf446ab256"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights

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

- `Digest: November 30–December 3`; ledger line 334; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Delivered Sooner: Learned Brevity Travels With a Reasoning Model's Feed-Forward Weights** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Transferring weights bidirectionally between Qwen3.5-9B and its concise variant Concise-9B shows that MLP updates—led by down projections—carry learned brevity, recovering 83% of Concise-9B's token savings in the parent and undoing 77% when reverted (89% and 70% on new problems). By 8,192 tokens a correct answer is available equally often (367 vs. 366 of 512 questions), yet the MLP transplant delivers 232 vs. 144 correct answers by cutting reconsideration words like 'Wait' and reducing tokens by 24% on a 768-question test (+1.69 accuracy points [-0.52, +3.91]; 1.6 points lower [-3.9, +0.8] on new problems), while in a second RL lineage MLPs carry both brevity and its accuracy cost. ([abstract](https://arxiv.org/abs/2612.01699))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Standout mechanistic interpretability and post-training result demonstrating that reasoning brevity localizes in MLP down projections and alters answer-delivery timing rather than latent answer availability. Abstract-only: omits training recipes for Concise-9B and the RL lineage, benchmark identities, and why accuracy preservation fails to resolve on newly written problems. ([abstract](https://arxiv.org/abs/2612.01699))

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

- Current record page: https://arxiv.org/abs/2612.01699
- Versioned PDF: https://arxiv.org/pdf/2612.01699v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-19.xml` (SHA-256 `d1889fadef9820ef19a89ecfce0c1d08673c0236db8c83dfd0d4a2e6cdaf3335`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.01699 (captured bytes SHA-256 `844507fdcb471f726c58ebb1cc60031381e0215fcae4f78aea91eba51c77d57c`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.01699.html` (SHA-256 `11ec05fd4c897541474df58235603fec26d8fecb6758305861368bcf446ab256`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 334

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
