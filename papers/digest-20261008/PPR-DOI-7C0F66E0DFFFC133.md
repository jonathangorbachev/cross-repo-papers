---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7C0F66E0DFFFC133
title: "Learning What to Trust in Multimodal Learning under Noisy Supervision"
authors: ["Jiashuo Zou", "Xiaobo Xia"]
year: 2026
doi: "10.48550/arxiv.2610.11057"
doi_type: arxiv-repository-doi
arxiv: "2610.11057v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11057"
latest_url: "https://arxiv.org/abs/2610.11057"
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
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "2a992c5b61358232d6334017fde24d5a65e3cc1dd90496743fe916dae2f7445f"
datacite_json_sha256: "034df06a04aba21966f3969f6c4e1a222638929f4bcb957823b31465d36f6712"
arxiv_abs_html_sha256: "00fff7ad77842bd1b5127dbfcde4092a174c3b73e0d8b60115497235af1be8dc"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Learning What to Trust in Multimodal Learning under Noisy Supervision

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

- `Digest: October 7–8`; ledger line 415; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Learning What to Trust in Multimodal Learning under Noisy Supervision** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: existing noisy-label sample-selection methods are largely unimodal; the proposed REFINE uses both fused and unimodal representations, constructs discriminative eigenvectors through discriminative analysis of target and background classes, selects per-class trusted representation spaces with better noise detection, and measures each instance's alignment with those eigenvectors before combining the selected subsets. The authors report extensive experiments across diverse tasks show REFINE's superiority over baseline methods, with the source code to be publicly available. ([abstract](https://arxiv.org/abs/2610.11057))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Relevant to datapoint value/learnability (identifying mislabeled or harmful examples and selecting a trusted subset) and to representation geometry as a noise-detection signal. Abstract-only: no datasets, metrics or numbers are stated, and trusted-space selection uses the target labels, so no unbiased comparator or signed-harm guarantee is established. ([abstract](https://arxiv.org/abs/2610.11057))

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

- Current record page: https://arxiv.org/abs/2610.11057
- Versioned PDF: https://arxiv.org/pdf/2610.11057v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-18.xml` (SHA-256 `2a992c5b61358232d6334017fde24d5a65e3cc1dd90496743fe916dae2f7445f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11057 (captured bytes SHA-256 `034df06a04aba21966f3969f6c4e1a222638929f4bcb957823b31465d36f6712`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 415

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

