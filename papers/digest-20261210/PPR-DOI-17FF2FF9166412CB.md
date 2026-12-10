---
type: paper
provenance: external-literature
paper_id: PPR-DOI-17FF2FF9166412CB
title: "Flash-GDN2 (Part 1): Fast and Spectrally Bounded Gated DeltaNet-2 on Blackwell"
authors: ["Aman Urumbekov"]
year: 2026
doi: "10.48550/arxiv.2612.14177"
doi_type: arxiv-repository-doi
arxiv: "2612.14177v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14177"
latest_url: "https://arxiv.org/abs/2612.14177"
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
categories: ["cs.LG", "cs.CV"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "d7d81f07b623813f6f8641441543bb4125516855c73751845496a2e932a06c87"
arxiv_abs_html_sha256: "f3c70eddb8c8a5c253ea24db2a3d481aeae647a458db8e00c8ff02fc9c80cb46"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Flash-GDN2 (Part 1): Fast and Spectrally Bounded Gated DeltaNet-2 on Blackwell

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

- `Digest: December 10`; ledger line 128; section: Pre-training; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Flash-GDN2 (Part 1): Fast and Spectrally Bounded Gated DeltaNet-2 on Blackwell** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): On a public 1.45B (95.1B-token) GDN-2 checkpoint, Flash-GDN2's warp-register ellipsoid projection (kkt_frob) reports zero-retrain 64K/128K ΔPPL reductions of 1.88–3.44× vs. beta_guard and 1.43–2.33× vs. Su-Perp while retaining 91.3% aggregate erase contrast (vs. beta_guard flattening 96.7% of k^2-weighted contrast) and enforcing \|\|M_t(b_q)\|\|_2 <= 1 + 10^-5 across 102,400 synthetic BF16 rows. On NVIDIA B200 (FP32 g), its CuTe DSL/Triton kernels report 2.90–4.49× faster prefill and 3.84–5.99× faster training than NVlabs Triton GDN-2 (at -62.7% to -67.2% default VRAM, beating FlashAttention-4 from 8K), alongside 1.50–2.47× dense/varlen training speedups over cuDNN 9.26 FROST (beta_guard) and 6,484 GB/s T=1 decode (4.19–6.11× vs. cuDNN). ([full text](https://arxiv.org/pdf/2612.14177v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Directly relevant to long-context recurrent pre/post-training and Blackwell kernel co-design, showing that fixed-D nearest-point ellipsoid projection preserves fast-channel erase selectivity and shifts the FlashAttention-4 training crossover down to 8K without altering GDN-2's recurrence. Sharp boundary: LM evaluation is limited to zero-retrain ΔPPL on one 1.45B checkpoint (no guarded training run yet, Nemotron GDN-2 and live 8xB200 NCCL validation are reserved/simulated, and pages 10–33 are omitted from the excerpt), slow-channel contrast (\|g_i\| < 0.01) still contracts to 4.7%–25.1%, and the BF16 certificate assumes exact (k_t, g_t) with unbounded worst-case (1+tau)^T growth over infinite horizons. ([full text](https://arxiv.org/pdf/2612.14177v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Zero-retrain 64K/128K ΔPPL reduction and contrast retention on public 1.45B GDN-2 LM — 1.9–3.4× less ΔPPL vs. beta_guard; 91.3% contrast kept (p. 1): "On a public 1.45B (95.1B-tok) GDN-2 checkpoint, kkt_frob cuts zero-retrain 64K/128K ΔPPL 1.9–3.4× vs. beta_guard while keeping 91.3% aggregate contrast."
- B200 training speedup, VRAM reduction, and cuDNN 9.26 FROST comparison — 3.8–6.0× vs. NVlabs Triton (-62.7% VRAM); 1.50–1.76× vs. cuDNN 9.26 FROST (D=128) (p. 1): "On B200 (𝐻=16, 𝐷=128, FP32 𝑔 ), Flash-GDN2 beats NVlabs Triton by 3.8–6.0× (5.2–6.0× at 32K–64K, −62.7% VRAM), outperforms cuDNN 9.26 FROST (beta_guard) by 1.50–1.76× on 𝐷=128 (2.2× 𝐷=64, 4.2–6.1× decode)"
- Unnecessary firing and contrast collapse under beta_guard on 1.45B checkpoint — 44.3% unnecessary firing; 96.7% contrast flattened (p. 2): "A single slow memory channel forces beta_guard to fire unnecessarily on 44.3% of token-head rows on the public 1.45B checkpoint and flattens 96.7% of 𝑘 2 -weighted erase contrast"
- Interior margin rho=31/32 distortion vs. raw BF16 violation reduction — +0.22% median distortion; raw BF16 violations 13.66% -> 0.013% (p. 8): "Setting 𝜖 = 1/32 (𝜌 = 31/32) adds only +0.22% median operator distortion while cutting raw BF16 violations from 13.66% to 0.013%"

- Boundary (search pipeline): Pages 10–33 (kernel details, full Table 5 shapes, Section 5 checkpoint breakdown, Section 6 numerical audit) are omitted from the visible text, preventing full audit of those tables. No guarded end-to-end pretraining or post-training run is reported yet—LM quality is evaluated only via zero-retrain ΔPPL on one 1.45B checkpoint, Nemotron GDN-2 slots are reserved placeholders, and Context Parallelism is simulated rather than validated on live 8xB200 NCCL.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14177v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14177
- Versioned PDF: https://arxiv.org/pdf/2612.14177v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14177 (captured bytes SHA-256 `d7d81f07b623813f6f8641441543bb4125516855c73751845496a2e932a06c87`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14177.html` (SHA-256 `f3c70eddb8c8a5c253ea24db2a3d481aeae647a458db8e00c8ff02fc9c80cb46`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 128

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
