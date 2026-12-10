---
type: paper
provenance: external-literature
paper_id: PPR-DOI-DC5ABB8CCA071FDC
title: "Steepest Paths First: The Initial Fisher Geometry of Reasoning RL"
authors: ["Qihong Lin", "Wenyi Fang", "Huabing Yan"]
year: 2026
doi: "10.48550/arxiv.2611.39758"
doi_type: arxiv-repository-doi
arxiv: "2611.39758v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.39758"
latest_url: "https://arxiv.org/abs/2611.39758"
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
arxiv_api_bytes_sha256: "bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5"
datacite_json_sha256: "af9fe2069b320d329cf5b691f99486da5f4245a717e331d9d3e6e2d162014ff1"
arxiv_abs_html_sha256: "d0fc3d01ad4e79699fc8898d5193d7df06f333e80b8b3268c79aded46837b497"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Steepest Paths First: The Initial Fisher Geometry of Reasoning RL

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

- `Digest: November 30–December 3`; ledger line 210; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Steepest Paths First: The Initial Fisher Geometry of Reasoning RL** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Lin et al. report that a single reference-calibrated BF16 shift along the unlabeled step-0 top Fisher direction u0 (where ~10^{-5} of parameters carry half the energy) lifts Qwen3-0.6B held-out MATH accuracy by 13.77 percentage points (dev +14.0 pp) and expands mean length 4.2×, while BF16 decomposition of 40-step GRPO (+26.4 pp, 3-seed mean) assigns 15.7 pp to the 6D Fisher subspace D6 and 8.3–11.7 pp to its orthogonal complement E⊥. Between steps 10 and 20, cross-subset reproducible reward gradients drop from 11.1%–22.0% to 1.5%–3.6% alongside rising 4k truncation (2.1%–3.9% to 15.5%–22.4%), after which sub-ULP FP32 accumulation in E⊥ drives refinement (syncing FP32 to BF16 every 10 or 20 steps lowers 3-seed lockbox accuracy by 1.96–3.05 pp). ([full text](https://arxiv.org/pdf/2611.39758v1))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Sharpens RLVR mechanics and mixed-precision training by separating early latent mode release in D6 (where naive FP32-only ablation fails via a half-ULP BF16 dead zone) from diffuse post-step-20 learning in E⊥, and showing that sub-ULP FP32 master-weight accumulation drives late refinement. Boundary: RL experiments use KL-free, clip-free single-step GRPO mainly on MATH with 0.6B-8B models (3 seeds at 0.6B; 1-2 seeds for Qwen3-8B, Qwen2.5-1.5B, and masked sync), u0 unit dose uses a step-40 reference checkpoint while cross-model steering sweeps report best evaluation-split doses, and middle sections are omitted in the provided excerpt. ([full text](https://arxiv.org/pdf/2611.39758v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Single BF16 shift along unlabeled step-0 u0 substantially raises Qwen3-0.6B MATH accuracy without RL updates. — +14.0 pp (dev), +13.77 pp (held-out) (p. 2): "Without any RL updates, one BF16 shift along u0 raises dev accuracy by 14.0 pp and held-out accuracy by 13.77 pp (Figure 1b), showing that a large share of early RL gains reflects unlocking pre-existing habits."
- BF16 execution decomposition splits 40-step GRPO gains into D6 mode release and orthogonal E⊥ refinement. — 15.7 pp (CD6), +8.3–11.7 pp (E⊥) (p. 2): "restoring this D6 component (CD6 ) alone reproduces 15.7 pp of the 40-step held-out gain and nearly all of the length growth. Adding the Euclidean orthogonal complement E⊥ to CD6 adds another 8.3–11.7 pp in accuracy"
- Cross-problem reproducible reward gradients drop sharply between steps 10 and 20 as 4k truncation rises. — 11.1%–22.0% to 1.5%–3.6% (reprod. gR); 2.1%–3.9% to 15.5%–22.4% (trunc.) (p. 41): "Between steps 10 and 20, the cross-subset numerator of sbR falls sharply across all three seeds (Table C.1) alongside rising 4k truncation (2.1%–3.9% → 15.5%–22.4%)."
- Damped natural gradient removes most predicted step-0 lengthening while preserving most predicted accuracy gain. — 85%–87% length removed; 87%–96% accuracy gain retained (p. 5): "Reducing the influence of large Fisher eigenvalues removes 85%–87% of the predicted first-order log-length response and eliminates reflection-token growth while retaining 87%–96% of the predicted first-order accuracy gain"

- Boundary (search pipeline): Middle sections (pages 10-40) are omitted in the provided excerpt; RL runs use KL-free, clip-free single-step REINFORCE GRPO mainly on MATH with 0.6B-8B models (3 seeds at 0.6B, 1 seed for Qwen3-8B and Seed-A masked sync, 2 seeds for Qwen2.5-1.5B), and u0 unit dose calibration still depends on a step-40 reference RL checkpoint.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.39758v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.39758
- Versioned PDF: https://arxiv.org/pdf/2611.39758v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-13.xml` (SHA-256 `bfb456cf8602a8504ee1a5d6a6faaeff6c90694cbaf96c9af86dadb0690481c5`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.39758 (captured bytes SHA-256 `af9fe2069b320d329cf5b691f99486da5f4245a717e331d9d3e6e2d162014ff1`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2611.39758.html` (SHA-256 `d0fc3d01ad4e79699fc8898d5193d7df06f333e80b8b3268c79aded46837b497`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 210

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
