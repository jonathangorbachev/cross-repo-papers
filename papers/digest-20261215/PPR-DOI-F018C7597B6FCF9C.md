---
type: paper
provenance: external-literature
paper_id: PPR-DOI-F018C7597B6FCF9C
title: "Algorithmic Scaling Laws: Why Algorithmic Complexity, Not Smoothness, Controls Neural Network Size"
authors: ["Anastasis Kratsios", "Simone Brugiapaglia", "Bum Jun Kim", "Gregory Cousins", "Haitz Sáez de Ocáriz Borde"]
year: 2026
doi: "10.48550/arxiv.2606.26705"
doi_type: arxiv-repository-doi
arxiv: "2606.26705v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2606.26705"
latest_url: "https://arxiv.org/abs/2606.26705"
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
categories: ["cs.LG", "cs.AI", "cs.LO", "math.NA"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "897953a7a7d2cfb52b0f1d2ef0e798e5631f466a5df63883a007131152484139"
datacite_json_sha256: "bd7afc45669bedb33edc6488478e73b9b696df8d90c87ec51dcceface288b4e1"
arxiv_abs_html_sha256: "d284c4247a42ee17e377228f1ab31fbfff7529f32a9f456b117779e35fa6bb44"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Algorithmic Scaling Laws: Why Algorithmic Complexity, Not Smoothness, Controls Neural Network Size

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

- `Digest: December 15`; ledger line 116; section: Pre-training; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Algorithmic Scaling Laws: Why Algorithmic Complexity, Not Smoothness, Controls Neural Network Size** · P1
- `Digest: December 15` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: December 15` finding cell (verbatim): Proves a quantitative circuit-to-NN compilation theorem bounding depth, width, and non-zero parameters of feedforward networks by the depth, width, and gate count of real-valued circuits computing f to accuracy epsilon > 0, and proves that parallelizable definable architectures (allowing attention and layer normalization) are universal approximators iff they contain a non-affine nonlinearity. On shortest-path computation over k-vertex graphs, compiling a tropical dynamic-programming circuit yields O(log(1/epsilon)) non-zero parameters for fixed k versus O~(epsilon^{-c k^2}) for generic Lipschitz approximation (c > 0). ([abstract](https://arxiv.org/abs/2606.26705))
- `Digest: December 15` relevance and boundary cell (verbatim): Reframes neural scaling laws around algorithmic circuit complexity rather than smoothness regularity while extending universality theory to Transformer components like attention and layer normalization. Abstract-only: establishes expressivity bounds only, leaving unaddressed optimization learnability, gradient-descent reachability, and empirical parameter-scaling validation. ([abstract](https://arxiv.org/abs/2606.26705))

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

- Current record page: https://arxiv.org/abs/2606.26705
- Versioned PDF: https://arxiv.org/pdf/2606.26705v2
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-00.xml` (SHA-256 `897953a7a7d2cfb52b0f1d2ef0e798e5631f466a5df63883a007131152484139`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.26705 (captured bytes SHA-256 `bd7afc45669bedb33edc6488478e73b9b696df8d90c87ec51dcceface288b4e1`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2606.26705.html` (SHA-256 `d284c4247a42ee17e377228f1ab31fbfff7529f32a9f456b117779e35fa6bb44`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 116

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
