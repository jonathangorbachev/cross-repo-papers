---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2C033D2B9B27CBD3
title: "Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning"
authors: ["Xiaohu Xie", "Shahin Boluki", "Ketan Ramaneti", "Apoorva Kumar", "Benjamin Z. Yao"]
year: 2026
doi: "10.48550/arxiv.2611.38446"
doi_type: arxiv-repository-doi
arxiv: "2611.38446v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.38446"
latest_url: "https://arxiv.org/abs/2611.38446"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-12-03
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555"
datacite_json_sha256: "fd353bcd64fe27e2c0bbea751b38f29f2e1b42ace95995bacda140d2dc021254"
arxiv_abs_html_sha256: "6e65553cc163346c93b5ca55c86837e609069e49ad267cf695297808ba664868"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning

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

- `Digest: November 30–December 3`; ledger line 202; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Ratio-Free Policy Optimization: A Bias-Variance View of On-Policy Fine-Tuning** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): On Qwen3-4B trained on POLARIS-53K (math) and DeepCoder-16K (coding), increasing optimizer steps per batch from 1 to 8 to 32 degrades GRPO on MATH-500 (0.879 ±0.005 to 0.861 ±0.015 to 0.824) and collapses it on LiveCodeBench-v6 (0.667 to 0.384 to 0.235), whereas RFPO at 8 and 32 steps holds 0.873 ±0.012 to 0.875 ±0.006 on MATH-500 and 0.672 to 0.669 on LiveCodeBench-v6, and resists bypass-mode rollout drift at 8 steps per batch (0.866 ±0.005 MATH-500, 0.669 LCBv6 vs. GRPO's 0.718 and 0.041). Direct gradient probes at step-25 checkpoints show importance-weighted GRPO's squared bias reaching 15–27× the noise floor for k ≥ 8 on the RFPO checkpoint and 9–10× at k = 16, 31 on the GRPO checkpoint while RFPO achieves 2.5× and 1.3× lower MSE at k = 16 and 31, and dropping the reference model, KL term, and importance ratio makes RFPO 1.4× faster per step than KL-free GRPO at mbs=8 on math. ([full text](https://arxiv.org/pdf/2611.38446v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Directly actionable for LLM RL post-training infrastructure: shows that dropping importance ratios and KL penalties in favor of centered z-score advantages and per-token absolute probability clipping (delta = 0.1) preserves on-policy accuracy under heavy mini-batch reuse (K = 32) and decoupled rollout-engine mismatch while accelerating training steps. Sharp boundaries: evaluated only on 4B-scale models (Qwen3-4B, plus single-run Phi-4-mini-reasoning) with mostly single-run coding/bypass evaluations, step-25 gradient probes restricted to 2.0 x 10^8 parameters, performance degradation under combined heavy policy and bypass drift (mbs=8 bypass drops to 0.794 MATH-500 / 0.568 LCBv6), and unbounded sequence-level log-ratio drift (mean absolute sum 8.6–11.7 at k = 31). ([full text](https://arxiv.org/pdf/2611.38446v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- RFPO preserves strict-on-policy math and coding performance across 8 and 32 inner optimizer steps per batch while GRPO degrades and collapses on coding — RFPO 0.873-0.875 (MATH-500), 0.67 (LCBv6) vs GRPO 0.824, 0.24 at 32 steps (p. 1): "As optimizer steps per batch grow from 1 to 8 to 32, GRPO degrades from 0.879 to 0.861 to 0.824 on MATH-500 and collapses on LiveCodeBench-v6 (0.67 to 0.38 to 0.24), while RFPO stays at 0.873–0.875 and 0.67, matching strict on-policy GRPO."
- Under bypass-mode rollout drift at 8 steps per batch, GRPO collapses on both math and coding while RFPO remains nearly unaffected — RFPO 0.866 / 0.67 vs GRPO 0.718 / 0.04 (p. 1): "Under bypass-mode rollout drift (8 steps per batch), GRPO collapses (0.861 → 0.718 on MATH-500, 0.38 → 0.04 on coding) while RFPO is nearly unaffected (0.866 / 0.67)."
- Direct gradient probe on the step-25 RFPO checkpoint shows lower MSE for the ratio-free estimator at high drift (k = 16, 31) — 2.5x lower MSE at k = 16, 31; IS bias^2 15-27x vs RF 0.9-1.7 noise floor (p. 5): "At the step-25 checkpoint of an RFPO run, the squared bias of ĝIS grows to 15–27× the noise floor for k ≥ 8, while that of ĝRF stays at 0.9–1.7; with similar variances, ĝRF ’s MSE is 2.5× lower at k = 16 and 31."
- Over three independent math runs at mbs=8, RFPO outperforms GRPO by 4.6 points on full MATH-500 and matches strict on-policy GRPO — 0.869 ± 0.011 vs 0.823 ± 0.012 (strict on-policy 0.874) (p. 9): "Over three independent runs at mbs=8 (consistent with the Table 1 re-runs), RFPO reaches 0.869 ± 0.011 on MATH-500 and GRPO 0.823 ± 0.012, a gap of 4.6 points, while strict on-policy GRPO reaches 0.874."

- Boundary (search pipeline): Pages 10–17 (Sections 5.3–5.5 and Appendices A–F) were omitted in the supplied excerpt, preventing direct inspection of intermediate ablation tables and wall-clock breakdowns; coding and several bypass/ablation arms are single runs, and RFPO coding runs experienced isolated preemption-related evaluation drops (0.00 and 0.41–0.42) mitigated by reporting medians; training-curve math runs used a 100-problem subset without saved checkpoints (requiring re-runs in Table 1); and one RFPO bypass-8 AIME evaluation did not complete (n = 2).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.38446v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.38446
- Versioned PDF: https://arxiv.org/pdf/2611.38446v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-11.xml` (SHA-256 `74feb5231198c5d933eaeb6590ccd3996ed7b2061c91f59717c32e9efac7c555`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.38446 (captured bytes SHA-256 `fd353bcd64fe27e2c0bbea751b38f29f2e1b42ace95995bacda140d2dc021254`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.38446.html` (SHA-256 `6e65553cc163346c93b5ca55c86837e609069e49ad267cf695297808ba664868`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 202

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
