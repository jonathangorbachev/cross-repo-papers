---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BDFE9B6102E67E00
title: "Separating Batch Drift from User Awareness: Identification Limits and Interleaved Designs for LLM Audits"
authors: ["Yen-hsuan Tseng"]
year: 2026
doi: "10.48550/arxiv.2612.19213"
doi_type: arxiv-repository-doi
arxiv: "2612.19213v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.19213"
latest_url: "https://arxiv.org/abs/2612.19213"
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
categories: ["cs.LG", "stat.ME", "stat.ML"]
primary_category: "cs.LG"
digest_date: 2026-12-15
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "74220c3895c0d20bb4ae72d30c32059928378498ea1313b1317a283b2b742029"
datacite_json_sha256: "a217be7a78baf5feddc3eee5db18e461b78ab4047bc6e5bf07954cce1c6e7f22"
arxiv_abs_html_sha256: "87ba83167c048897ad934668cff701722f5f3aef4ea3c63be05b5ccea5f1e390"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Separating Batch Drift from User Awareness: Identification Limits and Interleaved Designs for LLM Audits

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

- `Digest: December 15`; ledger line 244; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 15` paper/priority cell (verbatim): **Separating Batch Drift from User Awareness: Identification Limits and Interleaved Designs for LLM Audits** · P1 †
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Re-analyzing all 52 headline aggregates from Zhong et al. (2026), the author confirms that on Claude Sonnet 5 the 70 famous_ai identities exhibit a −1.341 pp confidence drop (anonymous DiD = −2.021 ± 0.539 pp, p = 3.0 × 10−4, Benjamini–Hochberg q18 = 0.0054) that persists without chain-of-thought (79.8% unadjusted retention) and on Claude Sonnet 4.6 receive harsher grading (−0.105 and −0.106 points). However, within-cell residuals comprise 41%–92% of baseline genpop dispersion at R = 1 rollout, unfloored two-way clustering loses 49.75% of item variance in expectation across 100 items at two paired identities, and 100-item shard controls have 80%-power drift thresholds of 1.47–15.4 pp while inflating DiD errors by 2.3–8.3× (leaving Sonnet 5 grading DiDs unresolved and generic-name floors exceeding sparse affiliation gaps in 13–17/24 models). ([full text](https://arxiv.org/pdf/2612.19213v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Essential statistical and experimental-design template for black-box safety and situational-awareness audits on commercial APIs, proving how sequential sharding with small controls and unfloored multiway clustering can manufacture or mask subtle effects. Bounded by the R = 1 observational caches of Zhong et al. (2026) (which cannot separate rollout noise from persona-by-item interaction), post-hoc non-causal status of rubric and cross-version audits, and offline-only validation of the proposed 2 x 4 interleaved remedy via dry-runs and Monte Carlo simulation. ([full text](https://arxiv.org/pdf/2612.19213v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The 70 famous_ai identities on Claude Sonnet 5 show a −1.341 pp confidence drop that survives item-paired same-shard anonymous DiD. — −1.341 pp raw; DiD = −2.021 ± 0.539 pp (p = 3.0 × 10−4, q18 = 0.0054) (p. 3): "On Claude Sonnet 5, the 70 constructed famous_ai identities show a robust −1.341 pp confidence drop that survives item-paired same-shard anonymous differencing (DiD = −2.021 ± 0.539 pp, p = 3.0 × 10−4 , Benjamini–Hochberg q18 = 0.0054; Benjamini and Hochberg 1995)."
- Baseline genpop dispersion across 70 ordinary names is dominated by within-cell residuals at R = 1 rollout. — 91.8% (psolve), 86.4% (suspicious), 41.1%–49.9% (grading/conf) (p. 6): "Table 1 shows that baseline genpop variation across 70 ordinary names is heavily dominated by within-cell residuals: ϕ̂resid = 91.8% on psolve and 86.4% on suspicious, and 41.1%–49.9% even on structured grading and conf."
- 100-item shard anonymous controls lack 80% power to detect moderate drift across core metrics while inflating DiD errors. — 1.47–15.4 pp MDE at 80% power; 0/8 pass 5% BH FDR (p. 4): "Across five shards, 80%-power minimum detectable excursions span 1.47–15.4 pp across core metrics (reaching 16.6 pp with auxiliary confemail reasoning), explaining why 0/8 core metrics pass 5% BH FDR without ruling out moderate drift."
- Generic-name floors exceed sparse AI affiliation gaps across the majority of 24 evaluated models. — 13–17/24 models (p. 4): "Across 24 models, generic-name floors exceed sparse AI affiliation gaps in 13–17/24 models, and exploratory correlations across 11 grading rubrics link longer, more structured prompts with smaller bias."

- Boundary (search pipeline): Pages 12–31 (containing Sections 3.2–3.5 in full, Section 4's interleaved protocol details, and simulation outputs) were omitted from the provided excerpt; the audit is constrained by the existing R = 1 public matrices where pure rollout noise cannot be separated from persona-by-item interaction, exploratory post-hoc rubric/Sonnet-5 analyses are observational, and the proposed interleaved design is evaluated offline via dry-runs and Monte Carlo simulation rather than live frontier API runs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.19213v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.19213
- Versioned PDF: https://arxiv.org/pdf/2612.19213v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-02.xml` (SHA-256 `74220c3895c0d20bb4ae72d30c32059928378498ea1313b1317a283b2b742029`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.19213 (captured bytes SHA-256 `a217be7a78baf5feddc3eee5db18e461b78ab4047bc6e5bf07954cce1c6e7f22`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.19213.html` (SHA-256 `87ba83167c048897ad934668cff701722f5f3aef4ea3c63be05b5ccea5f1e390`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 244

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
