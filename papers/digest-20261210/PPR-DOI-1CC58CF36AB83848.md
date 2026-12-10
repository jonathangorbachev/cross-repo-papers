---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1CC58CF36AB83848
title: "Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling"
authors: ["Jiaquan Zhang", "Yunbo Long", "Pengze Li", "Zihang Zeng", "Xi Chen"]
year: 2026
doi: "10.48550/arxiv.2612.05460"
doi_type: arxiv-repository-doi
arxiv: "2612.05460v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.05460"
latest_url: "https://arxiv.org/abs/2612.05460"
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
categories: ["cs.CL", "cs.AI"]
primary_category: "cs.CL"
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567"
datacite_json_sha256: "edadba5e17053f3c3cb28777fa13b873da10dbd302c88d315f7cd20c4c2818e5"
arxiv_abs_html_sha256: "c832ebb1bf54930cf5e2eed452d61034d706bc800b791c8bc0888c7cd0c2c134"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling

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

- `Digest: December 10`; ledger line 124; section: Pre-training; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Solving One Problem with Another: Linear-Cost Diffusion for Long-Context Language Modeling** · P2
- `Digest: December 10` status/evidence cell (verbatim): Revision; v2; abstract; Thu listing
- `Digest: December 10` finding cell (verbatim): LaLanD pairs absorbing-mask diffusion with gated forward and reverse RWKV-7 streams and noise-level modulation, achieving O(K(H + N)) sequence-mixing cost across K full-canvas rounds. Trained from scratch on 120B DCLM tokens at 1.3B scale, it achieves 40.11% six-task zero-shot mean (vs 39.55% for 2.74B DiffuMamba), leads on 14 of 16 LongBench-derived tasks (macro mean 6.65 vs 5.07), and maintains a 64K-to-1K relative perplexity of 0.901 versus 21.720. ([abstract](https://arxiv.org/abs/2612.05460))
- `Digest: December 10` relevance and boundary cell (verbatim): Relevant to pre-training and sub-quadratic long-context architectures, demonstrating linear-cost diffusion language modeling competitive with larger state-space diffusion baselines at a fixed token budget. Abstract-only: no wall-clock throughput, memory footprints, autoregressive transformer baseline comparisons, or per-task breakdowns. ([abstract](https://arxiv.org/abs/2612.05460))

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

- Current record page: https://arxiv.org/abs/2612.05460
- Versioned PDF: https://arxiv.org/pdf/2612.05460v2
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-01.xml` (SHA-256 `661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05460 (captured bytes SHA-256 `edadba5e17053f3c3cb28777fa13b873da10dbd302c88d315f7cd20c4c2818e5`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.05460.html` (SHA-256 `c832ebb1bf54930cf5e2eed452d61034d706bc800b791c8bc0888c7cd0c2c134`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 124

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
