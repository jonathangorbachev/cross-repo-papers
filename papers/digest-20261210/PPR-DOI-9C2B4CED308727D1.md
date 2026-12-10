---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9C2B4CED308727D1
title: "Statistical Estimation of Adversarial Risk in Large Language Models under Best-of-N Sampling"
authors: ["Mingqian Feng", "Xiaodong Liu", "Weiwei Yang", "Chenliang Xu", "Christopher White", "Jianfeng Gao"]
year: 2026
doi: "10.48550/arxiv.2601.22636"
doi_type: arxiv-repository-doi
arxiv: "2601.22636v3"
arxiv_version: v3
url: "https://doi.org/10.48550/arxiv.2601.22636"
latest_url: "https://arxiv.org/abs/2601.22636"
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
digest_section: "AI safety and alignment"
digest_listing_type: Revision
digest_version_cell: v3
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d"
datacite_json_sha256: "5bb4ab2bd09338d13965ab1e347134557769c993b1032908a15a1a2c5e2e6691"
arxiv_abs_html_sha256: "33be2fba70a8bf70c27b02ce2fa4898df043bd100d695412d1dd39cd0fc86a52"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Statistical Estimation of Adversarial Risk in Large Language Models under Best-of-N Sampling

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

- `Digest: December 10`; ledger line 185; section: AI safety and alignment; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Statistical Estimation of Adversarial Risk in Large Language Models under Best-of-N Sampling** · P2
- `Digest: December 10` status/evidence cell (verbatim): Revision; v3; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): Introduces SABER, which models sample-level jailbreak success probabilities with a Beta distribution to derive a finite-budget analytic scaling law and anchored estimator for Best-of-N adversarial risk. Using only n=200 samples, SABER predicts ASR@1000 with 1.44 MAE versus 6.58 for the naive baseline (a 78.1% error reduction), revealing rapid nonlinear risk amplification in models that appear robust under standard evaluation. ([abstract](https://arxiv.org/abs/2601.22636))
- `Digest: December 10` relevance and boundary cell (verbatim): Matters for LLM safety evaluation by enabling low-budget extrapolation of Best-of-N jailbreak risk and uncertainty estimates instead of underestimating vulnerability with single-shot tests. Abstract-only: omits which LLMs, jailbreak datasets, and attack prompts were tested, as well as uncertainty calibration metrics and validation beyond N=1000. ([abstract](https://arxiv.org/abs/2601.22636))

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

- Current record page: https://arxiv.org/abs/2601.22636
- Versioned PDF: https://arxiv.org/pdf/2601.22636v3
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-00.xml` (SHA-256 `cdb3b2375767d5db45c446c960ef37339ef192ae01e3c86f2c4941b959c31f7d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2601.22636 (captured bytes SHA-256 `5bb4ab2bd09338d13965ab1e347134557769c993b1032908a15a1a2c5e2e6691`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2601.22636.html` (SHA-256 `33be2fba70a8bf70c27b02ce2fa4898df043bd100d695412d1dd39cd0fc86a52`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 185

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
