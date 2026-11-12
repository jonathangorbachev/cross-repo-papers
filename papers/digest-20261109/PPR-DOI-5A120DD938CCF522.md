---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5A120DD938CCF522
title: "Training Stability under Adaptive Curricula"
authors: ["Johan Obando-Ceron", "Walter Mayor", "Michael Dennis", "Aaron Courville", "Pablo Samuel Castro"]
year: 2026
doi: "10.48550/arxiv.2611.08787"
doi_type: arxiv-repository-doi
arxiv: "2611.08787v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.08787"
latest_url: "https://arxiv.org/abs/2611.08787"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Energy-based datamodels and curriculum operators"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b"
datacite_json_sha256: "a361c556f673cd808cb1e640d6ecf078d26845c5a49ea01df36a3741da7d8b5d"
arxiv_abs_html_sha256: "54688da33ecf011e9873bad800c8f98a10f331ccc6fd2d18166fa384928eff10"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Training Stability under Adaptive Curricula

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

- `Digest: November 9`; ledger line 375; section: Energy-based datamodels and curriculum operators; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Training Stability under Adaptive Curricula** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Across several unsupervised environment design mechanisms, environment complexities and extended training horizons, the authors identify learner-side pathologies, parameter growth, degraded value-outcome ordering and loss of representational diversity, that accompany stagnation and performance degradation. Controlled interventions that mitigate selected pathologies improve long-horizon performance and zero-shot generalization without changing the curriculum rule or increasing environment interaction. ([abstract](https://arxiv.org/abs/2611.08787))
- `Digest: November 9` relevance and boundary cell (verbatim): This makes the learner's optimization state an explicit variable in curriculum design, which is exactly the dependence the 9D curriculum operator would have to model rather than treating data value as fixed per example. Abstract-only: the abstract names no effect sizes, no intervention identities and no seed counts, so the causal link from each pathology to stagnation is asserted rather than quantified. ([abstract](https://arxiv.org/abs/2611.08787))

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

- Current record page: https://arxiv.org/abs/2611.08787
- Versioned PDF: https://arxiv.org/pdf/2611.08787v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-14.xml` (SHA-256 `571bfa509cc399c5b457a03003676a0ad4dc697274d449ed435230f37670cf6b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.08787 (captured bytes SHA-256 `a361c556f673cd808cb1e640d6ecf078d26845c5a49ea01df36a3741da7d8b5d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 375

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

