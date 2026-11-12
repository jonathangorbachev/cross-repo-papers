---
type: paper
provenance: external-literature
paper_id: PPR-DOI-D79203F51FFB6E20
title: "The Silent Hyperparameter: Quantifying the Impact of Inference Backends on LLM Reproducibility"
authors: ["David Pape", "Jonathan Evertz", "Lea Schönherr"]
year: 2026
doi: "10.48550/arxiv.2605.19537"
doi_type: arxiv-repository-doi
arxiv: "2605.19537v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2605.19537"
latest_url: "https://arxiv.org/abs/2605.19537"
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
digest_date: 2026-11-09
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "b5911522662df19f4a4d64377ebd679fe3cc9c56b790fe1296d5439caeb0bd34"
arxiv_abs_html_sha256: "98eae8d5d156633feb771bf48edea963fdf4ed839b71843ba3d0c51dd5222445"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# The Silent Hyperparameter: Quantifying the Impact of Inference Backends on LLM Reproducibility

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

- `Digest: November 9`; ledger line 305; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **The Silent Hyperparameter: Quantifying the Impact of Inference Backends on LLM Reproducibility** · P2
- `Digest: November 9` status/evidence cell (verbatim): Revision; v3; abstract; Mon listing
- `Digest: November 9` finding cell (verbatim): Holding model weights, decoding parameters and hardware constant, the paper evaluates five widely used inference engines including vLLM, SGLang and llama.cpp across open-weight models spanning 4B-30B parameters and reports that backend choice alone shifts benchmark scores by up to 16.6 percentage points and induces high rates of output disagreement. It also surveys 200 distinct engines and 35,000 ML publications, finding that the inference stack is rarely reported, and traces the divergence to system-level optimizations such as prefix caching, CUDA graphs, custom kernels and engine-specific logit processing defaults. ([abstract](https://arxiv.org/abs/2605.19537))
- `Digest: November 9` relevance and boundary cell (verbatim): Any 9D comparison of checkpoints, data mixtures or training methods is exposed to this confound, so a benchmark delta smaller than the backend spread cannot be read as a property of the learner. Abstract-only: the study holds weights and hardware fixed but reports no per-task breakdown, no seed-level variance decomposition, and no evidence about which engine is closest to a reference implementation. ([abstract](https://arxiv.org/abs/2605.19537))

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

- Current record page: https://arxiv.org/abs/2605.19537
- Versioned PDF: https://arxiv.org/pdf/2605.19537v3
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.19537 (captured bytes SHA-256 `b5911522662df19f4a4d64377ebd679fe3cc9c56b790fe1296d5439caeb0bd34`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 305

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

