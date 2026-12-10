---
type: paper
provenance: external-literature
paper_id: PPR-DOI-88FC69ED2DE281AB
title: "Recursive Self-Improvement of Large Language Models: A Meta-Analysis"
authors: ["Eduardo C. Garrido-Merchan"]
year: 2026
doi: "10.48550/arxiv.2612.14864"
doi_type: arxiv-repository-doi
arxiv: "2612.14864v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14864"
latest_url: "https://arxiv.org/abs/2612.14864"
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
digest_date: 2026-12-10
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "39f17934c8d9b1e76263c1b426f1ba615d5d3ed772bdf1f10810f130b4b69bc8"
arxiv_abs_html_sha256: "211a0da4ce6f40a8b623fb7af6091a9529668a75d1232b72d636db59ad822d3e"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Recursive Self-Improvement of Large Language Models: A Meta-Analysis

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

- `Digest: December 10`; ledger line 143; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Recursive Self-Improvement of Large Language Models: A Meta-Analysis** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Across 720 outcome series from 55 studies (screened from 3,452 records, 134 in frame at k = 0.81) on verifiable math and programming benchmarks, the meta-analysis finds that weight-updating recursive self-improvement raises the paired log odds of a correct answer by 0.35 (95% CI 0.24 to 0.45) for multi-round loops, 0.18 for single-round loops, and 0.63 for online reinforcement-learning loops, with every prediction interval including losses. Among recorded moderators, only loop type survives Holm multiple-testing correction (Wald p = 0.002, Holm p = 0.046) as an exploratory association, single- and multi-round loops do not differ at equal round counts, and three-round series show shrinking increments without acceleration. ([full text](https://arxiv.org/pdf/2612.14864v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Directly informs post-training and AI-trajectory debates by putting heterogeneous self-improvement reports onto a common paired log-odds scale and showing that published multi-round loops exhibit diminishing returns consistent with base-model coverage limits rather than compounding acceleration. Sharp boundary: observational meta-regression cannot isolate causal design effects, key theoretical parameters (precision ratio alpha/beta, step size eta, coverage kappa) and item-level pairing phi are unreported in primary studies, few studies include compute-matched controls, and empirical details in pages 10 to 35 are omitted from the provided excerpt. ([full text](https://arxiv.org/pdf/2612.14864v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Corpus size after duplicate screening and blind duplicate full-text extraction — 720 outcome series from 55 studies (p. 1): "Full-text extraction with a blind duplicate check yielded 720 outcome series from 55 studies."
- Pooled log-odds-ratio gains across loop types and prediction intervals — 0.35 (95% CI 0.24 to 0.45) multi-round; 0.18 single-round; 0.63 online RL (p. 1): "Multi-round loops raise the log odds of a correct answer by 0.35 (95% CI 0.24 to 0.45), single rounds by 0.18 and online reinforcement-learning loops by 0.63, and every prediction interval includes losses."
- Only loop type survives multiple-testing correction, reflecting round count — Holm p = 0.046 (Wald p = 0.002, df = 27.4) (p. 1): "Only the type of loop survives correction for multiple testing, as an exploratory moderator. At equal round count single-round and multi-round loops do not differ, so the difference reflects additional rounds."
- Three-round trajectory shows shrinking increments and no acceleration — Shrinking increments over three rounds (p. 1): "On series reporting three rounds the increments shrink, consistent with recursion limited by the coverage of the base model, and the mean trajectory shows no acceleration."

- Boundary (search pipeline): In the provided excerpt, pages 10 to 35 (covering Section 6 empirical tables, heterogeneity statistics, publication bias checks, and sensitivity analyses) are omitted, leaving exact I^2/tau^2, prediction interval bounds, and compute-matched subgroup counts unverified beyond the abstract and Appendix C/D. Moderator findings remain observational across heterogeneous studies.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14864v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14864
- Versioned PDF: https://arxiv.org/pdf/2612.14864v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14864 (captured bytes SHA-256 `39f17934c8d9b1e76263c1b426f1ba615d5d3ed772bdf1f10810f130b4b69bc8`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14864.html` (SHA-256 `211a0da4ce6f40a8b623fb7af6091a9529668a75d1232b72d636db59ad822d3e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 143

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
