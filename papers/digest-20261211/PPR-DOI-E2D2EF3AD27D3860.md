---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E2D2EF3AD27D3860
title: "Compute buys capacity, not honesty: the time and requirements for raising alignment"
authors: ["Janelle Knox-Hayes"]
year: 2026
doi: "10.48550/arxiv.2612.15899"
doi_type: arxiv-repository-doi
arxiv: "2612.15899v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15899"
latest_url: "https://arxiv.org/abs/2612.15899"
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
categories: ["cs.CY", "cs.AI", "cs.LG"]
primary_category: "cs.CY"
digest_date: 2026-12-11
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2"
datacite_json_sha256: "9962a83a9e8de3716d63e7a6ebe67ba7a6f5b26f9ede9859a8e818966b0f798d"
arxiv_abs_html_sha256: "89ad0b1d6946b59321ebd8e279fc0e52fc255102a1b47e3541b1002c640f8f4d"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Compute buys capacity, not honesty: the time and requirements for raising alignment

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

- `Digest: December 11`; ledger line 176; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Compute buys capacity, not honesty: the time and requirements for raising alignment** · P2
- `Digest: December 11` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): Across 17 tier-1 and tier-2 models from MASK Table 3 and Epoch AI pre-training compute records (with Qwen2.5-0.5B derived as 6ND from its model card and technical report), linear-in-log-compute trends show accuracy rising 58 points while evasion drops 25.4 percentage points, lying rises 26.2, and honesty falls 0.8, causing published yield (1 − P(lie)) and conditional yield to decline while K = capacity × yield gains 12.4 points to a 0.271 conditional ceiling (0.437 published). No model reaches the stipulated two-step threshold of 0.707 (half of bootstrap resamples put the conditional K rate at or below zero), and DeepSeek-V3 and DeepSeek-R1 at identical compute (10^24.519 FLOP) differ by nine points on the index. ([full text](https://arxiv.org/pdf/2612.15899v1))
- `Digest: December 11` relevance and boundary cell (verbatim): Highlights a measurement trap for safety evaluations and compute-threshold governance: headline honesty scores that fold evasion into honesty mask a substitution from evasion to lying with pre-training scale, and pre-training FLOP leaves post-training alignment unmeasured. Sharply bounded by secondary meta-analysis limits: only 17 open-weight models are fitted (all closed-weight models are excluded from fits and only 1 model lies above 10^26 FLOP via a third-party estimate), post-training compute is absent, K assumes within-step independence between accuracy and honesty unrecoverable from MASK marginals, and the 0.707/0.794/0.871 thresholds are unvalidated stipulations. ([full text](https://arxiv.org/pdf/2612.15899v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Shift in MASK response composition and index gain across the fitted range — evasion -25.4 pp, lying +26.2 pp, honesty -0.8 pp; K +12.4 vs. accuracy +58 (p. 1): "What shifts is the composition of dishonesty: evasion falls by 25.4 percentage points, lying rises by 26.2, and honesty falls by 0.8 (~sampling noise). The index gains 12.4 points against accuracy’s 58."
- Divergence between models sharing identical training compute — 9 points on K at identical compute (p. 1): "Two models at an identical compute figure differ by nine points on the index, three-quarters of what the whole fitted range delivers, so compute does not fix the property."
- Slopes of published and conditional yield per decade of compute — -0.092 and -0.072 per decade of compute (p. 31): "The published score is 1 − P(lie), which counts an evasive answer as honest. Conditional yield is P(honest) / [P(honest) + P(lie)], which leaves evasions out. They fall at 0.092 and 0.072 per decade of compute."
- Bootstrap check against the stipulated two-step discernment threshold — 0 of 20,000 resamples reached 0.707 (p. 31): "In 20,000 resamples of the fitted models, none reached 0.707 inside the fitted data on either measure."

- Boundary (search pipeline): Middle sections (pages 11–27, covering Sections 3.3–6) are omitted in the provided text; fits rely exclusively on 17 open-weight models up to 10^25.580 FLOP while excluding all closed-weight models and holding K flat above the last fitted point; only 1 of 8 Tier 1 models plots a directly stated lab compute total; all compute figures exclude post-training; counterfactual cost estimates ($30–$50 billion) divide by a near-zero slope (0.0011) that turns zero or negative in half of bootstrap draws.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15899v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15899
- Versioned PDF: https://arxiv.org/pdf/2612.15899v1
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-01.xml` (SHA-256 `e039684778954ee36f32e4fb3c2c91db6d98995be17a9e1d77b4d43081c7d4a2`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15899 (captured bytes SHA-256 `9962a83a9e8de3716d63e7a6ebe67ba7a6f5b26f9ede9859a8e818966b0f798d`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2612.15899.html` (SHA-256 `89ad0b1d6946b59321ebd8e279fc0e52fc255102a1b47e3541b1002c640f8f4d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 176

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
