---
type: paper
provenance: external-literature
paper_id: PPR-DOI-79BFFC945E445A0B
title: "Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits"
authors: ["Yuxiang Lu", "Dongjie Wang", "Yanjie Fu", "Yanyong Huang", "Dong Han", "Wei Fan"]
year: 2026
doi: "10.48550/arxiv.2612.07676"
doi_type: arxiv-repository-doi
arxiv: "2612.07676v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07676"
latest_url: "https://arxiv.org/abs/2612.07676"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-07
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "1c05859c54e8cb810e0d45254e5b313bcd2ab7f1e16b6a7a9ddd099696a23245"
arxiv_abs_html_sha256: "00413ba02c63f69b508c927bce4da471dc9610f4dea8369bf71d5d76a7616a89"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits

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

- `Digest: December 7`; ledger line 195; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Minimalist Recursive Self-Improvement: Autonomous Strategy Evolution and Its Stability Limits** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Starting directly from Qwen2.5-Math-1.5B Base on a 25,492-family math pool under a shared 3,000-token inference budget, outcome-only MinRSI (rank-32 LoRA, Dr. GRPO, binary 0/1 verification) across three dynamic seeds reaches 67.78% ± 0.99 pp on Unified Audit (n = 5,292) and 71.28% ± 1.04 pp on ShadowAudit (n = 3,889) at R15 in 29.42–29.91 A100-hours, beating four-action supervised ScafRSI M22 (57.28% ± 1.02 pp and 59.39% ± 1.65 pp in 108.02–111.50 RTX 4090-hours) by +10.51 and +11.89 pp while matching ScafRSI's mean in 7.78%–9.47% of reported native device-hours and reaching 67.40±0.75% across 14,810 external problems at R14 (vs. 43.60% at M0). Without shaping rewards, text-only MinRSI raises representative token efficiency 2.44× (386 to 942 correct/M tokens) and transiently amplifies Python generation before retreating 19 to 29 percentage points across three dynamic seeds and a single Uniform control (68.42% at R15), whereas forking R5 into live-Python Online TIR raises Tool-On at a cost to Tool-Off accuracy and extending one seed to R17 pushes tool invocation to nearly 95% while dropping accuracy in both modes. ([full text](https://arxiv.org/pdf/2612.07676v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Directly relevant to post-training and RLVR dynamics: it shows that SFT warm-ups, teacher distillation, learned reward models, and adaptive curricula are unnecessary to avoid collapse on K12-heavy math RL, and demonstrates with inverted-U text-only trajectories plus an R17 over-invocation failure that strategy/tool frequency is not a monotonic proxy for reasoning capability. Sharp boundaries: evaluated only on one 1.5B math base model under a 3,000-token inference budget with native device-hours unnormalized across RTX 4090 and A100-40GB, single-seed Uniform and R17 extensions, and pages 9–32 (containing the remainder of Table 2, Sections 4–5, and referenced Appendices A–D and F–G) omitted from the visible excerpt. ([full text](https://arxiv.org/pdf/2612.07676v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- MinRSI R15 Dynamic vs. ScafRSI M22 unified greedy endpoint accuracy under 3,000-token budget — 67.78% ± 0.99 pp (Unified Audit), 71.28% ± 1.04 pp (ShadowAudit) (p. 6): "Running outcome-only MinRSI directly from the raw base model without SFT, teacher supervision, reference solutions, replay, or full-parameter tuning reaches 67.78% ± 0.99 pp on Unified Audit and 71.28% ± 1.04 pp on ShadowAudit at R15."
- Native training device-hour ratio to match ScafRSI M22 mean accuracy — 7.78%–9.47% of ScafRSI native device-hours (7.59%–7.79% own-seed) (p. 7): "Measured against each seed’s complete ScafRSI search ledger, MinRSI attains the common ScafRSI mean in 7.78%–9.47% of ScafRSI’s reported native device-hours, and attains its corresponding own-seed ScafRSI endpoint at generation 4 in 7.59%–7.79%."
- Autonomous inverted-U Python code generation retreat in text-only MinRSI — -19 to -29 pp Python code generation retreat (p. 2): "Rather than locking in that behavior, all three dynamic seeds and the uniform control subsequently retreat from Python code generation by 19 to 29 percentage points while mathematical accuracy continues to climb."
- R16-to-R17 Online TIR over-invocation degradation in Seed 1 — nearly 95% tool invocation with sharp accuracy drop in Tool-On and Tool-Off (p. 2): "Finally, pushing one online lineage past its plateau from generation 16 to generation 17 exposes the mirror image of the text-only retreat: tool invocation climbs to nearly 95%, yet confirmed accuracy drops sharply in both Tool-On and Tool-Off evaluation."

- Boundary (search pipeline): Middle sections (Sections 3.3–6 and Appendices A–G, including the full 27-configuration Table 2 rows, exact R5-fork Tool-On/Tool-Off tables, R16–R17 quantitative accuracy drops, reward-shuffling trajectories, and non-math retention metrics) are omitted from the visible excerpt; additionally, Uniform, reward-shuffling, M22+3RL pilot, and R17 extension are single-seed runs, and native device-hours compare RTX 4090 vs. A100-40GB without equal-FLOPs normalization.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07676v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07676
- Versioned PDF: https://arxiv.org/pdf/2612.07676v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07676 (captured bytes SHA-256 `1c05859c54e8cb810e0d45254e5b313bcd2ab7f1e16b6a7a9ddd099696a23245`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07676.html` (SHA-256 `00413ba02c63f69b508c927bce4da471dc9610f4dea8369bf71d5d76a7616a89`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 195

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
