---
type: paper
provenance: external-literature
paper_id: PPR-DOI-1804F8ECFD9A69C6
title: "Discrete Weight Updates for Extreme Low-Bit Training without Master Weights"
authors: ["Seung-gyeom Kim", "Sukmin Yun"]
year: 2026
doi: "10.48550/arxiv.2612.18371"
doi_type: arxiv-repository-doi
arxiv: "2612.18371v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18371"
latest_url: "https://arxiv.org/abs/2612.18371"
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
digest_date: 2026-12-14
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab"
datacite_json_sha256: "02cd6a7eb0257c7642635d72bb508ebc07b8ae6ac3efdb278588322f78e055f5"
arxiv_abs_html_sha256: "e29f292f23b5289127948b48b99a4fb2f009dc69fcfaaa5596e9e81a00e397c3"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Discrete Weight Updates for Extreme Low-Bit Training without Master Weights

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

- `Digest: December 14`; ledger line 103; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Discrete Weight Updates for Extreme Low-Bit Training without Master Weights** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): In one-epoch ternary fine-tuning on Commonsense170K across Qwen3-8B, 14B, 32B, and 30B-A3B on four H200 GPUs, DUET without full-precision master weights and with compressed optimizer states reports 86.56% average zero-shot accuracy versus 85.53% for FP32-state ECO and 86.24% for STE, while fitting Qwen3-235B-A22B at 102.9 GiB per GPU (90.15% vs. 89.87% for compressed ECO) compared with estimated 908 GiB and 703 GiB OOM requirements for FP32-state STE and ECO. In 10B-token ternary QAT of Llama-3.2-1B on Ultra-FineWeb, DUET maintains 52.0% five-task average accuracy under optimizer-state compression (versus 52.7% for STE with master weights), whereas compressed ECO drops 7.1 pp from 49.7% to 42.6%. ([full text](https://arxiv.org/pdf/2612.18371v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Establishes that magnitude-budgeted TopK discrete updates with transition-triggered momentum resets eliminate full-precision master weights while surviving 8-bit/factored optimizer-state compression, enabling 235B-scale ternary fine-tuning on four H200 GPUs where FP32-state baselines OOM. However, Tables 1–3 report no seed counts or confidence intervals (Appendix A.3 is omitted), fine-tuning covers only one epoch at sequence length 256 with frozen embeddings and output heads from CAT-Q checkpoints, QAT is tested solely on Llama-3.2-1B over five commonsense tasks, and the 235B STE/ECO OOM numbers are estimates while the loss comparison assumes an isotropic Hessian. ([full text](https://arxiv.org/pdf/2612.18371v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- DUET with compressed optimizer states outperforms FP32-state ECO and matches/exceeds STE across Qwen3-8B to 30B-A3B fine-tuning on Commonsense170K — 86.56% vs. 85.53% ECO (+1.03 pp); 86.24% STE (p. 9): "As summarized in Table 1, DUET significantly outperforms ECO, a baseline without full-precision master weights, improving average accuracy by 1.03 pp (86.56% vs. 85.53%)."
- DUET reduces peak memory per GPU by 8.8x relative to STE on Qwen3-235B-A22B, fitting on four H200 GPUs — 102.9 GiB/GPU vs. ~908 GiB STE (8.8x) and ~703 GiB ECO (6.8x) (p. 9): "Specifically, DUET uses 102.9 GiB of peak memory per GPU, while STE and ECO with FP32 optimizer states are estimated to require 908 and 703 GiB per GPU, respectively."
- DUET preserves accuracy under optimizer-state compression during 10B-token Llama-3.2-1B ternary QAT where ECO degrades sharply — 52.0% DUET vs. 42.6% compressed ECO (-7.1 pp from 49.7%) (p. 10): "Notably, DUET maintains an average accuracy of 52.0% after optimizer-state compression, whereas ECO’s accuracy drops by 7.1 pp (49.7% → 42.6%), narrowing its advantage over DQT to 1.3 pp."
- Direct gradient accumulation and optimizer-state compression cut optimizer and gradient memory on Qwen3-32B — Optimizer 58.6 -> 8.0 GiB/GPU; gradient 29.3 -> 0.0 GiB/GPU (p. 22): "On Qwen3-32B, optimizer-state memory decreases from 58.6 to 8.0 GiB per GPU, while direct gradient accumulation removes a separate 29.3 GiB gradient buffer."

- Boundary (search pipeline): No multi-seed runs or error bars are reported across fine-tuning, QAT, or memory/timing tables. Fine-tuning uses only one epoch at sequence length 256 with frozen embeddings and output heads starting from CAT-Q PTQ checkpoints, and QAT is evaluated on a single 1B model over five commonsense tasks without downstream generative, coding, or long-context benchmarks. At 235B, FP32 STE and ECO baselines are OOM estimates rather than measured runs, compressed ECO is not evaluated in Table 1 for 8B-32B models, and DUET incurs 1 to 6 min extra wall-clock time over STE on models that fit in memory. Additionally, pages 11-21 containing the 30M-200M and 1B pretraining tables and component ablations are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18371v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18371
- Versioned PDF: https://arxiv.org/pdf/2612.18371v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-02.xml` (SHA-256 `28675da6750a81a9dae1d8419d3c6b77b9eda82fed569543822b02f43f1de2ab`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18371 (captured bytes SHA-256 `02cd6a7eb0257c7642635d72bb508ebc07b8ae6ac3efdb278588322f78e055f5`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18371.html` (SHA-256 `e29f292f23b5289127948b48b99a4fb2f009dc69fcfaaa5596e9e81a00e397c3`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 103

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
