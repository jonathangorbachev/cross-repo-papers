---
type: paper
provenance: external-literature
paper_id: PPR-DOI-43A7FB77C26C5C2D
title: "Are Time Series Foundation Models Ready for Real-World Deployment? A Benchmark of Real-World Laws, Paths and Events"
authors: ["Xihao Piao", "Zheng Chen", "Yasuko Matsubara", "Yasushi Sakurai"]
year: 2026
doi: "10.48550/arxiv.2612.07139"
doi_type: arxiv-repository-doi
arxiv: "2612.07139v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07139"
latest_url: "https://arxiv.org/abs/2612.07139"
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
digest_date: 2026-12-07
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df"
datacite_json_sha256: "12132b855f59138b7e8de4f7cb9e8a15731c42371e16621831fe53f561cde95e"
arxiv_abs_html_sha256: "48821f8ff3adf13eb082ec2503fb9696c794a1a3b31ac85fc348008ce11dcbe7"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Are Time Series Foundation Models Ready for Real-World Deployment? A Benchmark of Real-World Laws, Paths and Events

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

- `Digest: December 7`; ledger line 271; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Are Time Series Foundation Models Ready for Real-World Deployment? A Benchmark of Real-World Laws, Paths and Events** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): On 54 scored 2026 tasks whose evaluation windows post-date model release, five quantile-only TSFMs achieve 0.48–0.59 times seasonal naive's WQL yet succeed on only 15–21% of windows as delivered (vs. 21% for seasonal naive, 30% for block bootstrap, and 0–8% for three sample-path TSFMs), while WQL and deployment success select different winners on 33% of non-tied system pairs (vs. 8% between WQL and MASE). Broken documented laws are the first failure in 54% of quantile-only windows—where a post-hoc fix (rounding, clipping, monotonic totals, and reconciliation) lifts quantile-only success to 33–41%, leaving wrong threshold decisions as their top post-fix failure in 28–31% of windows—while sample-path TSFMs pass path realism on 13–31% of tasks with native paths (rising to 39–52% when rebuilt from quantiles via the Schaake wrapper). ([full text](https://arxiv.org/pdf/2612.07139v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Essential benchmark for time-series foundation model deployment and evaluation, showing that per-step quantile accuracy (WQL) misses constraint violations, unrealistic trajectory roughness, and joint threshold events that govern downstream usability and action costs. Sharp boundaries: quantile-only TSFMs depend on a fixed Schaake wrapper for joint checks (which caps even the exact synthetic forecast at 54% vs 78% for native exact paths), the main 33–41% law-fix score and action pricing are post-hoc analyses after seeing v1.0 scores (where pre-registered v1.0 quantile-only success was 0.17–0.22), and primary tables report default settings with seed 0 (three seeds in Table 23). ([full text](https://arxiv.org/pdf/2612.07139v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Quantile-only TSFMs halve seasonal naive WQL on 2026 tasks yet match or trail seasonal naive and block bootstrap in as-delivered usability. — 0.48–0.59× WQL; 15–21% vs 21% (naive) & 30% (bootstrap) (p. 2): "On the 2026 tasks, five quantile-only TSFMs have about half the WQL of seasonal naive (0.48–0.59 times), yet as delivered they succeed on 15–21% of windows, against 21% for seasonal naive and 30% for copying random past blocks of the series."
- WQL and deployment success pick different winners on a third of non-tied system pairs on 2026 tasks, far more than WQL vs MASE. — 33% (28–39%) vs 8% (7–9%) (p. 5): "Compared task by task, WQL and success pick different winners on 33% of the system pairs where neither measure ties (95% interval from resampling tasks: 28–39%), against 8% (7–9%) for two per-step error measures, WQL and MASE."
- A broken documented law is the first failure in 54% of quantile-only windows on 2026 tasks before post-processing. — 54% of windows (p. 5): "For the quantile-only TSFMs on the 2026 tasks, a broken documented law (a fact or relation) is the first failure in 54% of windows."
- Native sample-path TSFMs pass realism on only 13–31% of 2026 tasks, rising to 39–52% when reduced to quantiles and rebuilt with the Schaake wrapper. — 13–31% own paths vs 39–52% Schaake wrapper (p. 7): "Across the 2026 tasks, the sample-path TSFMs pass the realism check on 13–31% of tasks with their own paths, and on 39–52% when their forecasts are reduced to quantiles and rebuilt by the same wrapper, a check we added after the main results (Table 5)."

- Boundary (search pipeline): Pages 8–26 (detailed domain/ablation/pricing appendices) are omitted from the provided excerpt; quantile-only TSFMs rely on an external Schaake wrapper for path checks, and the headline 33–41% law-fix score, sample-path Schaake comparison, and 10-action cost pricing were all introduced post hoc after inspecting v1.0 results (under pre-registered v1.0, quantile-only success on 2026 tasks was 0.17–0.22).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07139v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07139
- Versioned PDF: https://arxiv.org/pdf/2612.07139v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-02.xml` (SHA-256 `6e219904dda2722509bb23ef280299e01b41485126a3d23ae4a8497a2ae100df`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07139 (captured bytes SHA-256 `12132b855f59138b7e8de4f7cb9e8a15731c42371e16621831fe53f561cde95e`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07139.html` (SHA-256 `48821f8ff3adf13eb082ec2503fb9696c794a1a3b31ac85fc348008ce11dcbe7`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 271

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
