---
type: paper
provenance: external-literature
paper_id: PPR-DOI-068BA6FC6F5E9E05
title: "Transferability of Learned States in Neural PDE Solvers"
authors: ["Shunye Wang", "Haochen Wen", "Shuo Li Liu", "Xuanyi Wang", "Lihao Liu", "Zhongying Deng"]
year: 2026
doi: "10.48550/arxiv.2610.10972"
doi_type: arxiv-repository-doi
arxiv: "2610.10972v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10972"
latest_url: "https://arxiv.org/abs/2610.10972"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "19ac22608d14064b2a071bc3762c2ebccefd76574864042e4041183b7ca36e1b"
arxiv_abs_html_sha256: "b1f8c6391df91d03303cee60b13d7c133847566feb2ed6fd523653cd3b30be08"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Transferability of Learned States in Neural PDE Solvers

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

- `Digest: October 7–8`; ledger line 473; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Transferability of Learned States in Neural PDE Solvers** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): The authors propose a reuse contract that separates solution accuracy, learning contribution, and numerical utility through paired state comparisons, matched target information and budgets, and cost accounting, and a literature audit extracts 18 version-specific protocol records from 12 papers. Across 240 source-training trajectories and two linear PDE families a fixed predictor's benefit reverses across correction algorithms; among pairs with both relative prediction errors at or below 5 percent on 64 in-distribution tasks (63 by 63 interior grids), reductions in all three norms accompany more CG iterations at mean taskwise rates of 23.5 percent and 23.9 percent, and work-based selection saves 2.50-3.33 CG iterations on held-out in-distribution tasks. ([abstract](https://arxiv.org/abs/2610.10972))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: it shows apparent reuse benefit depends on matched-state comparisons and downstream computational evidence, the mechanism-versus-outcome discipline the 9D programs require. Abstract-only: it is a neural PDE-solver study and does not establish how learned-state reuse or matched compute controls behave for the CELL memory or robot programs. ([abstract](https://arxiv.org/abs/2610.10972))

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

- Current record page: https://arxiv.org/abs/2610.10972
- Versioned PDF: https://arxiv.org/pdf/2610.10972v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10972 (captured bytes SHA-256 `19ac22608d14064b2a071bc3762c2ebccefd76574864042e4041183b7ca36e1b`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 473

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

