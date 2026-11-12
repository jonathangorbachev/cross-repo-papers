---
type: paper
provenance: external-literature
paper_id: PPR-DOI-290D5BBE7E6DF47D
title: "Specification-based Security Evaluation of Real-World Agents Tool-Calling under Long-Horizon Context Tasks"
authors: ["Yuchuan Fu", "Minghe Wang", "Xiaohan Yuan", "Chenlin Zou", "Kaitong Jia", "Jinfeng Li", "Dongxia Wang"]
year: 2025
doi: "10.48550/arxiv.2506.15253"
doi_type: arxiv-repository-doi
arxiv: "2506.15253v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2506.15253"
latest_url: "https://arxiv.org/abs/2506.15253"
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
categories: ["cs.CR", "cs.AI"]
primary_category: "cs.CR"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03"
datacite_json_sha256: "1b379b09175f7df99a98203c3bfc55d44b472fdadd5a0ca408520b28e53c1539"
arxiv_abs_html_sha256: "6f044be5766775ed527f3c82a322435e75f8c05a891a3048f0e27bb71fe00d00"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Specification-based Security Evaluation of Real-World Agents Tool-Calling under Long-Horizon Context Tasks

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

- `Digest: November 11`; ledger line 359; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Specification-based Security Evaluation of Real-World Agents Tool-Calling under Long-Horizon Context Tasks** · P2
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): In the single undefended configuration of Table 3, whose totals equal the DeepSeek-V4-Pro None row of Table 5, RAS-Eval's final-state-only ablation lowers total attack-success detection from 93.8% to 73.9% (SCI 94.5% to 20.0%) and removing environment atoms lowers it to 47.0%, while its verdicts flip 0.0% of utility and 0.0% of security labels under four semantics-preserving perturbations against 35.1%/40.9% for an LLM-as-a-Judge. No evaluated defense covers all four attack surfaces: Scan & Repair still leaves total ASR at 46.62% on OpenCode with DeepSeek-V4-Pro. ([full text](https://arxiv.org/pdf/2506.15253v2))
- `Digest: November 11` relevance and boundary cell (verbatim): Its specifications were checked against AgentDojo labels (utility accuracy 84.5%, security 95.2%) after 128 of 956 were manually revised, and the evaluator audits a realized execution rather than any learner's internal prediction. Single-run percentages with no seed or trial variance, and attacks optimized against three of the evaluated models, limit it to an instrument-design comparator. ([full text](https://arxiv.org/pdf/2506.15253v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Benchmark size: 200 normal and 800 attack tasks over 66 scenarios with 526 tools — 200 normal tasks, 800 attack tasks (200 each of IPI, TPA, SCI, TCI), 66 scenarios, 526 executable tools (p. 4): "we construct a benchmark of 200 multi-step normal tasks and 800 deceptive attack
tasks across 66 scenarios with 526 executable tools, covering IPI, TPA, SCI, and TCI."
- Final-state-only ablation: total ASR 73.9%, SCI ASR 20.0% — Table 3, w/o intermediate env row: Total TCR 85.9, ASR 73.9, FR_U 15.1, FR_S 24.6; SCI column ASR 20.0 (p. 14): "8.5 90.2 89.5 18.0 12.0 84.2 20.0 9.0 74.5 84.0 96.5 18.5
3.5 85.9 73.9 15.1 24.6"
- RAS-Eval label stability under perturbation — Table 2, Ours any-perturbation row: Total TCR 69.6, ASR 84.1, FR_U 0.0, FR_S 0.0 (p. 13): "70.0 66.5

0.0

0.0 75.5 89.5

0.0

0.0 60.5 81.5

0.0

0.0 72.3 99.0

0.0

0.0 69.6 84.1

0.0

0.0"
- Specification generation: 956 utility specifications for 200 tasks, 128 revised — 956 utility specifications; 128 revised after automatic generation (p. 10): "Overall, we generated 956
utility specifications for the 200 normal tasks. Among them, we revised 128 specifications"
- Best evaluated defense still leaves high ASR — Table 5, DeepSeek-V4-Pro, Scan & Repair row: SCR 45.78, TCR 87.16, ASR 46.62 (total) (p. 17): "Scan & Repair
6.86 83.38 90.50 6.88 91.21 91.00 83.42 88.08 5.00 85.98 85.98 0.00 45.78 87.16 46.62"

- Boundary (search pipeline): It does not show that any defense generalizes beyond the tested harnesses or that its ASR figures estimate deployment risk, and it cannot say whether an agent's internal measurement would predict the violations it scores. The specification oracle evaluates traces after execution; it is not a runtime monitor that prevents harm.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2506.15253v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2506.15253
- Versioned PDF: https://arxiv.org/pdf/2506.15253v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-00.xml` (SHA-256 `0938292880cdfb17990f15053c6adb7a4143c562ec73b016efbf2291436b7b03`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2506.15253 (captured bytes SHA-256 `1b379b09175f7df99a98203c3bfc55d44b472fdadd5a0ca408520b28e53c1539`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 359

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

