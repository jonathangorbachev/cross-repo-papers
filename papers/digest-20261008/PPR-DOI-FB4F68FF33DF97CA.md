---
type: paper
provenance: external-literature
paper_id: PPR-DOI-FB4F68FF33DF97CA
title: "The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules"
authors: ["Litao Hu", "Yutong Tang"]
year: 2026
doi: "10.48550/arxiv.2610.09239"
doi_type: arxiv-repository-doi
arxiv: "2610.09239v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.09239"
latest_url: "https://arxiv.org/abs/2610.09239"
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
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "971a15ccc4b7f688b0773005e8b6266046d3ac3b659cba0ee94d6a5cdcc54453"
datacite_json_sha256: "a57dd53078923a130d3602244393854627ef6d4efb91f89965b419669eb64bb9"
arxiv_abs_html_sha256: "ad0a5850eb5d1aac6b2df1b8bc9c9cbea76f9a08fae9a15b587a044c56d0aac8"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules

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

- `Digest: October 7–8`; ledger line 392; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7–8` paper/priority cell (verbatim): **The Winner's Curse in LLM Self-Improvement Loops: Selection Noise, Lock-in, and Acceptance Rules** · P1 †
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Reusing a small selection set overstates progress: greedy loops' final selection-set scores exceeded held-out accuracy by 13-20 points at 16 items and 1-5 points at 256, and GEPA reported 38.8 points on TREC for a real 19.2 with 16 validation items. The winner's curse has the size the noise model predicts, incumbent inflation reaches 13.6 +/- 1.7 points at n=16, and none of the tested acceptance rules beat greedy acceptance over whole runs. ([full text](https://arxiv.org/pdf/2610.09239v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Quantifies selection-set overstatement and evaluation-size resolution for any keep-the-best-over-a-proxy decision, with a winner's-curse model and a held-out audit as directly reusable instruments. It yields no superior acceptance rule and studies instruction rewrites rather than datapoint value or closed-loop learning. ([full text](https://arxiv.org/pdf/2610.09239v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Greedy loops' final selection-set scores exceed held-out accuracy, shrinking with evaluation size — 13-20 points (n=16); 1-5 points (n=256) (p. 1): "the final selection-set score of greedy loops exceeded held-out accuracy by 13 to 20 points with
16 selection items and by 1 to 5 points with 256"
- At the smallest evaluation set the pre-registered greedy loops report gains and lose held-out accuracy — -0.6 +/- 0.7 points while selection scores rose 12.5 (p. 8): "Greedy loops at n = 16 ended 0.6 ± 0.7 points below the seed,
with four of eight seeds losing, while their selection-set scores rose by 12.5 points."
- A prompt optimizer's validation score overstated its real gain at 16 validation items — 38.8 reported vs 19.2 real (TREC) (p. 9): "With 16 items it put the improvement at 38.8 points on TREC for a real
19.2"
- Incumbent inflation on a reused selection set rises over generations and shrinks with n — 13.6 +/- 1.7 (n=16), 7.2 +/- 1.1 (n=64), 1.7 +/- 0.6 (n=256) (p. 7): "After 11 to 20 generations it is 13.6 ± 1.7 points at n = 16, 7.2 ± 1.1 at n = 64 and 1.7 ± 0.6 at
n = 256"
- A small audit set of items never used for selection removes the average bias of the reported gain — RMSE 15.5 to 5.7 points (p. 11): "It removes
the bias of the reported gain and reduces its root-mean-square error from 15.5 to 5.7 points."

- Boundary (search pipeline): Does not establish an acceptance rule that beats greedy acceptance over whole runs, does not model lock-in dynamics, and does not study datapoint selection or closed-loop robot learning (the artifacts are instructions and the tasks are three classification/math benchmarks). The audit correction removes the average bias but leaves single-run errors of about 6 points, and several supporting measures are exploratory.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.09239v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.09239
- Versioned PDF: https://arxiv.org/pdf/2610.09239v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-13.xml` (SHA-256 `971a15ccc4b7f688b0773005e8b6266046d3ac3b659cba0ee94d6a5cdcc54453`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.09239 (captured bytes SHA-256 `a57dd53078923a130d3602244393854627ef6d4efb91f89965b419669eb64bb9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 392

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

