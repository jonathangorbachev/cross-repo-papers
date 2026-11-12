---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B6FD97366AA53FF8
title: "How Hyperbolic Are Hyperbolic Vision-Language Models?"
authors: ["Freek Byrman", "Partha Das", "Stijn Verdenius", "Pascal Mettes"]
year: 2026
doi: "10.48550/arxiv.2611.13384"
doi_type: arxiv-repository-doi
arxiv: "2611.13384v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13384"
latest_url: "https://arxiv.org/abs/2611.13384"
identity_status: verified-arxiv-api+datacite-doi-identity
doi_identity_verified: true
record_status: active
withdrawal_notice: null
positive_evidence_eligible: false
positive_evidence_eligibility: not-assessed-metadata-only
scientific_claim_eligibility: not-assessed
publication_status: "arxiv-preprint; journal-ref: Proceedings of the NeurIPS Workshop on Symmetry and Geometry in Neural Representations (NeurReps). PMLR, 2026"
peer_review_status: not-established-by-repository-doi
independence_group: unresolved
datasets: []
models: []
tasks: []
categories: ["cs.CV", "cs.AI"]
primary_category: "cs.CV"
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "3bf285accda225b1a955bbda7b42eb97b2d3ce9ebe0105abd96209da085e4aa5"
arxiv_abs_html_sha256: "af10e8d2ded11dfa22a750fe38045452d4ccd02d22ed3349e042cb540297db25"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# How Hyperbolic Are Hyperbolic Vision-Language Models?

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

- `Digest: November 11`; ledger line 313; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **How Hyperbolic Are Hyperbolic Vision-Language Models?** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Across MERU, HyCoCLIP, ARGENT and PHyCLIP the exponential map through which curvature enters is well approximated by the identity, pairwise distances and angles in the pre-map Euclidean space barely change under projection, and removing the map at inference leaves evaluation scores unchanged. Training Euclidean VLMs on CC3M from scratch under the same hierarchy losses, the authors find that over roughly the final 90% of training steps the training statistics are nearly indistinguishable from their hyperbolic counterparts, with matching evaluation scores and the same radial distributions. ([abstract](https://arxiv.org/abs/2611.13384))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a clean negative control for representation-geometry claims: a near-identity curvature map that can be removed without score change means the geometric story is not doing causal work, which is the recoverability-versus-use distinction 9D needs when reading geometry off a learner. Abstract-only: four named VLMs plus one from-scratch Euclidean replication on one dataset cannot establish that hyperbolic geometry is inert under other objectives or that the radial ordering carries no information. ([abstract](https://arxiv.org/abs/2611.13384))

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

- Current record page: https://arxiv.org/abs/2611.13384
- Versioned PDF: https://arxiv.org/pdf/2611.13384v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13384 (captured bytes SHA-256 `3bf285accda225b1a955bbda7b42eb97b2d3ce9ebe0105abd96209da085e4aa5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 313

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

