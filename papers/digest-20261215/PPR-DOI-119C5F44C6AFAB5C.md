---
type: paper
provenance: external-literature
paper_id: PPR-DOI-119C5F44C6AFAB5C
title: "Pixel is All You Need"
authors: ["Jie Chu", "Haoting Shi", "Fucheng Zhang", "Jiawei Liu", "Junwei Liao", "Ying Wen", "Muning Wen"]
year: 2026
doi: "10.48550/arxiv.2611.22820"
doi_type: arxiv-repository-doi
arxiv: "2611.22820v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2611.22820"
latest_url: "https://arxiv.org/abs/2611.22820"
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
digest_date: 2026-12-15
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e"
datacite_json_sha256: "a139829e18892848706953d52bf1681bd63a5113de68baba2987313fb6e80a39"
arxiv_abs_html_sha256: "fd9862f0790897166b4c999417b8048b0e3856b2c9278a92dd9451bb473f5637"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Pixel is All You Need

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

- `Digest: December 15`; ledger line 298; section: Broader very interesting machine learning; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Pixel is All You Need** · P2
- `Digest: December 15` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Finds that existing image, video, and unified multimodal generators fail at symbolic reasoning over rendered text unless a text module or prompt rewriter supplies the answer, and trains purely pixel-space generative models from scratch with images as the sole input and output to read, write intermediate steps, and answer on one canvas. These text-token-free models exhibit power-law scaling, substantial gains from frame-by-frame intermediate steps over single-frame answering, further reasoning improvements from RL post-training, and shared-canvas cross-modal reasoning. ([abstract](https://arxiv.org/abs/2611.22820))
- `Digest: December 15` relevance and boundary cell (verbatim): Relevant to pre-training and post-training paradigms as an existence proof of LLM-like scaling, chain-of-thought, and RL reasoning gains in purely pixel-space models without text tokens. Abstract-only: omits model parameter counts, compute budgets, benchmarks, accuracy numbers, and scaling exponents. ([abstract](https://arxiv.org/abs/2611.22820))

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

- Current record page: https://arxiv.org/abs/2611.22820
- Versioned PDF: https://arxiv.org/pdf/2611.22820v3
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-01.xml` (SHA-256 `d5c9d56e7606c599d2e79e3ea725ff125b71009e1e81a258099617088ff1096e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.22820 (captured bytes SHA-256 `a139829e18892848706953d52bf1681bd63a5113de68baba2987313fb6e80a39`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2611.22820.html` (SHA-256 `fd9862f0790897166b4c999417b8048b0e3856b2c9278a92dd9451bb473f5637`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 298

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
