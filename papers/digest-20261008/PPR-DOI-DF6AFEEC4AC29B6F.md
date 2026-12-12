---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DF6AFEEC4AC29B6F
title: "Control-Geometry Straightening for Sampling-Based Latent Planning"
authors: ["Ziang Fu", "Ning Ning"]
year: 2026
doi: "10.48550/arxiv.2609.35603"
doi_type: arxiv-repository-doi
arxiv: "2609.35603v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.35603"
latest_url: "https://arxiv.org/abs/2609.35603"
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
categories: ["cs.LG", "stat.ML"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "HFN, Helmholtz/Hodge reasoning, and latent world models"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ddc5acf58d887e0272f630826678452d959f56c40f3efc5b76923f916dfb6e6f"
datacite_json_sha256: "84d791bc782fc02e8a08a559640bf56597ae8adace09f1c62654ca02fc35352e"
arxiv_abs_html_sha256: "6b49931b289c2091e866500139874dc165afac41b55569dd3df9480c5a50793c"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Control-Geometry Straightening for Sampling-Based Latent Planning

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

- `Digest: October 7–8`; ledger line 298; section: HFN, Helmholtz/Hodge reasoning, and latent world models; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Control-Geometry Straightening for Sampling-Based Latent Planning** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): CGS adds a single auxiliary loss that matches pairwise cosine similarities among actions to those among corresponding latent differences, using only local pixel-action transitions, and provides theory connecting it to temporal straightening with finite-budget MPPI guarantees and CEM local contraction. Across four control environments and multiple planners it reports success-rate gains up to 20 and 12.6 percentage points over LeWorldModel and its temporal-straightening variant, with sampling-based planners using 128 candidates per update. ([abstract](https://arxiv.org/abs/2609.35603))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the abstract reports no seed counts or confidence intervals and the guarantees hold under linear dynamics. It is a planning-objective comparator for latent world models relevant to control geometry and representation organization. ([abstract](https://arxiv.org/abs/2609.35603))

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

- Current record page: https://arxiv.org/abs/2609.35603
- Versioned PDF: https://arxiv.org/pdf/2609.35603v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-11.xml` (SHA-256 `ddc5acf58d887e0272f630826678452d959f56c40f3efc5b76923f916dfb6e6f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.35603 (captured bytes SHA-256 `84d791bc782fc02e8a08a559640bf56597ae8adace09f1c62654ca02fc35352e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 298

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

