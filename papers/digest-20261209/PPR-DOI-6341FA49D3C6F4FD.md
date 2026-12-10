---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6341FA49D3C6F4FD
title: "Benchmarks as Measurement Instruments: Quantifying Signal and Noise for More Efficient AI Evaluations Under Distribution Shift"
authors: ["Michael Hardy", "Anka Reuel", "Jodi M. Casabianca", "Hansol Lee", "Benjamin Domingue", "Sanmi Koyejo", "Mykel Kochenderfer"]
year: 2026
doi: "10.48550/arxiv.2612.12308"
doi_type: arxiv-repository-doi
arxiv: "2612.12308v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12308"
latest_url: "https://arxiv.org/abs/2612.12308"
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
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "906a2c5ec7fae663c3ec6589a19768b0814c7e146af9e3c7f06b86c81839326d"
arxiv_abs_html_sha256: "6e9884218f6b90aff84c5ffe1fb7730f881ea656c0cd06a3a1703caf0be289ac"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Benchmarks as Measurement Instruments: Quantifying Signal and Noise for More Efficient AI Evaluations Under Distribution Shift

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

- `Digest: December 9`; ledger line 250; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Benchmarks as Measurement Instruments: Quantifying Signal and Noise for More Efficient AI Evaluations Under Distribution Shift** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Applying Generalizability Theory across up to 127 public benchmarks, the authors report that relative reliability drops sharply among top systems: across 108 benchmarks with at least 20 models, only 44% achieve G >= 0.9 (36% for absolute dependability Phi >= 0.9, median relative SNR 5.7, 16% at G >= 0.99, and 14 with zero estimated model variance) when comparing the top ten models, and across 123 benchmarks with at least 10 models only 37% reach G >= 0.9 among the top five. For the many-item, few-model regime, their signal-informed item selector lambda_6^star at a 10% item budget selected on weaker models improves relative reliability over random selection in 46 of 51 benchmark-population shifts when evaluated on stronger models. ([full text](https://arxiv.org/pdf/2612.12308v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Directly informs evaluation design and governance by separating relative model ranking reliability (G) from absolute score dependability (Phi) and small-workload generalization (1 or 10 tasks), showing that broad leaderboard separation conceals weak signal near the frontier where benchmarks have a median of 1,000 items versus a median 1,300 or 14,000 items needed for top-ten SNR 9 or 100. Sharp boundary: reliability estimates are conditional on the benchmark matching the target deployment distribution (not bounding distribution shift), rely on REML crossed random-intercept working models that confound run, prompt, and judge variance into residual error without repeated-measurement designs, and omit detailed appendix derivations and per-benchmark item-selection tables from the visible text. ([full text](https://arxiv.org/pdf/2612.12308v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Fewer than half of benchmarks with at least 20 models reliably separate the top ten models at G >= 0.9. — 44% achieve G >= 0.9 (median SNR 5.7, 16% at G >= 0.99) (p. 6): "Across the 108 benchmarks with at least 20 models, only 44% achieve G ≥ 0.9 when comparing the top ten models; median relative SNR is 5.7, corresponding to G ≈ 0.85, and only 16% reach G ≥ 0.99."
- Observed relative and absolute signal-to-noise ratios are substantially lower among top-5 and top-10 models. — Top 5 SNR: 4.3 rel / 2.3 abs; Top 10 SNR: 5.7 rel / 2.9 abs (p. 7): "Median observed SNRs are 4.3 (relative) and 2.3 (absolute) for the top five and 5.7 and 2.9 for the top ten."
- Signal-informed item selection at a 10% budget outperforms random selection across most weaker-to-stronger model shifts. — 46 of 51 benchmark-population shifts improved at 10% budget (p. 3): "At a 10% item budget, λ⋆6 improves relative reliability over random selection in 46 of 51 such benchmark–population shifts, more consistently than other methods."
- G-theory reliability coefficients are conditional on the benchmark matching the target task universe and do not bound distribution shift. — Conditional on benchmark-deployment universe match (p. 6): "These estimates are conditional on the benchmark representing the target task universe. They do not bound reliability under a different deployment distribution; deployment-specific validation is required."

- Boundary (search pipeline): In the visible text (pages 1-9 and 63-66; pages 10-62 omitted), detailed mathematical derivation of lambda_6^star, comparator details for the other item-selection baselines in the 46/51 result, and per-benchmark item-selection breakdowns are not visible, and CAREBench facet percentages in Figure 4 lack a readable text-level legend mapping in the extracted text; additionally, cohort subsetting (top-5/top-10) uses the same benchmark scores being audited, creating selection uncertainty.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12308v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12308
- Versioned PDF: https://arxiv.org/pdf/2612.12308v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12308 (captured bytes SHA-256 `906a2c5ec7fae663c3ec6589a19768b0814c7e146af9e3c7f06b86c81839326d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12308.html` (SHA-256 `6e9884218f6b90aff84c5ffe1fb7730f881ea656c0cd06a3a1703caf0be289ac`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 250

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
