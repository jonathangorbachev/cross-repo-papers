---
type: paper
provenance: external-literature
paper_id: PPR-DOI-A4DE4004CBEA9F3C
title: "Async Attention"
authors: ["Jonas Knupp", "Sohir Maskey", "Philipp Scholl", "Kristian Kersting"]
year: 2026
doi: "10.48550/arxiv.2612.13771"
doi_type: arxiv-repository-doi
arxiv: "2612.13771v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.13771"
latest_url: "https://arxiv.org/abs/2612.13771"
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
categories: ["cs.LG", "cs.CL", "cs.DC", "cs.IR"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567"
datacite_json_sha256: "dcf212c7d27aea9ccaa21738b84e4848014c876771b0f592b621a9b72e223f84"
arxiv_abs_html_sha256: "3c7a259655a8ceea72ca81c7ec6dcf79376302cc99f58e6fd1e950dd90042e24"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Async Attention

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

- `Digest: December 10`; ledger line 119; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 10` paper/priority cell (verbatim): **Async Attention** · P1 †
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): In controlled ablations on a 50-layer, 11.9B-parameter MoE (0.65B active, ~3.5T total training tokens) with full-attention layers 10, 20, 30, and 40 right-shifted by one token, the authors report that async attention degrades accuracy by 0.3 percentage points on average across knowledge, commonsense, math & code, and long-context benchmarks (with long-context averages of 84.2% vs. 84.4% dense GPU, 81.7% vs. 81.1% sparse GPU, and 77.7% vs. 78.2% sparse CPU). Across 128k–10M contexts at batch size 1 on a B200 GPU and 2 AMD EPYC 9575F CPUs, async attention reduces attention decode latency by 1.9–4.9× (dense GPU), 3.3–7.5× (sparse GPU), and 52–124× (sparse CPU, <12.5 µs) while keeping attention GPU memory constant at 1.1 MB per sequence (offloading 0.5–39.3 GB to host memory). ([full text](https://arxiv.org/pdf/2612.13771v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Offers a practical architectural and systems co-design for long-context inference and RL rollouts by showing existing models can adapt via continued training to hide PCIe and CPU HNSW retrieval latency behind subsequent layers at 1.1 MB GPU attention memory. Bounded to ~12B MoE models with only four layers shifted, yields no prefill or sequence-parallel training speedup, requires spare GPU/CPU compute unless token-batched, omits accuracy evaluations of competing KV-offload/sparse baselines, and exhibits severe single-layer fragility without retraining (converting layer 35 drops long context from 84.2% to 44.8%). ([full text](https://arxiv.org/pdf/2612.13771v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Async attention degrades average accuracy by 0.3 pp across benchmark categories and key-selection methods. — -0.3 pp average accuracy (p. 6): "Asynchrony for attention has a mixed but overall still clearly negative effect on accuracy (Figure 1 and Table 1), degrading on average by 0.3 pp across benchmark categories and attention key selection methods."
- On GPU across 128k–10M contexts, async attention speeds up dense attention decode by 1.9–4.9x and sparse attention decode by 3.3–7.5x. — 1.9–4.9x (dense GPU) and 3.3–7.5x (sparse GPU) (p. 7): "On GPU, across 128k–10M context length, async attention reduces the optimal attention latency by 48%–80% (1.9–4.9× speedup) for dense and by 70%–86% (3.3–7.5× speedup) for sparse attention."
- On CPU with HNSW sparse attention, async attention keeps latency below the 12.5 us measurement resolution for a 52–124x attention speedup. — <12.5 us; 52–124x speedup (p. 7): "On CPU, async attention latency is below our measurement resolution of 12.5 µs, reaching at least the maximum measurable reduction of 98%–99% and an attention speedup of 52–124×."
- Inference-time conversion of single full-attention layer 35 without retraining collapses long-context and math & code accuracy. — 84.2% -> 44.8% (long context); 65.5% -> 47.6% (math&code) (p. 8): "Converting layer 35 collapses accuracy in long context from 84.2% to 44.8% and math&code from 65.5% to 47.6%. Every other layer and benchmark category loses at most 3.0 pp."

- Boundary (search pipeline): Async attention is applied only to four of the ten full-attention layers (layers 10, 20, 30, 40) while 40 of 50 layers remain synchronous SWA (window 512), and async models were trained via continued pre-training from 3.19T tokens rather than from random initialization. Multi-GPU serving, tensor-parallel scaling, and end-to-end throughput under concurrent multi-request serving (beyond batch size 1–16 modeled/measured per-layer attention latency) are not benchmarked.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.13771v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.13771
- Versioned PDF: https://arxiv.org/pdf/2612.13771v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-01.xml` (SHA-256 `661b9094013ae096c22d3703722c82d002369e01d1b09009a9445de70ad44567`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.13771 (captured bytes SHA-256 `dcf212c7d27aea9ccaa21738b84e4848014c876771b0f592b621a9b72e223f84`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.13771.html` (SHA-256 `3c7a259655a8ceea72ca81c7ec6dcf79376302cc99f58e6fd1e950dd90042e24`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 119

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
