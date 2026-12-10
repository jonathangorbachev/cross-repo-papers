---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5D6FF598CD4D61D8
title: "Price, Don't Erase: An Amplitude Budget That Generalizes Per-Token Normalization"
authors: ["Meiying Xue", "Bing Zhou"]
year: 2026
doi: "10.48550/arxiv.2612.14305"
doi_type: arxiv-repository-doi
arxiv: "2612.14305v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.14305"
latest_url: "https://arxiv.org/abs/2612.14305"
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
categories: ["cs.LG", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-12-10
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689"
datacite_json_sha256: "3c146f7329a83c8349328281e912f1764e8a7ae274dfe3389c7b411b9a7e9bfb"
arxiv_abs_html_sha256: "1f3cbeca5f6ca8db5701a74e1aeee2c22ec8b332e8a28c9a6e1454cf02e7ff4d"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# Price, Don't Erase: An Amplitude Budget That Generalizes Per-Token Normalization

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

- `Digest: December 10`; ledger line 121; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **Price, Don't Erase: An Amplitude Budget That Generalizes Per-Token Normalization** · P1
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Across 157 public checkpoints (35 finals up to 32B parameters), Xue and Zhou report 186x median first-token residual amplitude without a sublayer write norm (n=22) versus 1.3x with one (n=13), and introduce AnchorNorm—a parameter-free, causal read-side amplitude budget bounded by A nats around the BOS token's RMS. In paired ClimbMix runs (3 seeds), AnchorNorm (A=1) cuts first-token amplitude from 64.7x to 5.0x at d12 and 160.6x to 11.9x at 0.48B, preserves last-3-layer position-0 attention mass at 0.20 (vs. 0.09 for OLMo-2 13B) while improving d12 ReLU2 loss by -3.5 on Delta bpb x1000 (0.2-0.5% overall), and survives naive per-tensor INT8 PTQ on real integer kernels up to 0.78B parameters (remaining experimental tables are in the truncated pages). ([full text](https://arxiv.org/pdf/2612.14305v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Mechanistically separates quantization-breaking massive activation amplitude from the functional attention-sink valve, showing that read-side amplitude pricing—unlike write-side norms that leave the representation half-recovered and can hurt loss (+5.2 on Delta bpb x1000 for sandwich norms)—maintains higher effective rank, keeps the sink's attention mass, and survives naive per-tensor INT8 PTQ on real integer kernels. Sharp boundary: controlled training only reaches 0.78B parameters (Chinchilla horizon, 3 seeds) and requires a fixed BOS token at position 0 in causal LMs, while pages after page 5 are omitted due to truncation (23,190 bytes), leaving full experimental tables and limitations unverified. ([full text](https://arxiv.org/pdf/2612.14305v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Public checkpoint survey links massive activations to absence of write normalization rather than read normalization — 1.3× (n=13) with write norm vs 186× (n=22) without (p. 3): "Marginally, a write norm gives median 1.3× (n=13) against 186× without one (n=22). This identification was unavailable until Gemma, because no earlier public family occupied the read = write = 1 cell, and the two were perfectly confounded."
- Dynamic per-tensor W8A8 PTQ degradation at d12 and 0.48B (3 seeds) — +0.019 vs +0.132 bpb at d12 (7.0× less); +0.063 vs +0.461 at 0.48B (7.3× less) (p. 6): "Under naive, outlier-unaware W8A8 with a dynamic per-tensor activation scale (each call’s absmax), the d12 baseline of Table 2 degrades by +0.132 bpb and AnchorNorm by +0.019, 7.0× less, 3/3 seeds."
- Static calibrated per-tensor W8A8 damage on deployed/matched kernels across scales and corpora (3 seeds) — +0.079 vs +0.363 bpb (0.48B); +0.10 vs +1.19 bpb (0.78B); +0.056–0.057 vs +0.176–0.211 (d12) (p. 6): "with a static, calibrated per-tensor scale, the cheapest deployed scheme, RMSNorm’s damage is 4.6× AnchorNorm’s at 0.48B, 12× at 0.78B and 3.2–3.7× at d12 on two further corpora, 3/3 seeds each."
- Position-0 attention valve survives amplitude suppression at d12 (3 seeds) — ~9% attention mass on position 0 in both despite 60× BOS amplitude difference (p. 7): "Averaged over layers, RMSNorm and AnchorNorm place the same ∼9% of attention mass on position 0 (d12, 3 seeds) while the BOS amplitude differs 60×; over the last three layers AnchorNorm places more (Figure 1)."

- Boundary (search pipeline): Pre-training runs only extend to 0.78B parameters at Chinchilla token budgets with 3 seeds and predominantly ReLU^2 MLPs; the method assumes causal masking and an invariant BOS token at position 0 (failing to beat RMSNorm with non-BOS references); optimal budget A drifts upward with scale (A=2 beating A=1 at 0.48B and 0.78B); and in the appendix GELU baseline underperforms ReLU^2/SwiGLU by 0.9%, while streaming KV-eviction perplexity is only evaluated on re-laid contiguous windows rather than live decoding.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.14305v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.14305
- Versioned PDF: https://arxiv.org/pdf/2612.14305v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-02.xml` (SHA-256 `ed841335a5cc5576ae0b6019f6445fe7c881feeb2f46c626bbf71257b4b20689`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.14305 (captured bytes SHA-256 `3c146f7329a83c8349328281e912f1764e8a7ae274dfe3389c7b411b9a7e9bfb`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.14305.html` (SHA-256 `1f3cbeca5f6ca8db5701a74e1aeee2c22ec8b332e8a28c9a6e1454cf02e7ff4d`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 121

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
