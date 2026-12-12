---
type: paper
provenance: external-literature
paper_id: PPR-DOI-4E42C163F73CC46E
title: "Rare Gate Disagreements Can Limit Plasticity: When Gradient Flow Mispredicts Finite-Batch SGD"
authors: ["Ruoyu Zhao", "Mingxuan Zhang", "Jianbo Dai", "Jiaqi Wu", "Chenyu Zhu", "Tong Che"]
year: 2026
doi: "10.48550/arxiv.2610.11475"
doi_type: arxiv-repository-doi
arxiv: "2610.11475v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11475"
latest_url: "https://arxiv.org/abs/2610.11475"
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
categories: ["cs.LG", "math.OC", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7"
datacite_json_sha256: "1a9b22711f033fe31ad64ff01e0e82c0bc50b46acc577d8e4ea7d1b4a83c9a08"
arxiv_abs_html_sha256: "fe3c4a2031eacc507f28386feceafa8762624621fc477e3eedc702f36111d387"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Rare Gate Disagreements Can Limit Plasticity: When Gradient Flow Mispredicts Finite-Batch SGD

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

- `Digest: October 7–8`; ledger line 449; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Rare Gate Disagreements Can Limit Plasticity: When Gradient Flow Mispredicts Finite-Batch SGD** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Abstract-only: the authors show population gradient flow can qualitatively mispredict finite-batch stochastic gradient descent, tracing it to a two-unit ReLU regression where a source task drives the two neurons toward positive proportionality and a target task rewards separating them. After source training of duration T, gradient flow recovers on the target in time linear in T, while online SGD with batch size b and step size eta fails with high probability throughout a long horizon once T exceeds roughly log(b/eta), and recovery from an identical source-gradient-flow checkpoint is shown to require target samples and batch size growing exponentially with the weight-decay-scaled pretraining time. ([abstract](https://arxiv.org/abs/2610.11475))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Directly relevant to the optimizer-mismatch failure mode of data-learnability methods: an idealized gradient-flow analysis mispredicts what finite-batch SGD actually does. Abstract-only: the mechanism is demonstrated in a two-unit ReLU regression under a specific source/target construction, so it does not establish that the same disagreement budget governs plasticity at scale or in real training pipelines. ([abstract](https://arxiv.org/abs/2610.11475))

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

- Current record page: https://arxiv.org/abs/2610.11475
- Versioned PDF: https://arxiv.org/pdf/2610.11475v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-19.xml` (SHA-256 `6b3627afd1d7a87b711f5be37e9193d9a5723fdeec657498c25c04a364b3bae7`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11475 (captured bytes SHA-256 `1a9b22711f033fe31ad64ff01e0e82c0bc50b46acc577d8e4ea7d1b4a83c9a08`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 449

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

