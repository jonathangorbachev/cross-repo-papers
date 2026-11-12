---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6B3B9494BA8BF164
title: "From Architecture to Output: Testing the Structural Origins of Hallucination and the Amplifying Role of Data"
authors: ["Md. Rejaul Korim Sadi", "Toufiqur Rahman Tasin", "Golam Mostofa Naeem"]
year: 2026
doi: "10.48550/arxiv.2606.07537"
doi_type: arxiv-repository-doi
arxiv: "2606.07537v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2606.07537"
latest_url: "https://arxiv.org/abs/2606.07537"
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
digest_date: 2026-11-11
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803"
datacite_json_sha256: "c77d77fa6d47391c7068662e63d318df583262aebcbf13a0e005216debad815c"
arxiv_abs_html_sha256: "483fac3466b861e51737aabaf3c88ad778270cf9b552ac952b3c9aca450d1095"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# From Architecture to Output: Testing the Structural Origins of Hallucination and the Amplifying Role of Data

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

- `Digest: November 11`; ledger line 304; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **From Architecture to Output: Testing the Structural Origins of Hallucination and the Amplifying Role of Data** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v3; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Holding pretraining data, tokenizer and scale fixed, the paper swaps attention for a state-space mixer across five Pythia/Mamba pairs from 130M to 2.8B parameters and four further attention models on 111 facts presented with a planted false or planted true statement, and finds free-recall failure unchanged while from 410M upwards every attention model repeats the planted falsehood more often than its matched state-space model (2.8B: 650 versus 566 of 666 items, p = 2.5e-20). In a second study replacing the first wrong fact in 111 erroneous answers from three instruction-tuned models, the correct fact cuts the share of answers with a downstream error from 92.5% to 48.1%, but a different wrong fact works as well (p = 0.38), and the models give the right answer in isolation on only 2 of 111 items. ([abstract](https://arxiv.org/abs/2606.07537))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a rare design that separates an architectural mechanism from a data-side amplifier with matched pretraining data, tokenizer and scale, which is the control 9D's mechanism-versus-outcome question needs before crediting a component. Abstract-only: only sampling access is used, the facts and datasets are constructed, and nothing is trained or selected, so the abstract cannot establish that the prefix-repair effect transfers to natural long-tail queries or that a data intervention would reduce hallucination in deployment. ([abstract](https://arxiv.org/abs/2606.07537))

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

- Current record page: https://arxiv.org/abs/2606.07537
- Versioned PDF: https://arxiv.org/pdf/2606.07537v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-05.xml` (SHA-256 `1f39f5f69080b0ee9b21201f824e9e06dc84e0c9ae53bbf09bd2c38cb501f803`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2606.07537 (captured bytes SHA-256 `c77d77fa6d47391c7068662e63d318df583262aebcbf13a0e005216debad815c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 304

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

