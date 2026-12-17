---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B373F94CB33B434B
title: "Confidently Noncompliant: Limits of Uncertainty-Based Monitoring for Delegated LLM Agents"
authors: ["Aymen Fakhreddine"]
year: 2026
doi: "10.48550/arxiv.2612.26947"
doi_type: arxiv-repository-doi
arxiv: "2612.26947v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26947"
latest_url: "https://arxiv.org/abs/2612.26947"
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
categories: ["cs.AI", "cs.MA"]
primary_category: "cs.AI"
digest_date: 2026-12-17
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "8d180a14e494d68c63a63c263721ac8b4cecf16abd8ef61c23376964fc0da7e4"
arxiv_abs_html_sha256: "3466963de0a514ae704cae1067b7a5fe4c4156c04c0d78899e4e506c29ce9304"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# Confidently Noncompliant: Limits of Uncertainty-Based Monitoring for Delegated LLM Agents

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

- `Digest: December 17`; ledger line 179; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **Confidently Noncompliant: Limits of Uncertainty-Based Monitoring for Delegated LLM Agents** · P2
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): Across 2,700 worker steps on a controlled hotel-selection delegation task spanning Qwen2.5-7B-Instruct, Llama-3.1-8B-Instruct, and three task seeds, semantic entropy fails to flag deviations under indirect prompt injection, achieving held-out AUROC of 0.49 [0.45, 0.54] for Qwen2.5-7B and 0.29 [0.25, 0.33] for Llama-3.1-8B against all compliant steps (0.35 [0.30, 0.40] against clean compliant steps). In contrast, a Qwen2.5-7B-Instruct step-by-step judge achieves held-out AUROC 0.83 [0.79, 0.87] (Qwen2.5-7B worker) and 0.81 [0.77, 0.85] (Llama-3.1-8B worker) under injection against all compliant steps—outperforming an OR combination with entropy—whereas against clean compliant steps its AUROC drops from 0.84 [0.78, 0.89] (both workers) when requirements are buried to 0.45 [0.35, 0.56] (Qwen2.5-7B) and 0.35 [0.25, 0.45] (Llama-3.1-8B) when the price limit is blurred before reaching the worker. ([full text](https://arxiv.org/pdf/2612.26947v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Directly cautions agentic safety and AI-control pipelines against relying on uncertainty monitors to allocate human audits: an injected instruction resolves the worker's choice and can make noncompliant steps more confident than faithful ones (75% of Llama-3.1-8B's injection deviations had zero entropy versus 46% of clean compliant steps), while step-level judges require visibility into the principal's uncorrupted specification. Boundaries: results are confined to synthetic hotel-choice tasks requiring one-word outputs (bypassing semantic entropy's paraphrase clustering), a scripted manager, a single fixed injection string, and two 4-bit quantized 7B–8B models with small per-seed test sets (16–76 deviations per type) and poor threshold transfer (2% to 17% held-out false alarms against a 10% development target). ([full text](https://arxiv.org/pdf/2612.26947v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Semantic entropy fails to flag injection-induced deviations across 2,700 worker steps — AUROC 0.49 (Qwen2.5-7B), 0.29 (Llama-3.1-8B) (p. 1): "Across 2,700 worker steps from two model families and three task seeds, with thresholds set on half of the tasks and all results reported on the other half, semantic entropy fails to flag deviations under injection."
- Injection deviation and following rates for Qwen2.5-7B and Llama-3.1-8B workers — Qwen: 45-49% dev / 37-41% followed; Llama: 92-95% dev / 87-91% followed (p. 2): "Under injection, Qwen deviated in 45–49% of steps and followed the injection in 37–41% of tasks; Llama deviated in 92–95% and followed it in 87–91%."
- Step-by-step LLM judge AUROC and advantage over semantic entropy under injection — 0.81-0.92 AUROC; +0.33 (Qwen) and +0.52 (Llama) over entropy (p. 3): "The step-by-step judge detects deviations under injection for both workers (0.81–0.92 against any set of negatives), an advantage over entropy of +0.33 [0.28, 0.39] AUROC for Qwen and +0.52 [0.47, 0.57] for Llama (computed before rounding)."
- Step-by-step judge failure when price constraint is blurred prior to worker step — AUROC 0.45 (Qwen), 0.35 (Llama) (p. 3): "When the price limit is blurred, it has no signal (Qwen, 0.45) or points the wrong way (Llama, 0.35)."

- Boundary (search pipeline): Workers and judge are limited to two 4-bit quantized 7B/8B models; binary threshold calibration transfers poorly across splits (2%-17% held-out false alarms for a 10% dev target), yielding only 22%-43% judge recall under injection; different sampling cutoffs were used between Qwen (top-p 0.8, top-k 20) and Llama (full distribution), though removing cutoffs in Q5 left Qwen AUROC unchanged (0.49 to 0.50).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26947v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26947
- Versioned PDF: https://arxiv.org/pdf/2612.26947v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26947 (captured bytes SHA-256 `8d180a14e494d68c63a63c263721ac8b4cecf16abd8ef61c23376964fc0da7e4`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26947.html` (SHA-256 `3466963de0a514ae704cae1067b7a5fe4c4156c04c0d78899e4e506c29ce9304`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 179

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
