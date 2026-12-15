---
type: paper
provenance: external-literature
paper_id: PPR-DOI-756A4525AFAFC419
title: "Closed-Gate Activations Carry One Bit: Binary-Gated Static Biases, Downstream Cascades, and Zero-Cost Sparsity Compensation in Gated MLPs"
authors: ["Ziyang Xu"]
year: 2026
doi: "10.48550/arxiv.2612.21007"
doi_type: arxiv-repository-doi
arxiv: "2612.21007v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.21007"
latest_url: "https://arxiv.org/abs/2612.21007"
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
digest_date: 2026-12-15
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "57d3657325fc25a0b3470d6387377e4395269b7dc04048c25d85ceeafaa138fe"
arxiv_abs_html_sha256: "0eb12985d0700118329deb645002aa8dcb066895f7af5cc8e4ca43593ade6a51"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Closed-Gate Activations Carry One Bit: Binary-Gated Static Biases, Downstream Cascades, and Zero-Cost Sparsity Compensation in Gated MLPs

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

- `Digest: December 15`; ledger line 209; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Closed-Gate Activations Carry One Bit: Binary-Gated Static Biases, Downstream Cascades, and Zero-Cost Sparsity Compensation in Gated MLPs** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across six dense, hybrid, and GeGLU models (2B-31B) on N = 100 MATH-500 traces in the deepest 40% of layers, replacing closed-gate Q3 activations with a constant recovers 30.7%-71.8% of full-vocabulary KL divergence whereas keeping only the 1-bit firing mask times a fixed conditional mean recovers 76.0%-88.5%, and on non-math MMLU-Pro (N = 600 pooled, 16,384-token cap) 1-bit replacement outperforms pure static by +4.50 percentage points pass@1 (p = 0.0018) and cuts length drift by 677 tokens while direct-path output injection accounts for at most 10.1% of static KL recovery. Under Wikitext-2-calibrated 50% deep-40% CATS pruning, closed-gate units account for 99.5%-164.7% of compensation gain, and CATS+MaskedFold matches dense pass@1 across the six reasoning suites (80.75% vs. 80.67%, p = 0.962, N = 1,200), cuts response length by 273 tokens versus FLAP on those six suites (p = 0.0026), and achieves 1.23x-1.45x gated-MLP single-token decode speedup over dense cuBLAS on 7B-31B models at 50% sparsity (1.48x at 70B scale). ([full text](https://arxiv.org/pdf/2612.21007v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Shows that the bounded negative lobe of SiLU/GeLU supplies a 1-bit operating-point bias driving downstream MLP cascades rather than direct logit writes, explaining adjacent-layer cancellation and why magnitude pruning harms long chains of thought while providing a zero-extra-matmul fix. Boundary: mechanistic KL and sparsity sweeps rely on single calibration splits without multi-seed variance, 70B speedups are isolated MLP-shape microbenchmarks, Section 6 MoE details are omitted in the provided text, and CATS+MaskedFold does not beat FLAP on Gemma-4-31B-It MATH-500 KL (0.0080 vs. 0.0073). ([full text](https://arxiv.org/pdf/2612.21007v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- 1-bit binary-gated static replacement raises full-vocabulary KL recovery over pure constant replacement across all six dense, hybrid, and GeGLU models on MATH-500. — +16.7 to +45.3 pp (reaching 76.0%–88.5%) (p. 3): "Multiplying the binary mask mt by the fixed conditional height µ+ (discarding all continuous amplitude variation A) raises KL recovery by +16.7 to +45.3 percentage points, reaching 76.0%–88.5% on all six models."
- On pooled non-math MMLU-Pro free generation (N = 600, 16,384-token cap), 1-bit static replacement matches clean pass@1 and beats pure static on accuracy and length drift. — +4.50 pp pass@1 (p = 0.0018) (p. 3): "Pure static replacement still loses −5.5 points pass@1 and adds +978 tokens, whereas 1-bit replacement matches clean accuracy (p = 0.480), beating pure static by +4.50 percentage points (p = 0.0018)"
- Direct-path bias injection before the final normalization layer accounts for little of static KL recovery and worsens KL on four of six models. — <= 10.1% (4/6 negative: -17.8% to -153.2%) (p. 4): "is at most 10.1% on all six models, and turns strictly negative on four of six (−17.8% to −153.2%): injecting the bias only at the output end makes the distribution worse than deleting Q3 ."
- CATS+MaskedFold delivers real single-token MLP decode speedup over dense cuBLAS via a fused compact-index Triton kernel at 50% sparsity. — 1.23x–1.45x on >=7B (1.48x at 70B) (p. 6): "Across all five ≥ 7B models at 50% sparsity, CATS+MaskedFold achieves 1.23×–1.45× real end-to-end gated-MLP decode speedup over dense cuBLAS and 1.48× at 70B scale (2.98× at 80% sparsity), matching FLAP latency within +0.46%"

- Boundary (search pipeline): Pages 7–10 (including Section 6 on MoE, GSM8K details, and Related Work) are omitted in the provided excerpt, leaving full routed-MoE breakdowns and per-seed rollout variance unverified. Non-reasoning Llama-3.1-8B-Instruct is evaluated at a 2,048-token cap (11.5%/8.5% dense truncation), CATS+MaskedFold trails FLAP slightly on Gemma-4-31B-It MATH-500 KL (0.0080 vs. 0.0073; chat Wiki 0.0092 vs. 0.0087), pooled pass@1 gain over FLAP (+1.50 pp) has p = 0.0714, and 70B speedup (1.48x) is a layer-shape microbenchmark rather than an end-to-end 70B model run.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.21007v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.21007
- Versioned PDF: https://arxiv.org/pdf/2612.21007v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.21007 (captured bytes SHA-256 `57d3657325fc25a0b3470d6387377e4395269b7dc04048c25d85ceeafaa138fe`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.21007.html` (SHA-256 `0eb12985d0700118329deb645002aa8dcb066895f7af5cc8e4ca43593ade6a51`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 209

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
