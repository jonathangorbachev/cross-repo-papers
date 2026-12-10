---
type: paper
provenance: external-literature
paper_id: PPR-DOI-B42DADBE84A09A59
title: "MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale"
authors: ["Xunhao Lai", "Vito Zhang", "Yufeng Yang", "Weiqi Xu", "Xiaoyu He", "Xiaolong Li", "Yanxi Wu", "Haichao Zhu", "Qingliang Zhang", "Da Chen", "Zihang Ma", "Xingyi Han", "Yulong Ao", "Songquan Zhu", "Jinkai Hu", "Zhaowu Pan", "Zekun Li", "Jiayao Li", "Ziyao Ren", "Simin Xiong", "Jingkai Zhou", "Haohai Sun", "Pengyu Zhao"]
year: 2026
doi: "10.48550/arxiv.2612.07395"
doi_type: arxiv-repository-doi
arxiv: "2612.07395v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07395"
latest_url: "https://arxiv.org/abs/2612.07395"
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
digest_section: "Pre-training"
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
datacite_json_sha256: "38557cabe4d284e3aee29fb08d72009564ed395fa9ef101de9e87a1b7a49c453"
arxiv_abs_html_sha256: "151fd658539a4e7e2a7e666ff3912f782d814110f1ea27e5d21ebb35bc4501d1"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale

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

- `Digest: December 7`; ledger line 167; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **MiniMax Sparse Attention 2: Hardware-Efficient Long-Context Modeling at Frontier Scale** · P1
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Co-designed for GPU matrix-unit arithmetic intensity and SFU limits, MSA2 (B = 16, k = 128) replaces MSA's 4-head GQA (B = 128) with shared-KV MQA (H_q = 128, d_h = 256, rotary-free d_v = 192), an exp-free 16-head max-max indexer with 4× Softmax Pool compression, and 2-layer lookahead, cutting per-token, per-layer KV cache by 4× over MiniMax-M3 in the 2.74T-parameter MiniMax-M4 while reporting 3.98×/1.54× BF16 forward/backward and 4.48×/8.00× FP8 prefill/decoding TFLOP/s over MSA alongside 68.7% lower per-layer KV communication and 77.2% lower remaining inter-node traffic on 512K-token batches. In small-scale ablations under matched compute and KV cache, KV sharing degrades MMLU (48.0 to 46.8) and LM loss (+6.6 × 10^-3) at d_h = 128 but the penalty disappears at d_h = 256 (-3 × 10^-4 loss at 15K steps; MMLU 50.3 vs. 48.8), and rotary-free values yield -9 × 10^-4 LM loss vs. VO-RoPE at 300B tokens while avoiding >10^3% BF16 and >10^4% MXFP8 relative gradient errors. ([full text](https://arxiv.org/pdf/2612.07395v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Relevant to frontier pre-training and serving systems by showing how wider head dimension (d_h = 256) and rotary-free values enable lossless intra-layer KV sharing in BF16/FP8 while 2-layer lookahead and an exp-free max-max indexer move index scoring and KV loading off the critical path. Sharp boundary: Sections 3.2.3–6 and Appendices A–G (except a truncated Softmax Pool figure in Appendix F) are omitted from the visible excerpt, so MiniMax-M4 downstream quality, kernel benchmarks, MagiSparse profiles, and compressed-indexer NIAH behaviors cannot be verified beyond summary claims. ([full text](https://arxiv.org/pdf/2612.07395v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- MiniMax-M4 per-token KV-cache reduction vs. MiniMax-M3 and FP8 sparse attention TFLOP/s speedup over MSA — 4× KV cache reduction; 4.48× FP8 prefill, 8.00× FP8 decode TFLOP/s (p. 1): "Deployed in every attention layer of MiniMax-M4, MSA2 reduces the per-token, per-layer KV cache by 4× over MiniMax-M3 and achieves 4.48× and 8.00× the sparse attention TFLOP/s of MSA in FP8 prefill and decoding."
- MagiSparse KV communication volume reduction on 512K-token pre-training batches — -68.7% total KV volume/layer; -77.2% remaining inter-node traffic (p. 4): "On 512K-token pre-training batches, this design reduces total KV communication volume per layer by 68.7% and remaining inter-node traffic by a further 77.2% (Section 4.3)."
- Rotary-free value (d_v=192) vs. VO-RoPE (d_v=256) on small-scale ablation model at 300B tokens — -9 × 10^-4 LM loss (p. 9): "Despite the narrower value vector and smaller output projection, the rotary-free value achieves a slightly lower LM loss (−9 × 10−4 ) and shows no systematic degradation across general benchmarks, RULER-32K retrieval tasks, and 32K perplexity evaluations."
- Training-free 4x index-key compression on 32K holdout suite (685 prompts) — 59.9% macro avg (68.0% MK) vs. 46.4% AvgPool (17.0% MK) (p. 51): "at 4×, Multi-Key (MK) drops from 79.0% to 17.0% and the seven-task macro average drops from 62.9% to 46.4%—whereas FPS L2 K-means recovers over 80% of both losses (68.0% on MK and 59.9% macro average at 4×)."

- Boundary (search pipeline): Middle sections (Sections 3.2.3–5 and Appendices A–E) are omitted from the visible excerpt, so MiniMax-M4 end-to-end quality evaluations, kernel benchmark tables, MagiSparse scaling curves, and lookahead ablations cannot be directly inspected beyond summary claims; ablation Tables 1, 2, and 11–13 do not report multi-seed variance, and 4x compression degrades RULER-32K MK (from 89.3 to 82.3 in Table 2 for rotary-free vs. VO-RoPE, and 94.50% to 74.50% on 128K single-token-key NIAH before selective layer uncompression).

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07395v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07395
- Versioned PDF: https://arxiv.org/pdf/2612.07395v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07395 (captured bytes SHA-256 `38557cabe4d284e3aee29fb08d72009564ed395fa9ef101de9e87a1b7a49c453`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07395.html` (SHA-256 `151fd658539a4e7e2a7e666ff3912f782d814110f1ea27e5d21ebb35bc4501d1`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 167

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
