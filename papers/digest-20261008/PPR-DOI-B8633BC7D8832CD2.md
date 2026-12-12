---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B8633BC7D8832CD2
title: "LEVER: Adaptive Cost-Aware Proof Search Over AND/OR Graphs"
authors: ["Nihal Jain", "Shuangjie Yao", "Begum Cicekdag", "Zhuo Zhang", "Suman Jana"]
year: 2026
doi: "10.48550/arxiv.2610.11862"
doi_type: arxiv-repository-doi
arxiv: "2610.11862v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11862"
latest_url: "https://arxiv.org/abs/2610.11862"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: October 7–8
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551"
datacite_json_sha256: "8ee46033cb064512f2514df0e39ead3954123123b37a33dd5bae92f77b5ae4db"
arxiv_abs_html_sha256: "7b2db2dbba1c25df0ba7ab2653359753d4eece88e3051226018aa4fdab0daaa0"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# LEVER: Adaptive Cost-Aware Proof Search Over AND/OR Graphs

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

- `Digest: October 7–8`; ledger line 521; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **LEVER: Adaptive Cost-Aware Proof Search Over AND/OR Graphs** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): At a matched $3 budget on 80 PutnamBench problems LEVER solves 96.3% versus 80.0% for the NearAI agent and costs 34% less ($0.95 vs $1.44); optimizing topical impurity at lambda=0.1 gives a 42% reduction at $1.85 versus 33% for post-hoc refactoring at $2.88, with per-problem reduction SD 32 versus 101. ([full text](https://arxiv.org/pdf/2610.11862v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): A direct, matched-budget comparator for Lean proof search and for whether optimizing an objective during search beats post-hoc repair; but the cost gap is pricing-dependent and the quality comparison is built on the baseline agent's own proofs. ([full text](https://arxiv.org/pdf/2610.11862v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Cost and solve rate at a matched $3 budget on 80 PutnamBench problems — 80.0% -> 96.3% solved; average cost $1.44 -> $0.95 (-34%) (p. 2): "raises the solve rate under a $3 budget from 80.0% to 96.3% while reducing average cost from $1.44 to $0.95, a 34% reduction."
- Solve-and-save rather than a trade-off — 96.3% vs 80.0% solved, 34% less cost (p. 7): "solves 96.3% of the problems, against 80.0% for NearAI, and costs 34% less."
- Search-time impurity optimization versus post-hoc refactoring — 42% purer at $1.85 vs 33% at $2.88 (about two-thirds the cost) (p. 9): "At λ = 0.1, L EVER’s proofs are 42% purer, at $1.85,
about two-thirds of + Refactor’s cost."
- Refactoring baseline on impurity — 33% reduction at $2.88 per problem (p. 9): "Our + Refactor baseline reduces
impurity by 33% at $2.88 per problem."
- Reliability of per-problem impurity reduction — SD 32 points for LEVER vs 101 for + Refactor (p. 9): "the standard deviation of its
per-problem reduction is 32 points, against 101 for + Refactor"
- Length optimization approaches refactoring but costs more — 21% shorter at $2.59 (vs refactoring 31% at $1.83) (p. 8): "approaches + Refactor: its proofs are 21% shorter, though at a higher cost of $2.59"

- Boundary (search pipeline): Does not establish that search-time objective optimization beats post-hoc refactoring on all metrics (it only approaches refactoring on proof length, at higher cost), nor that the impurity metric is the mathematical purity notion it proxies; the headline cost advantage is pricing-dependent and the quality comparison is not independent of the comparator.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.11862v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.11862
- Versioned PDF: https://arxiv.org/pdf/2610.11862v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-20.xml` (SHA-256 `c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11862 (captured bytes SHA-256 `8ee46033cb064512f2514df0e39ead3954123123b37a33dd5bae92f77b5ae4db`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 521

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

