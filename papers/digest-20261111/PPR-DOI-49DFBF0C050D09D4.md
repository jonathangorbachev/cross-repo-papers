---
type: paper
provenance: external-literature
paper_id: PPR-DOI-49DFBF0C050D09D4
title: "Do Language Models Feel the Sentiment? Investigating Emotion Vectors"
authors: ["Ali Hassan Khan", "Saad Bin Ather", "Muhammad Saif", "Maryam Bashir", "Hajra Waheed"]
year: 2026
doi: "10.48550/arxiv.2611.13744"
doi_type: arxiv-repository-doi
arxiv: "2611.13744v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13744"
latest_url: "https://arxiv.org/abs/2611.13744"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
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
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "51de6ac491602a1645d62538fcba3ec58ebb1c3f35780a4998b42b0d2d9adfde"
arxiv_abs_html_sha256: "57ac149d32a1bbe61fc7917b59f70ccd0d3e0c054e21776b6c7e7f005db7d59a"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Do Language Models Feel the Sentiment? Investigating Emotion Vectors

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

- `Digest: November 11`; ledger line 316; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Do Language Models Feel the Sentiment? Investigating Emotion Vectors** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; abstract; Wed listing
- `Digest: November 11` finding cell (verbatim): Eight emotion directions extracted from GoEmotions in Qwen2.5-0.5B-Instruct and Qwen2.5-3B-Instruct are evaluated through sentiment probing, activation interventions and supervised correction, with emotion-only probes achieving 88.66% and 90.70% accuracy on binary TweetEval. In exploratory matched-ablation experiments raw emotion-space removal causes 2.39 and 1.10 percentage points more accuracy loss than matched isotropic random-subspace removal for the 0.5B and 3B models, all four TweetEval raw and denoised effects survive Holm adjustment while an SST-2 extension shows excess losses of 0.66 and 0.57 points with none surviving, and frozen correction classifiers on Amazon Polarity reviews improve over uncorrected Qwen but do not consistently beat margin-only baselines. ([abstract](https://arxiv.org/abs/2611.13744))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a good template for the recoverability-versus-causal-use distinction: probe accuracy, matched-ablation causality and downstream correction value are reported as three separate claims, and the matched isotropic random-subspace control is the comparison interpretability work usually omits. Abstract-only: two small Qwen models on sentiment tasks cannot establish a uniquely emotional mechanism, as the authors state. ([abstract](https://arxiv.org/abs/2611.13744))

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

- Current record page: https://arxiv.org/abs/2611.13744
- Versioned PDF: https://arxiv.org/pdf/2611.13744v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13744 (captured bytes SHA-256 `51de6ac491602a1645d62538fcba3ec58ebb1c3f35780a4998b42b0d2d9adfde`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 316

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

