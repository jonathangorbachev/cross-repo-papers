---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AFA4685EC59E443A
title: "TERM: Target-Free Jailbreak Defense via Entropy-Guided Residual Modulation"
authors: ["Yunkai Dang", "Wanyu Zhang", "Meiyi Zhu", "Qi Fan", "Tianyu Ding", "Wenbin Li"]
year: 2026
doi: "10.48550/arxiv.2611.13577"
doi_type: arxiv-repository-doi
arxiv: "2611.13577v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13577"
latest_url: "https://arxiv.org/abs/2611.13577"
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
categories: ["cs.CR", "cs.CL"]
primary_category: "cs.CR"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5"
datacite_json_sha256: "f721be32dc0e138643b4b9553d00f27ecdc0823fc96f244171453272a7c95792"
arxiv_abs_html_sha256: "a729b8e38116a3d7de9c5fc1a71d58da4580f3d58c70cc7c6f1124491f2f0ef4"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# TERM: Target-Free Jailbreak Defense via Entropy-Guided Residual Modulation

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

- `Digest: November 11`; ledger line 373; section: Safety, alignment, and other standing foundations; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **TERM: Target-Free Jailbreak Defense via Entropy-Guided Residual Modulation** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): TERM reaches mean DSR 97.00%, 98.43% and 89.29% with ORR 1.43%, 0.60% and 6.77% on LLaMA-3.1, Qwen2.5 and Gemma-2, 3.43 to 6.72 points of mean DSR above the strongest tabulated baseline (AdaSteer). The intervention is not free: on Qwen3-14B, 15.85% of attack prompts move from successful to blocked but 8.62% move the other way, and 6.00% of benign prompts move from non-refusal to refusal. ([full text](https://arxiv.org/pdf/2611.13577v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The comparison is benchmark-level and judged by GPT-4o, with no seeds, repeated generations or confidence intervals, and the AlphaSteer comparison on six shared attacks puts TERM below that baseline on Qwen2.5 and Gemma-2. For 9D it is a concrete case of an internal scalar (attention entropy) driving a per-token intervention without a fixed direction, but it does not show that entropy identifies harm or that the gain survives an adaptive attacker. ([full text](https://arxiv.org/pdf/2611.13577v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- TERM leads the seven main-table baselines on mean defense success across the three primary backbones — mean DSR 97.00%, 98.43%, 89.29% on LLaMA-3.1, Qwen2.5, Gemma-2; 3.43 to 6.72 points above the strongest compared baseline (AdaSteer) (p. 6): "Our method achieves average DSRs of 97.00%, 98.43%, and 89.29% on LLaMA-3.1, Qwen2.5, and Gemma-2, respectively, yielding improvements between 3.43 and 6.72 percentage points over the strongest compared baseline."
- The same runs give the lowest over-refusal rate of the nine tabulated methods — ORR 1.43%, 0.60%, 6.77% on LLaMA-3.1, Qwen2.5, Gemma-2 (mean of XSTest and OKTest) (p. 6): "At the same time, it obtains the lowest ORR across all three backbones, with rates of 1.43%, 0.60%, and 6.77% on LLaMA-3.1, Qwen2.5, and Gemma-2, respectively."
- The ablation shows calibration and accumulation control over-refusal while normalization and signed scaling carry defense — full method 97.00% DSR / 1.43% ORR; without accumulation 94.00% DSR / 83.40% ORR; without prefill baseline 93.71% / 77.83% (p. 22): "The full method achieves the highest mean DSR (97.00%), the lowest reported ORR (1.43%), and the highest Score (95.57) among the evaluated variants. Removing signal accumulation or the prefill baseline retains mean DSRs of 94.00% and 93.71%, respectively, but raises ORR to 83.40% and 77.83%."
- Gains on the Qwen3 scale sweep are real but non-monotonic in parameter count — combined score Qwen3-1.7B 32.00 to 74.87; Qwen3-8B 61.97 to 64.46 (p. 7): "The gains vary with model size: Qwen3-1.7B improves from 32.00 to 74.87, whereas Qwen3-8B improves from 61.97 to 64.46."
- General instruction following stays near parity by AlpacaEval win rate against each undefended model — win rates 50.50%, 51.93%, 48.76% for LLaMA-3.1-8B, Qwen2.5-7B, Gemma-2-9B (p. 24): "On AlpacaEval, TERM achieves win rates of 50.50%, 51.93%, and 48.76% against the corresponding undefended LLaMA-3.1-8B, Qwen2.5-7B, and Gemma-2-9B models, respectively."
- Sample-level transitions show adverse as well as beneficial flips on Qwen3-14B — attacks 15.85% successful-to-blocked vs 8.62% blocked-to-successful; benign 1.64% refusal-to-non-refusal vs 6.00% non-refusal-to-refusal (p. 26): "For example, on Qwen3-14B, 15.85% of attack prompts change from successful to blocked, while 8.62% change from blocked to successful. Meanwhile, 1.64% of benign prompts change from refusal to non-refusal, whereas 6.00% change from non-refusal to refusal."

- Boundary (search pipeline): Does not establish that attention-entropy deviation is a harm signal or that the residual modulation acts through a safety mechanism: the authors call the control state a strength signal, the refusal direction used in the visualizations is post hoc, and no probe or ablation isolates a causal pathway. It also does not establish robustness to adaptive or multi-turn attacks, which the paper leaves to future work, nor that the gains come without the adverse per-sample flips it reports.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13577v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13577
- Versioned PDF: https://arxiv.org/pdf/2611.13577v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-29.xml` (SHA-256 `15c1e7283d3796dc78e22b297f2ca7bd56d8b71c21afb9423de663e4b9ff60b5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13577 (captured bytes SHA-256 `f721be32dc0e138643b4b9553d00f27ecdc0823fc96f244171453272a7c95792`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 373

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

