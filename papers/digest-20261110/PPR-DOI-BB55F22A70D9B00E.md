---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BB55F22A70D9B00E
title: "A Benchmark and Layered Evaluation Protocol for Evidence-Grounded Shared Belief Updating in Connected Robotics"
authors: ["Ranulfo Bezerra", "Kimitoshi Yamazaki"]
year: 2026
doi: "10.48550/arxiv.2611.11842"
doi_type: arxiv-repository-doi
arxiv: "2611.11842v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.11842"
latest_url: "https://arxiv.org/abs/2611.11842"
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
categories: ["cs.RO", "cs.AI", "cs.CL", "cs.MA"]
primary_category: "cs.RO"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3"
datacite_json_sha256: "bfa89143fcb0836b8229993428e04b4b28ca3ed85330ab9f818af063f921f276"
arxiv_abs_html_sha256: "785348df810be56785d5d5fc54d486f448d30864351e7822ac48fb4bb01ecc22"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# A Benchmark and Layered Evaluation Protocol for Evidence-Grounded Shared Belief Updating in Connected Robotics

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

- `Digest: November 10`; ledger line 240; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **A Benchmark and Layered Evaluation Protocol for Evidence-Grounded Shared Belief Updating in Connected Robotics** · P1
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): CREG is a benchmark of 350 deterministically generated scenarios across seven regimes, each exposing a normative posterior reference at every evidence prefix and validated by an independent log-odds checker and a blinded expert audit, with nine representation conditions that separate relation content from serialization, ordering and metadata. Deleting semantic relations costs 15.3 points of strict belief-state accuracy on relation-dependent scenarios at a Holm-corrected p<0.001, an information-matched structured list outperforms the full graph while shuffling the graph does not hurt, and belief accuracy is strongly non-monotonic along the evidence sequence with mid-trajectory failures that endpoint-only evaluation cannot detect. ([abstract](https://arxiv.org/abs/2611.11842))
- `Digest: November 10` relevance and boundary cell (verbatim): It is the closest benchmark in this batch to a World 3-style belief-tracking evaluation: normative posteriors at every prefix, judge-free references, and an explicit demonstration that endpoint scoring hides mid-trajectory failure. Abstract-only: the models are open-weight instruction models on generated scenarios rather than embodied agents in a persistent world, and with one relation-ablation effect reported and no per-regime table the size of the serialization effect remains unclear. ([abstract](https://arxiv.org/abs/2611.11842))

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

- Current record page: https://arxiv.org/abs/2611.11842
- Versioned PDF: https://arxiv.org/pdf/2611.11842v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-24.xml` (SHA-256 `23e85d9a5fbb72cbdd705283a93db5a72f5445f82f46ffe2036edc41220660a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.11842 (captured bytes SHA-256 `bfa89143fcb0836b8229993428e04b4b28ca3ed85330ab9f818af063f921f276`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 240

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

