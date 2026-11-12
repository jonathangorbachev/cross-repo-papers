---
type: paper
provenance: external-literature
paper_id: PPR-DOI-34AA1BDB5008AD7B
title: "NeuroActiSep: Detecting Factual Hallucinations from Feed-Forward Neurons in a Single Pass"
authors: ["Ali Derogar Odolou", "Reza Nazari", "Mostafa Salehi"]
year: 2026
doi: "10.48550/arxiv.2609.14448"
doi_type: arxiv-repository-doi
arxiv: "2609.14448v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2609.14448"
latest_url: "https://arxiv.org/abs/2609.14448"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f"
datacite_json_sha256: "06882b32b6efadd7aa349a3c202df38319ce49e99dcc8d6f3ab24a62cf33b197"
arxiv_abs_html_sha256: "138d932d9fbecf5109eddada0d3397d6c91c6816af4c4fdb16242fe6c38a397b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# NeuroActiSep: Detecting Factual Hallucinations from Feed-Forward Neurons in a Single Pass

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

- `Digest: November 10`; ledger line 365; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **NeuroActiSep: Detecting Factual Hallucinations from Feed-Forward Neurons in a Single Pass** · P2
- `Digest: November 10` status/evidence cell (verbatim): Revision; v2; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Ranks feed-forward neurons at the final prompt token using a neuron selection dataset built from CounterFact and transfers the selected neuron identities to train hallucination classifiers on other factual question-answering datasets. The authors report that probes trained on features from sparse sets of selected neurons perform on par with probes trained on internal representations, that randomly drawn neuron sets are also competitive at larger budgets, and that selection helps mainly in extremely sparse sets. ([abstract](https://arxiv.org/abs/2609.14448))
- `Digest: November 10` relevance and boundary cell (verbatim): A negative-leaning result about neuron-level selection for a single-pass detector, useful because it compares selected against random neuron sets under the same probe, which is the control most neuron-attribution claims omit. Abstract-only: the abstract reports no accuracies, no neuron budget values and no per-dataset results, so the parity claim cannot be checked from it. ([abstract](https://arxiv.org/abs/2609.14448))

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

- Current record page: https://arxiv.org/abs/2609.14448
- Versioned PDF: https://arxiv.org/pdf/2609.14448v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-08.xml` (SHA-256 `87cf011cd66e43488e59e6c376c5bcbc56a84ec8feadf908467421a475dae19f`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2609.14448 (captured bytes SHA-256 `06882b32b6efadd7aa349a3c202df38319ce49e99dcc8d6f3ab24a62cf33b197`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 365

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

