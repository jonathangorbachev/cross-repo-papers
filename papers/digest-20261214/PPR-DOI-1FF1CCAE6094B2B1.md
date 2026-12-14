---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1FF1CCAE6094B2B1
title: "Open Vocabulary Domain Unlearning"
authors: ["Sumanth Udupa", "Mehrtash Harandi", "Yadan Luo", "Mahsa Baktashmotlagh"]
year: 2026
doi: "10.48550/arxiv.2609.31356"
doi_type: arxiv-repository-doi
arxiv: "2609.31356v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.31356"
latest_url: "https://arxiv.org/abs/2609.31356"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-14
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "8d693eb80346d451f0e46b27d3dc39add4cdad5dcf961b1e369d03f1c0220b91"
arxiv_abs_html_sha256: "56b2aa044e5c84e9172cbfa5ddd5c459ba1b27770f42f0707b47f58faaf8f7fd"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Open Vocabulary Domain Unlearning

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

- `Digest: December 14`; ledger line 157; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Open Vocabulary Domain Unlearning** · P2
- `Digest: December 14` status/evidence cell (verbatim): Revision; v2; abstract; Mon listing
- `Digest: December 14` finding cell (verbatim): Formalizes Open-Vocabulary Domain Unlearning (OVDU) for VLMs—requiring stylistic domain forgetting to generalize to held-out object classes in a few-shot setting—and proposes combining a Fisher Information mask with Targeted Manifold Scattering (TMS) to scatter forget-domain geometry while limiting retain interference. Across PACS, OfficeHome, and DomainNet, the method improves open-vocabulary generalization over baselines and beats peak 8-shot baseline results using 4 shots. ([abstract](https://arxiv.org/abs/2609.31356))
- `Digest: December 14` relevance and boundary cell (verbatim): Relevant to safety and post-training unlearning by exposing closed-vocabulary overfitting in prior VLM domain unlearning evaluations and improving few-shot transfer. Abstract-only: omits VLM backbones, exact forgetting and retain accuracy numbers, Fisher-mask computation cost, and zero-shot utility benchmarks. ([abstract](https://arxiv.org/abs/2609.31356))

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

- Current record page: https://arxiv.org/abs/2609.31356
- Versioned PDF: https://arxiv.org/pdf/2609.31356v2
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.31356 (captured bytes SHA-256 `8d693eb80346d451f0e46b27d3dc39add4cdad5dcf961b1e369d03f1c0220b91`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2609.31356.html` (SHA-256 `56b2aa044e5c84e9172cbfa5ddd5c459ba1b27770f42f0707b47f58faaf8f7fd`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 157

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
