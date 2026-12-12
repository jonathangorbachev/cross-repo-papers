---
type: paper
provenance: external-literature
paper_id: PPR-DOI-66040C85FF9FBBCB
title: "How Do Agentic LLMs Decide to Call Tools? A Tool-Call Vector Shaped by Suppression"
authors: ["Xijie Gong", "Tingxu Han", "Jiahao Zhang", "Wei Song", "Ziqi Ding", "Hanqi Yan", "Youcheng Sun", "Lijie Hu"]
year: 2026
doi: "10.48550/arxiv.2610.09624"
doi_type: arxiv-repository-doi
arxiv: "2610.09624v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09624"
latest_url: "https://arxiv.org/abs/2610.09624"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3"
datacite_json_sha256: "01fe8d28e819498b23a1df8d417e5d9f3e969d2c794bf172b0fea9884e7c01dc"
arxiv_abs_html_sha256: "d4cbff88b2e9631b140b5cbeefdfdacdc4b6bb56d52dcce0b95a726b50c8cae7"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# How Do Agentic LLMs Decide to Call Tools? A Tool-Call Vector Shaped by Suppression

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

- `Digest: October 7–8`; ledger line 467; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **How Do Agentic LLMs Decide to Call Tools? A Tool-Call Vector Shaped by Suppression** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Using 500 minimal contrastive prompt pairs across Python, Java and C++ (300 for mechanistic analysis, 200 held out), the authors trace the tool-call decision to a vector that is causally necessary and sufficient and generalizes to native multi-turn trajectories; the same mechanism recurs across seven models from the Qwen, Mistral and Granite families. ([abstract](https://arxiv.org/abs/2610.09624))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Relevant to the mechanistic-interpretability program's recoverability-versus-causal-use distinction and to evidence that an internal state causally controls an agentic action. Abstract-only: no numbers accompany the causal-ablation and generalization claims, and no behavioral effect on task outcome is quantified. ([abstract](https://arxiv.org/abs/2610.09624))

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

- Current record page: https://arxiv.org/abs/2610.09624
- Versioned PDF: https://arxiv.org/pdf/2610.09624v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-14.xml` (SHA-256 `ac1af7c563111da866add2651f1c7177d97f8e43111bd1417c071676787fa8c3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09624 (captured bytes SHA-256 `01fe8d28e819498b23a1df8d417e5d9f3e969d2c794bf172b0fea9884e7c01dc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 467

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

