---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0E93C8E185BAF3F8
title: "When Does Data Mixing Superscale?"
authors: ["Tzu-Bin Chen", "Judah Goldfeder", "Maojiang Su", "Han Liu", "Jerry Yao-Chieh Hu"]
year: 2026
doi: "10.48550/arxiv.2612.21025"
doi_type: arxiv-repository-doi
arxiv: "2612.21025v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21025"
latest_url: "https://arxiv.org/abs/2612.21025"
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
categories: ["cs.LG", "cs.AI", "math.ST", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "cb1d1b4bc675b6ad588097d19ffb4ec24968b1bbc12f065e5565be10a14a1ca2"
arxiv_abs_html_sha256: "8f9f49267d0df9b383b4c9e8f7a73ef0693b6b65976b3ca0d20a3d6164fd7c26"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# When Does Data Mixing Superscale?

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

- `Digest: December 15`; ledger line 137; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **When Does Data Mixing Superscale?** · P2
- `Digest: December 15` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Analyzing Gaussian linear regression and extending to self-supervised learning, the authors characterize when data mixing achieves superscaling—reaching a better learning limit with less total data than single-source data—showing that sources with identical standalone learning curves yield different mixing gains depending on task-relevant information overlap. They prove that poor source combinations slow averaged learning under random acquisition (remediable by adding independent sources, not reallocating existing ones) and establish sharp complementarity conditions required to reach optimal mixed minimax scaling. ([abstract](https://arxiv.org/abs/2612.21025))
- `Digest: December 15` relevance and boundary cell (verbatim): Directly informs pre- and mid-training data mixing strategy by formalizing why standalone source quality cannot predict mixture scaling and why rebalancing fixed sources cannot replace independent data. Abstract-only: theory covers Gaussian linear regression and stylized self-supervised learning, omitting neural scaling experiments, model sizes, and quantitative numerical results. ([abstract](https://arxiv.org/abs/2612.21025))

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

- Current record page: https://arxiv.org/abs/2612.21025
- Versioned PDF: https://arxiv.org/pdf/2612.21025v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21025 (captured bytes SHA-256 `cb1d1b4bc675b6ad588097d19ffb4ec24968b1bbc12f065e5565be10a14a1ca2`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21025.html` (SHA-256 `8f9f49267d0df9b383b4c9e8f7a73ef0693b6b65976b3ca0d20a3d6164fd7c26`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 137

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
