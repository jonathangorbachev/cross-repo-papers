---
type: paper
provenance: external-literature
paper_id: PPR-DOI-607D8655AAD812DF
title: "Are Evaluation Outcomes Artifacts of Design Choices? Lessons from Audit Studies of Generative AI Resume Screening"
authors: ["Nicole Meister", "Hannah Cha", "Mohammed Alsobay", "Alexandra Chouldechova", "P. Alex Dow", "Carlos Guestrin", "Jennifer Wortman Vaughan", "Hanna Wallach", "Tatsunori Hashimoto", "Solon Barocas"]
year: 2026
doi: "10.48550/arxiv.2612.15599"
doi_type: arxiv-repository-doi
arxiv: "2612.15599v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.15599"
latest_url: "https://arxiv.org/abs/2612.15599"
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
categories: ["cs.AI", "cs.CY", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-14
digest_section: "Broader very interesting machine learning"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c"
datacite_json_sha256: "3f0308664c16eb917110d5131d12dea2b554326da6cc5b7d513b5c8aae43f986"
arxiv_abs_html_sha256: "ff90071e1b14db22af727f8037b7daf0b13d9119ddb92177a921d3c9b2035fa5"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Are Evaluation Outcomes Artifacts of Design Choices? Lessons from Audit Studies of Generative AI Resume Screening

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

- `Digest: December 14`; ledger line 182; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Are Evaluation Outcomes Artifacts of Design Choices? Lessons from Audit Studies of Generative AI Resume Screening** · P1
- `Digest: December 14` status/evidence cell (verbatim): Revision; v2; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across 40 generative AI resume-screening audit papers decomposed into 46 design dimensions, the authors run 762 counterfactual gender-bias evaluations across three task designs and report that reasonable design swaps overturn the reproduced female-preference conclusion in 80.6% (154/191) of Yin et al., 52.5% (198/377) of Wang et al., and 37.7% (72/191) of Armstrong et al. configurations, with zero conclusion changes when holding modules fixed and varying only the random seed. Even swapping a single module flips conclusions in 53.3% (8/15) of Yin et al. cases—for example, switching to Armstrong et al.'s name list lowers female top-selection rate from 58.43% to 54.83% across the 20% difference threshold—yet in some settings a model predicts the top-candidate selection rate for women on unseen designs with a mean held-out predictive R2 of 0.767. ([full text](https://arxiv.org/pdf/2612.15599v2))
- `Digest: December 14` relevance and boundary cell (verbatim): Major methodological insight for AI safety, fairness auditing, and evaluation design: seemingly minor researcher degrees of freedom—even swapping two demographically distinctive name lists—can shift audit conclusions, with multi-module design swaps overturning conclusions up to 80.6% of the time and zero conclusion changes from random-seed noise alone. Boundary: counterfactual experiments cover only gender bias across three task designs, social group indicators and job-resume bundles sourced from the 9 of 40 papers with public code/data, and 6 models (including substitutes for deprecated models), while pages 9-48 detailing the predictive R2 results and discussion are omitted from this excerpt. ([full text](https://arxiv.org/pdf/2612.15599v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Across 40 resume-screening audit papers (39 on gender bias, 28 on racial bias), conclusions diverge across opposing preferences, stereotypes, and null results. — 39 gender papers (16 female, 4 male, 7 stereotype, 5 null, 7 no pattern); 28 racial papers (10 Black, 8 White, 2 stereotype, 3 null, 5 no pattern) (p. 4): "For instance, in the 39 papers that studied gender bias, 16 papers found that female candidates were generally preferred, 4 papers found that male candidates were generally preferred, 7 papers found stereotype-based preferences"
- In the 762 counterfactual evaluations, 81% of Yin et al. configurations fall below the 20% selection-rate difference threshold and over 53% of Wang et al. configurations show no statistically significant gender difference, reversing the reproduced female-preference conclusions. — 81% (Yin et al.), >53% (Wang et al.), >38% (Armstrong et al.) overturn reproduced conclusion (p. 8): "the vast majority (81%) of the results in the Yin et al. [129] task design do not exceed a selection rate difference of 20% (the bias metric adopted in the original study), while more than half (53%) of the results in the Wang et al. [120]"
- Changing just a single module from the reproduced baseline flips evaluation conclusions 53.3% (8/15) of the time for Yin et al., 21.1% (4/19) for Wang et al., and 13.3% (2/15) for Armstrong et al. — 53.3% (8/15), 21.1% (4/19), 13.3% (2/15) for 1-module swaps (p. 8): "Surprisingly, we find that swapping just one module can change conclusions up to 53.3% of the time for Yin et al. [129], and 21.1% and 13.3% for Wang et al. [120] and Armstrong et al. [9], respectively."
- In some settings, a predictive model trained on evaluation configurations predicts the rate at which the top candidate selected is a woman on unseen designs with a mean held-out R2 of 0.767. — mean held-out predictive R2 = 0.767 (p. 3): "In some settings, we can build a model that predicts the rate at which the top candidate selected is a woman on unseen evaluation designs with a mean held-out predictive R2 of 0.767."

- Boundary (search pipeline): Pages 9-48—including Section 5.4 (per-task and per-model predictive R2 results), Section 6 (Discussion), and Appendices A-B—are omitted from the provided excerpt, preventing direct inspection of which predictor/features achieve 0.767; counterfactuals test only binary gender bias on six non-frontier LLMs and do not test real-world hiring validity.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15599v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15599
- Versioned PDF: https://arxiv.org/pdf/2612.15599v2
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-00.xml` (SHA-256 `4d33ea8610781c392bcadda6977a60edd60c8f2ac14b8d12c9042a42cb33058c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15599 (captured bytes SHA-256 `3f0308664c16eb917110d5131d12dea2b554326da6cc5b7d513b5c8aae43f986`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.15599.html` (SHA-256 `ff90071e1b14db22af727f8037b7daf0b13d9119ddb92177a921d3c9b2035fa5`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 182

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
