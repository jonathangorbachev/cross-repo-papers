---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E6628505C44EBEF7
title: "Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers"
authors: ["Qizhuo Xie", "Fang Niu", "Jiaxuan He", "Hui Qiu", "Qi Zheng", "Xiangyu Wu", "Bin Chong", "Tieke He"]
year: 2026
doi: "10.48550/arxiv.2612.12433"
doi_type: arxiv-repository-doi
arxiv: "2612.12433v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.12433"
latest_url: "https://arxiv.org/abs/2612.12433"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-09
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc"
datacite_json_sha256: "857c1a10521955aebc7cdd47b71c54dc9b4e39612c1bdc0b89b0316d9cf9773a"
arxiv_abs_html_sha256: "e7e82b2b458b5b22e82f35ef2490373ef5a1698895421e3a0721d635b7d6799c"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers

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

- `Digest: December 9`; ledger line 152; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Expressivity Gains and Frozen-KV Bottlenecks in Looped Transformers** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): The authors prove that under p-bit tiled softmax, any T-loop FLTp(T, H, d) model is simulated identically by an Alice-first T-round two-party protocol transmitting O(Hdp) bits per round—forcing T >= k loops on PCk,m (when T Hdp = o(m/k^2 - k log m)) versus ⌈log2(k+1)⌉ for LTp (4 vs. 15 loops verified at k=15) and Ω(m/(Hdp)) loops on DISJm versus 2 for LTp—while two-loop FLT matches LT on ORDERED and length-dependent PARITY. In controlled FP32 training on PCk,10 (m=10, 32 paired seeds, 10.0% chance), LT(3, 1, 48) reaches 100.0% best accuracy (65.4% mean at k=7) across k <= 7 before dropping to 14.1% mean (23.6% best) at k=8, whereas FLT(T, 1, 48) drops to 9.8–10.7% mean (11.3–18.0% best) whenever k > T; on 64-seed PARITYn at n=20, four-loop LT reaches 79.3 ± 23.3% test accuracy versus 50.2 ± 0.1% for FLT. ([full text](https://arxiv.org/pdf/2612.12433v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Provides an architectural guide for test-time looped LLMs and recurrent-depth designs by proving why freezing raw input KV caches breaks parallel multi-hop pointer doubling and cross-context pairing, and showing that each initial full-update LT loop halves the remaining sequential FLT loops for multi-hop reasoning while keeping later loops O(n) in attention. Theoretical bounds assume bidirectional attention, exact real or order-independent quantized tiled softmax without LayerNorm, and asymptotic domain sizes m for Theorem 4's lower bound (whereas trained pointer-chasing runs use m=10 with LayerNorm and curricula, exhibit seed variance on parity and deep hops, and do not train the hybrid schedule directly). ([full text](https://arxiv.org/pdf/2612.12433v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Freezing an uncontextualized KV cache reduces any T-loop FLT under finite-precision tiled softmax to a T-round two-party communication protocol. — T-round two-party protocol (p. 1): "Under finite-precision tiled softmax, however, freezing an uncontextualized input KV cache reduces any T -loop FLT to a T -round two-party communication protocol across any input partition."
- Lower bound of at least k loops for FLT on k-hop layered pointer chasing when T Hdp = o(m/k^2 - k log m). — T >= k loops (p. 6): "Theorem 4. For T Hdp = o(m/k 2 − k log m), if PCk,m ∈ FLTp (T, H, d), then T ≥ k."
- Set disjointness requires linearly many loops in FLT versus two loops in LT at O(log m) precision. — Omega(m/(Hdp)) vs 2 loops (p. 7): "Theorem 6. If D ISJm ∈ FLTp (T, H, d), then T = Ω(m/(Hdp)). In contrast, D ISJm ∈ LTp (2, 1) at precision p = O(log m)."
- Exact analytical and fixed-point verification of all binary language constructions up to n <= 100 and margin scalings. — 100% accuracy up to n <= 100 (p. 8): "Up to n ≤ 100, all PARITY and O RDERED constructions (Propositions 1 to 3 and Theorem 3) reach 100% accuracy and match Fig. 7(a)’s margin curves: Θ(1) for O RDERED and FLT PARITY, Θ(1/n) for attention-only LT, and Θ(1/n2 ) for uniform-attention and O(log i)-PE PARITY."

- Boundary (search pipeline): Neither set disjointness (DISJ_m) nor the hybrid LT-then-FLT schedule is evaluated with gradient training (only via exact fixed-point execution), and trained ORDERED models degrade to near-chance (~49–52%) at n=64 when quadratic positional features extrapolate out of distribution.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.12433v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.12433
- Versioned PDF: https://arxiv.org/pdf/2612.12433v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-02.xml` (SHA-256 `d8ac1822451a527f4b4a34c03cd11ad37626e88dba6ee6dff29bab0df30af9dc`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.12433 (captured bytes SHA-256 `857c1a10521955aebc7cdd47b71c54dc9b4e39612c1bdc0b89b0316d9cf9773a`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.12433.html` (SHA-256 `e7e82b2b458b5b22e82f35ef2490373ef5a1698895421e3a0721d635b7d6799c`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 152

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
