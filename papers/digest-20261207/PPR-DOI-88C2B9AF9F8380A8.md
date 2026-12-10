---
type: paper
provenance: external-literature
paper_id: PPR-DOI-88C2B9AF9F8380A8
title: "HaarSAE: A Concept Is a Neighbourhood, Not an Atom"
authors: ["Andrzej Bedychaj", "Adam Wróbel", "Łukasz Struski", "Marek Śmieja", "Marcin Kurdziel", "Jacek Tabor"]
year: 2026
doi: "10.48550/arxiv.2612.07792"
doi_type: arxiv-repository-doi
arxiv: "2612.07792v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07792"
latest_url: "https://arxiv.org/abs/2612.07792"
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
digest_date: 2026-12-07
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "f7ed6c8251f3517e42e8162d026f1bfb67fe256b807fc1883e256e05da9e85b2"
arxiv_abs_html_sha256: "ee50aa871fa9ab5259a33666ab56615b93ea58975641d1686c0f782348648718"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# HaarSAE: A Concept Is a Neighbourhood, Not an Atom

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

- `Digest: December 7`; ledger line 221; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **HaarSAE: A Concept Is a Neighbourhood, Not an Atom** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; abstract; Mon listing
- `Digest: December 7` finding cell (verbatim): HaarSAE organizes a top-k SAE dictionary into a fixed binary tree during training via a reverse-annealed Haar-wavelet proximity loss on sibling post-ReLU activations that decays to zero by training end, preserving plain reconstruction and standard inference. On ImageNet ViT features, it matches the flat baseline (ΔFVU ≈ 0.001) while producing semantically aligned subtrees whose aggregated activations retain almost all class information and whose ablation harms classification more than ablating equal numbers of random atoms. ([abstract](https://arxiv.org/abs/2612.07792))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly relevant to mechanistic interpretability and SAE feature geometry, addressing atom splitting by learning semantic neighborhoods without test-time architectural or sparsity constraints. Abstract-only: lacks dictionary widths, k values, seed counts, classification accuracy deltas, and comparisons with Matryoshka or hierarchical SAEs. ([abstract](https://arxiv.org/abs/2612.07792))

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

- Current record page: https://arxiv.org/abs/2612.07792
- Versioned PDF: https://arxiv.org/pdf/2612.07792v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07792 (captured bytes SHA-256 `f7ed6c8251f3517e42e8162d026f1bfb67fe256b807fc1883e256e05da9e85b2`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07792.html` (SHA-256 `ee50aa871fa9ab5259a33666ab56615b93ea58975641d1686c0f782348648718`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 221

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
