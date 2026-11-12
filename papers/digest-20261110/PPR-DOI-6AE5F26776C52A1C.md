---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6AE5F26776C52A1C
title: "Bulk-edge sticking beyond the Perron mode in Gaussian softmax attention"
authors: ["Alexander Jerschow"]
year: 2026
doi: "10.48550/arxiv.2609.23949"
doi_type: arxiv-repository-doi
arxiv: "2609.23949v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2609.23949"
latest_url: "https://arxiv.org/abs/2609.23949"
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
categories: ["math.PR"]
primary_category: "math.PR"
digest_date: 2026-11-10
digest_section: "Pseudospectra, nonnormality, and hidden amplification"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P3
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "0919958e387bd02350d4dfc805d53f581430344a3d142e2ebd1542c314551d76"
arxiv_abs_html_sha256: "545404af54cc15cdff18d03ea05c73471087b9857af1d872fa490a1ba59d4f0d"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Bulk-edge sticking beyond the Perron mode in Gaussian softmax attention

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

- `Digest: November 10`; ledger line 423; section: Pseudospectra, nonnormality, and hidden amplification; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Bulk-edge sticking beyond the Perron mode in Gaussian softmax attention** · P3
- `Digest: November 10` status/evidence cell (verbatim): Revision; v3; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): For row-softmax self-attention with independent Gaussian query and key weights in the proportional regime, the authors prove that no nonleading outliers persist: the rescaled squared singular value converges in probability to the upper edge of the bulk law for every fixed k >= 2, uniformly over any deterministic sublinear number of leading non-Perron indices. The proof uses an exact decomposition of the softmax normalization and the outside-support local law, and derives a scalar formula for that edge which recovers the explicit square-model formula of earlier work, including its physical branch. ([abstract](https://arxiv.org/abs/2609.23949))
- `Digest: November 10` relevance and boundary cell (verbatim): The result is a control on the outlier claims that any spectral reading of attention weights, a tool 9D's nonnormal-amplification and representation-geometry work would use, has to survive. Abstract-only: it is a Gaussian single-layer theorem in the proportional regime, so it says nothing about trained weights, finite width, deeper stacks or any downstream learning decision. ([abstract](https://arxiv.org/abs/2609.23949))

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

- Current record page: https://arxiv.org/abs/2609.23949
- Versioned PDF: https://arxiv.org/pdf/2609.23949v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.23949 (captured bytes SHA-256 `0919958e387bd02350d4dfc805d53f581430344a3d142e2ebd1542c314551d76`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 423

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

