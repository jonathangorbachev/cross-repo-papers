---
type: paper
provenance: external-literature
paper_id: PPR-DOI-84FC3A039C6BBC15
title: "Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer"
authors: ["Engin Deniz Alpman", "Hüseyin Oktay Altun"]
year: 2026
doi: "10.48550/arxiv.2611.41870"
doi_type: arxiv-repository-doi
arxiv: "2611.41870v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.41870"
latest_url: "https://arxiv.org/abs/2611.41870"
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
categories: ["cs.LG", "cs.CL", "cs.CR"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd"
datacite_json_sha256: "59091943a4a4b201e38c370352e3ec6341af64a9d2c33371396817ce0ef1f03b"
arxiv_abs_html_sha256: "7aa12b9399d47ca4935e9b7c36eafeee69e240ca7078d4cd23412aecf61a6592"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer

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

- `Digest: November 30–December 3`; ledger line 327; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Train Once, Transfer Where? Better Alignment Does Not Mean Better Probe Transfer** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v2; abstract; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Across 30 pairs among six models (Qwen, Gemma, Llama 3.1, OLMo 3) on hh-rlhf, XSTest, TruthfulQA, and MATH-500, read-only probes mapped via 600-sentence Orthogonal Procrustes retain 94%-99.5% matched native above-chance AUROC (16 KB/head) and beat multi-layer Relative Representations by +0.11 logistic and +0.19 mean-shift AUROC, with zero-hyperparameter mean-shift probes transferring best. Better anchor fit (whitened, Ridge, Kernel Ridge, and neural maps up to 20,000 sentences) hurts transfer by distorting target directions 3x-7x and lowering SNR, while multi-source averaging closes 38%-46% of non-ceiling gaps and balanced or in-domain unlabeled anchors add +0.10 on deepset OOD and +0.02 on the four core tasks. ([abstract](https://arxiv.org/abs/2611.41870))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Strong mech-interp and safety-monitoring finding showing orthogonal rotations beat better-fitting non-orthogonal maps for cross-model probe transfer, while flagging failure on sycophancy, long-context injections, and adaptive evasion. Abstract-only: omits per-pair breakdowns, absolute native AUROC baselines, layer choices, and quantitative effect sizes on the failing tasks. ([abstract](https://arxiv.org/abs/2611.41870))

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

- Current record page: https://arxiv.org/abs/2611.41870
- Versioned PDF: https://arxiv.org/pdf/2611.41870v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-16.xml` (SHA-256 `c64c907a086b24473a31871e2d8e207d1139a6e95097ea54acceabc52b4a5cfd`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.41870 (captured bytes SHA-256 `59091943a4a4b201e38c370352e3ec6341af64a9d2c33371396817ce0ef1f03b`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.41870.html` (SHA-256 `7aa12b9399d47ca4935e9b7c36eafeee69e240ca7078d4cd23412aecf61a6592`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 327

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
