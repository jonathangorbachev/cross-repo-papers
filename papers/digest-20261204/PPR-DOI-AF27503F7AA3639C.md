---
type: paper
provenance: external-literature
paper_id: PPR-DOI-AF27503F7AA3639C
title: "CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization"
authors: ["Caleb Nguyen", "Meilin Chen", "Nadia Kowalski", "Arjun Subramanian"]
year: 2026
doi: "10.48550/arxiv.2612.05757"
doi_type: arxiv-repository-doi
arxiv: "2612.05757v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.05757"
latest_url: "https://arxiv.org/abs/2612.05757"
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
digest_date: 2026-12-04
digest_section: "Post-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04"
datacite_json_sha256: "98c2498d7e152ce13aff96715a01deb0b27ac8fb374107f18f1bfdd83f273399"
arxiv_abs_html_sha256: "7ecc9e04281bae94ce57f38d8f32ba0b714f60c3f18116681c9c2d0517377335"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization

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

- `Digest: December 4`; ledger line 198; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **CARAT: Contrast-Aware Token-Normalized Rollout Allocation for Efficient Group-Relative Policy Optimization** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across four backbones (1.5B–7B) and six math benchmarks under matched 4×H100 wall-clock budgets (3 seeds), CARAT reports average accuracy gains of +5.00 to +6.10 points over GRPO (39.20 vs. 34.20 on Qwen2.5-Math-1.5B; 47.60 vs. 41.50 on R1-Distill-1.5B; 50.20 vs. 44.37 on Qwen3-4B-Base; 50.62 vs. 44.85 on Qwen2.5-Math-7B) and +1.58–2.07 points over DUET, while reaching GRPO's 6.0 h R1-Distill-1.5B accuracy in 2.49 h (2.41× speedup). The paper proves an exact 1+CV_w^2(\sqrt{\ell}) efficiency ratio over unit-cost allocators and shows on R1-Distill-1.5B that CARAT cuts all-wrong token spend from 37.2% to 5.6% while its wave-causal baseline lowers adaptive-stopping gradient bias against an N=64 oracle from 4.1% to 0.6%. ([full text](https://arxiv.org/pdf/2612.05757v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Directly addresses RLVR post-training compute efficiency by correcting two structural flaws in adaptive GRPO schedulers—uniform rollout pricing despite 3× longer failing traces and binary non-degeneracy ignoring skewed-group variance—while proving zero optional-stopping bias via a wave-causal baseline. Limited to binary verifiable rewards (r in {0, 1}), math-only training (up to 8B dense models, with no 32B–70B or MoE tests), and synchronous multi-wave barriers (W=4) that assume batched vLLM prefix caching rather than fully asynchronous disaggregated workers. ([full text](https://arxiv.org/pdf/2612.05757v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Matched wall-clock training setup across four backbones — Matched wall-clock budget (150 GRPO steps) (p. 6): "Table 1 compares all methods under identical wall-clock budgets per backbone (matching 150 uniform GRPO steps)."
- Wall-clock speedup to GRPO accuracy on DeepSeek-R1-Distill-Qwen-1.5B — 2.49 h vs. 6.0 h (2.41× speedup) (p. 7): "On R1-Distill-1.5B (Figure 5a), C ARAT reaches GRPO’s 6.0 h accuracy (41.50%) in 2.49 h (2.41× speedup; 1.68× faster than GRESO, 1.45× faster than VIGOR, 1.24× faster than DUET)."
- All-wrong vs. frontier token allocation share on R1-Distill-1.5B — All-wrong 37.2% -> 5.6%; frontier 33.4% -> 76.4% (p. 6): "Figure 3(a) shows GRPO spends 37.2% of tokens on unsolved all-wrong prompts and only 33.4% on the 20%–80% frontier; C ARAT cuts all-wrong spend to 5.6% and channels 76.4% into the frontier."
- 3-seed stability margin over strongest baseline (DUET) across all four backbones — >6× cross-seed std over DUET (p. 16): "Table 8 reports 3-seed means and standard deviations across all four main backbones; C ARAT’s margin over DUET exceeds 6× the cross-seed std on every model."

- Boundary (search pipeline): All RL training runs use verifiable math prompts only (GPQA-Diamond and LiveCodeBench are zero-shot transfer checks, not trained domains), cold-start models lacking initial format adherence require 5 uniform warm-up steps before enabling pruning, and wall-clock speedups depend on synchronous batched vLLM prefix caching on 4×H100 GPUs.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.05757v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.05757
- Versioned PDF: https://arxiv.org/pdf/2612.05757v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-02.xml` (SHA-256 `d2ed026cfe8689cff32b2672da7f4c23d4997548cb1f57b2cb5a54e872846c04`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.05757 (captured bytes SHA-256 `98c2498d7e152ce13aff96715a01deb0b27ac8fb374107f18f1bfdd83f273399`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.05757.html` (SHA-256 `7ecc9e04281bae94ce57f38d8f32ba0b714f60c3f18116681c9c2d0517377335`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 198

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
