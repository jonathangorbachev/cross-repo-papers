---
type: paper
provenance: external-literature
paper_id: PPR-DOI-312D55AD67A4B96D
title: "Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids"
authors: ["Vansh Bhatia", "Mehdi Rezagholizadeh", "Aref Jafari", "Vikram Appia", "Zhenyu Gu", "Emad Barsoum"]
year: 2026
doi: "10.48550/arxiv.2612.18111"
doi_type: arxiv-repository-doi
arxiv: "2612.18111v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.18111"
latest_url: "https://arxiv.org/abs/2612.18111"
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
categories: ["cs.CL"]
primary_category: "cs.CL"
digest_date: 2026-12-14
digest_section: "Mid-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c"
arxiv_api_bytes_sha256: "1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1"
datacite_json_sha256: "2d79018d99ae52dff0a434a250b7e1688a8d535c5d8820b6eee2b144ca945169"
arxiv_abs_html_sha256: "e884a33e09551341b83732762665911ca35db706d68adff2036793dd2c32f412"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids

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

- `Digest: December 14`; ledger line 111; section: Mid-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Gordian: Cutting the Knot to Upcycle Transformers into Position-Free Long-Context Hybrids** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): When upcycling Llama-3.2-3B into a 7 MLA + 21 GDN hybrid via CARVE placement and early random RoPE removal over 10.2B tokens at 8k, applying a training-free early-GDN memory floor and per-token attention temperature prevents post-window collapse (16.1, 15.0, 13.0, and 12.3 RULER at 32k, 64k, 128k, and 256k unfixed) and reports 60.9, 58.9, 54.6, and 51.8 RULER versus 56.6, 48.4, 33.6, and 17.2 for the RoPE + YaRN twin. Across eight 64k-distilled hybrids from four base models (Llama and Qwen, 1B to 8B), NoLo-NoPE stays within 3 points of its RoPE twin inside the trained window in 22 of 24 cells and matches or beats it at 256k (by 4.5 to 28 RULER points on seven hybrids against YaRN), while decoding 3.0× faster than the dense base at 256k with 2.7–3.6% of its KV cache; in 3B 21 KDA + 7 MLA pretraining over 104.5B FineWeb-Edu tokens, NoPE leads its RoPE twin by 6.0 to 11.0 RULER points at the trained length and, paired with attention temperature and decay stretch, beats RoPE + YaRN across all 14 2× and 4× settings by 12.9 points on average. ([full text](https://arxiv.org/pdf/2612.18111v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Establishes a mechanistic diagnosis and training-free fix for position-free hybrid upcycling, showing that post-window collapse originates in early linear-attention layers retaining out-of-distribution history rather than in attention itself, and that both upcycled GDN and pretrained KDA hybrids fail past their trained length without length-specific decay interventions. Sharp boundaries remain: upcycled hybrids still trail dense bases by 9 to 17 RULER points on Llama-3.2-3B-Instruct and GSM8K drops by 0.3 to 5.7 points in every NoPE pair, NoPE fails to lead on 8B 50% attention, Qwen3.5-4B, and Mamba-2 or Lightning hybrids up to 32k, the 64-dim unrotated decoupled key retains 20 to 33% of the attention cache, and the discrepancy with Kimi Linear's unfixed 1.4T-token extrapolation remains unresolved. ([full text](https://arxiv.org/pdf/2612.18111v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- The training-free memory floor accounts for most of the 8k-trained NoPE hybrid's extrapolation recovery at 32k and 64k — 16.7 -> 51.4 (32k); 12.3 -> 45.1 (64k) on 25%-budget 8k Llama-3.2-3B (p. 5): "The floor does most of the work: it raises the 25% random arm from 16.7 and 12.3 to 51.4 and 45.1 at 32k and 64k, while every unfixed NoPE arm stays at 9 to 17 points."
- Combined floor and attention temperature enable an 8k-trained NoPE hybrid to beat its RoPE + YaRN twin out to 256k (32x trained length) — +4.3 (32k), +10.5 (64k), +21.0 (128k), +34.6 (256k) RULER points (p. 5): "the full-budget NoPE hybrid leads by 4.3 and 10.5 points at 32k and 64k (60.9 and 58.9 against 56.6 and 48.4), by 21.0 at 128k, 16× its trained length (54.6 against 33.6), and by 34.6 at 256k, 32× (51.8 against 17.2);"
- NoLo hybrids deliver up to 3.0x decoding speedup over dense base models at 256k with under 4% KV cache — 3.0x decode speedup, 2.2-2.8x prefill speedup, 2.7-3.6% KV cache at 256k (p. 9): "NoLo decodes 2.1–2.5× faster than its dense base at 32k and 3.0× at 256k, prefills 256k tokens 2.2–2.8× faster, and keeps 2.7–3.6% of the KV cache (Table 4, App. A)."
- Attention temperature plus decay stretch restores extrapolation in 3B KDA hybrids pretrained from scratch and beats RoPE + YaRN across all 14 settings — +16.0 avg lift; +12.9 avg over RoPE + YaRN across 14 2x/4xT settings (p. 9): "The temperature plus a decay stretch on the long-memory channels lifts native NoPE by 16.0 points on average at 2× and 4×T and beats RoPE + YaRN in all 14 settings, by 12.9 points on average (Table 23)."

- Boundary (search pipeline): Models are trained as single runs per configuration without multi-seed replication (statistical uncertainty is reported only over evaluation prompts). Early-GDN memory floor hyperparameter r_min = 4 was selected on essay perplexity (the same domain as RULER's haystack) and checked on six PG19 books, while the pretrained 3B RoPE twin diverged in stage 1 and required half LR plus QK-norm and MuonClip stabilization not applied to the NoPE model. HELMET NarrativeQA omits the standard GPT-4o judge (using ROUGE-L F1), Qwen HELMET runs disable the chat template, and Llama HELMET comparisons against HyLo include an extra 1B key-value stage that HyLo lacks.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.18111v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.18111
- Versioned PDF: https://arxiv.org/pdf/2612.18111v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.18111 (captured bytes SHA-256 `2d79018d99ae52dff0a434a250b7e1688a8d535c5d8820b6eee2b144ca945169`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.18111.html` (SHA-256 `e884a33e09551341b83732762665911ca35db706d68adff2036793dd2c32f412`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 111

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
