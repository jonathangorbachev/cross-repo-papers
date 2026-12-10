---
type: paper
provenance: external-literature
paper_id: PPR-DOI-898E89CB06CA2FA4
title: "Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing"
authors: ["Hexuan Wang", "Zixian Ma", "Ranjay Krishna", "Jaemin Cho"]
year: 2026
doi: "10.48550/arxiv.2612.00307"
doi_type: arxiv-repository-doi
arxiv: "2612.00307v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.00307"
latest_url: "https://arxiv.org/abs/2612.00307"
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
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b"
datacite_json_sha256: "d063a0e0fbe05b4fad93a79b706fbdee1101bb3a75c9bd41fe28d288d4358ad2"
arxiv_abs_html_sha256: "b2029d61b78888346cbb3c6fc65be9055459274f75c6e4d03b356eb514ccd3cf"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing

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

- `Digest: November 30–December 3`; ledger line 216; section: Post-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Who Drew That Pixel? Fine-Grained Visual Attribution for Image-to-Code Generation and Editing** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 30–December 3` finding cell (verbatim): Introduces render attribution for image-to-code RL, decomposing reference and rendered images into geometrically matched elements to assign element-specific advantages to responsible source-code tokens instead of uniform GRPO credit. Across five benchmarks (VFIG-Bench, VFIG-OOD, SVG-Bench Emoji, DaTikZ-v3, Design2Code) and three starting models, it improves all 28 benchmark-metric comparisons (e.g., 23% lower LPIPS on VFIG-Bench) within 1.3% step-time overhead, and as an agent tool cuts LPIPS by 17% for Claude Sonnet 5.5 and enables a 27B agent to beat its 16-turn baseline in four turns with 84% fewer tokens. ([abstract](https://arxiv.org/abs/2612.00307))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Strong post-training credit-assignment result showing fine-grained verifiable attribution outperforms sequence-level GRPO advantages at minimal compute overhead. Abstract-only: does not name the three RL base models or the 27B agent, omits absolute metric values across benchmarks, and leaves non-decomposable raster failure modes unspecified. ([abstract](https://arxiv.org/abs/2612.00307))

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

- Current record page: https://arxiv.org/abs/2612.00307
- Versioned PDF: https://arxiv.org/pdf/2612.00307v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-17.xml` (SHA-256 `72a73fff9a56364ae3747c6ec18f0352a39d31591ac385f1c13407531c30996b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.00307 (captured bytes SHA-256 `d063a0e0fbe05b4fad93a79b706fbdee1101bb3a75c9bd41fe28d288d4358ad2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2612.00307.html` (SHA-256 `b2029d61b78888346cbb3c6fc65be9055459274f75c6e4d03b356eb514ccd3cf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 216

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
