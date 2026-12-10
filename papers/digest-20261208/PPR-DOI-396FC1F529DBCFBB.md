---
type: paper
provenance: external-literature
paper_id: PPR-DOI-396FC1F529DBCFBB
title: "The Trace of a Lucky Answer: Measuring Confidence on Chain-Following Tasks"
authors: ["Litao Hu", "Yutong Tang"]
year: 2026
doi: "10.48550/arxiv.2612.11641"
doi_type: arxiv-repository-doi
arxiv: "2612.11641v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11641"
latest_url: "https://arxiv.org/abs/2612.11641"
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
categories: ["cs.AI", "cs.CL"]
primary_category: "cs.AI"
digest_date: 2026-12-08
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "4477b7ee599fe3413583241cd1c5994fa98a6d677ab37788a116eecc968ac4de"
arxiv_abs_html_sha256: "0bdee4813e0d54ae946c4ed9fe759532e68383023fb437a926d4c3c879298d4c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# The Trace of a Lucky Answer: Measuring Confidence on Chain-Following Tasks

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

- `Digest: December 8`; ledger line 375; section: Broader very interesting machine learning; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **The Trace of a Lucky Answer: Measuring Confidence on Chain-Following Tasks** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Beyond one hop on chain-following tasks across eleven of twelve open models (7B to 763B parameters), most correct answers are lucky guesses invariant to counterfactual edits at the queried chain end, yet confidence still ranks them above their wrong twins (AUROC 0.59-0.72) mainly via a pooled signal across candidate values that falls to at most 0.35 of its six-end size when scaling from 6 to 36 chain ends. Under explicit error and escalation costs in this mostly-lucky regime, an optimal confidence threshold recovers a median of only 3% (at most 23%) of an oracle chain-of-thought router's gain, and confidence signal likewise weakens in ten of eleven models on indirect Wikipedia date comparisons. ([abstract](https://arxiv.org/abs/2612.11641))
- `Digest: December 8` relevance and boundary cell (verbatim): Strong mechanistic and safety-relevant characterization of model confidence across 7B to 763B scales, explaining why confidence-gated compute escalation fails when most correct answers are lucky and confidence tracks a pooled candidate signal. Abstract-only: omits model identities, exact hop counts, sample sizes, explicit escalation-cost ratios, and per-scale breakdowns of AUROC and router recovery. ([abstract](https://arxiv.org/abs/2612.11641))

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

- Current record page: https://arxiv.org/abs/2612.11641
- Versioned PDF: https://arxiv.org/pdf/2612.11641v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11641 (captured bytes SHA-256 `4477b7ee599fe3413583241cd1c5994fa98a6d677ab37788a116eecc968ac4de`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11641.html` (SHA-256 `0bdee4813e0d54ae946c4ed9fe759532e68383023fb437a926d4c3c879298d4c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 375

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
