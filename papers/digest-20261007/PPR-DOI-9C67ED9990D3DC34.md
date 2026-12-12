---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9C67ED9990D3DC34
title: "RAM-Net: Linear-Time Sequence Modeling with Sparsely Addressable State"
authors: ["Kaicheng Xiao", "Haotian Li", "Liran Dong", "Guoliang Xing"]
year: 2026
doi: "10.48550/arxiv.2602.11958"
doi_type: arxiv-repository-doi
arxiv: "2602.11958v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2602.11958"
latest_url: "https://arxiv.org/abs/2602.11958"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: October 7
digest_section: "CELL and 9D memory architecture"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb"
datacite_json_sha256: "5485be455ea00f7cc2032e5c5356b43c3ba46ecb4a2625ca270c9893bac08b04"
arxiv_abs_html_sha256: "0e17c2f53fb05016ec7956eb4e954e090a61c6917701804b7fc6b71da0d2bbaf"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# RAM-Net: Linear-Time Sequence Modeling with Sparsely Addressable State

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

- `Digest: October 7`; ledger line 306; section: CELL and 9D memory architecture; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7` paper/priority cell (verbatim): **RAM-Net: Linear-Time Sequence Modeling with Sparsely Addressable State** · P2
- `Digest: October 7` status/evidence cell (verbatim): Revision; v2; abstract
- `Digest: October 7` finding cell (verbatim): The authors propose RAM-Net, which replaces dense access to a shared recurrent state with sparse address-based access: the state is a fixed-size array of independent slots and an Address Decoder maps each key or query to a sparse address selecting a small subset of slots to write to or read from at each step, suppressing inter-token interference by directing non-overlapping addresses to disjoint slots. RAM-Net is reported to outperform strong recurrent baselines on fine-grained long-range retrieval and achieve the lowest perplexity with competitive commonsense reasoning while accessing fewer state elements per step than all baselines, 8× fewer than Mamba2. ([abstract](https://arxiv.org/abs/2602.11958))
- `Digest: October 7` relevance and boundary cell (verbatim): It matters to the CELL and 9D memory topics as prior art for addressed reads and writes over a bounded recurrent state, an explicit address/value/decoder factorization, and interference suppression via disjoint slot assignment. Abstract-only: no benchmark tables, model sizes, training budgets or matched-compute controls appear, so the efficiency and recall claims cannot be weighed against spectral-read memory designs. ([abstract](https://arxiv.org/abs/2602.11958))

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

- Current record page: https://arxiv.org/abs/2602.11958
- Versioned PDF: https://arxiv.org/pdf/2602.11958v2
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-00.xml` (SHA-256 `5fc4d174c5ee3f1c9924c951b1219fcfec7aaf9d723f8e07c8c0c61f279ab3fb`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.11958 (captured bytes SHA-256 `5485be455ea00f7cc2032e5c5356b43c3ba46ecb4a2625ca270c9893bac08b04`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 306

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

