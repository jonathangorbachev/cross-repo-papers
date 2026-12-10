---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B83FBF7AF665C37B
title: "The Direction-Radius Law"
authors: ["Nessim Ben Abbes", "Duc Han Le", "Sabri Mtibaa", "Van-Tam Nguyen"]
year: 2026
doi: "10.48550/arxiv.2612.09733"
doi_type: arxiv-repository-doi
arxiv: "2612.09733v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.09733"
latest_url: "https://arxiv.org/abs/2612.09733"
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
digest_date: 2026-12-08
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "7c712af9942397850c62943113c484dfb2882998deaa43c49ec301e11651f23f"
arxiv_abs_html_sha256: "80607252abbb13bbb42db824303b53370b3cc42b0689ea3dec50044bde6b9b1a"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# The Direction-Radius Law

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

- `Digest: December 8`; ledger line 282; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **The Direction-Radius Law** · P2
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Discovers that in trained decoder-only transformers, centered hidden-state log-radius is nearly affine in unit direction ($\log r \approx c + \mathbf{w}^{\top}\hat{\mathbf{u}}$), defining a smooth codimension-one activation manifold verified by 'affine replacement' (preserving token direction while splicing predicted radius into the unchanged model suffix). Across six decoder-only models from 124M to 7B parameters, a single learned axis explains more than 92.7% of held-out variance in log-radius while model computation depends on and maintains this regularity. ([abstract](https://arxiv.org/abs/2612.09733))
- `Digest: December 8` relevance and boundary cell (verbatim): Uncovers a strong, causally tested geometric coupling between residual-stream direction and norm across scales, informing norm-preserving interpretability interventions and activation geometry. Abstract-only: omits model identities, layerwise breakdowns, exact downstream loss or perplexity deltas under affine replacement, and out-of-distribution tests. ([abstract](https://arxiv.org/abs/2612.09733))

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

- Current record page: https://arxiv.org/abs/2612.09733
- Versioned PDF: https://arxiv.org/pdf/2612.09733v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.09733 (captured bytes SHA-256 `7c712af9942397850c62943113c484dfb2882998deaa43c49ec301e11651f23f`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.09733.html` (SHA-256 `80607252abbb13bbb42db824303b53370b3cc42b0689ea3dec50044bde6b9b1a`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 282

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
