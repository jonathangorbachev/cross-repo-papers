---
type: paper
provenance: external-literature
paper_id: PPR-DOI-7C9B8F3F8D7B4AB3
title: "How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination"
authors: ["Beatriz Almeida Felicio"]
year: 2026
doi: "10.48550/arxiv.2612.11997"
doi_type: arxiv-repository-doi
arxiv: "2612.11997v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11997"
latest_url: "https://arxiv.org/abs/2612.11997"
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
categories: ["cs.CL", "cs.AI", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-12-09
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e"
arxiv_api_bytes_sha256: "58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a"
datacite_json_sha256: "94203fb3e4c467db0b81636284bf4199b64f407dd34d924c5607696d11fa15ac"
arxiv_abs_html_sha256: "cb9b766c972b36e6da19c129b03a9a9376c4f933c91a7ae490aac245e6bb652f"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261209
digest_source: "[[syntheses/digest-20261209/SYN-ALL-TOPICS-ARXIV-DIGEST-20261209|December 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261209, metadata-only]
---

# How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination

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

- `Digest: December 9`; ledger line 249; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **How Compression Breaks Long Chain-of-Thought: Collapse, Dilation and Non-Termination** · P1
- `Digest: December 9` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: December 9` finding cell (verbatim): Across 84 compressed variant–task combinations of six reasoning models from three families on five benchmarks at a 16k-token budget, severe compression (3-bit weights or 50% sparsity) raises non-termination in 48 of 49 combinations (Holm-corrected), splitting into token-periodic loops under RTN-W3 and pruning (16 of 1,508 resolve by 32k tokens) versus non-looping long traces under GPTQ-W3 (44% end by 32k on Qwen3-4B MATH). Forcing an answer at 16k recovers a median of 20% of the accuracy loss across 12 severe combinations (range 1% to 43%), Qwen3-4B loops from unselected non-repeating dense prefixes at +0.22 under RTN-W3 and +0.11 under SparseGPT-50% (vs. 0 for dense) without increasing repetition self-reinforcement, and causal loop detection causes no significant accuracy loss across 67 combinations while saving 29–64% of tokens on loop-dominated compressors. ([full text](https://arxiv.org/pdf/2612.11997v1))
- `Digest: December 9` relevance and boundary cell (verbatim): Informs compressed reasoning deployment and evaluation by showing single-budget accuracy hides non-termination driven by premature loop entry, and that calibrated 4-bit larger models use 21–38% less weight memory and lose at most 0.015 accuracy against smaller dense Qwen3 models while 3-bit grid variants lose accuracy and spend 9–174% more tokens. Boundary: non-Qwen3 families are tested only on MATH-500 (GPQA and BBH under compression only on Qwen3-4B), the excess non-termination contrast over smaller dense models fails for DeepSeek-R1-Distill-Qwen-1.5B (43% vs. 41% for R1-Llama-8B GPTQ-W3), and loop detection is evaluated offline on recorded 4-sample traces without multiple-comparison correction on per-variant CIs. ([full text](https://arxiv.org/pdf/2612.11997v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Severe compression increases non-termination across 48 of 49 severe combinations after Holm correction. — 48 of 49 severe (and 8 of 35 mild) combinations (p. 4): "Over all 84 combinations, the rise survives Holm’s correction in 48 of 49 severe and 8 of 35 mild ones, and its size follows the observed accuracy loss (Spearman 0.92), so the result does not rest on our a priori severity label."
- Extending the budget from 16k to 32k tokens almost never resolves token-periodic loops. — 16 of 1,508 loops resolve (1%) (p. 4): "Loops almost never resolve (16 of 1,508), and dense models’ non-termination falls to at most 1.1%."
- Forcing an answer at 16k tokens recovers only a minor share of severe-compression accuracy loss on Qwen3-4B MATH. — 15–22% recovered on Qwen3-4B (median 20% across 12 combinations) (p. 6): "Under severe compression, forcing at 16k recovers only 15–22% of the loss on Qwen3-4B: RTN-W3 improves from 0.181 to 0.292, Wanda-50% from 0.427 to 0.541 and GPTQ-W3 from 0.575 to 0.632, against 0.934 for the dense model."
- Calibrated 4-bit quantization of a larger Qwen3 model uses less weight memory and stays close to a smaller dense model. — 21–38% less memory, <= 0.015 accuracy loss (p. 5): "calibrated 4-bit quantization of the next larger model uses 21–38% less memory and loses at most 0.015 (Qwen3-4B AWQ-W4 at 2.7 GB: 0.929, against 0.892 for Qwen3-1.7B at 3.4 GB)"

- Boundary (search pipeline): Causal loop detection is simulated offline on recorded single-run traces (4 samples/problem) with one untuned cadence rather than live serving, weight memory excludes KV-cache footprint (which degrades severe compressors under uncalibrated FP8), and GPTQ-W3's failure to conclude without looping remains descriptive rather than mechanistically explained.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11997v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11997
- Versioned PDF: https://arxiv.org/pdf/2612.11997v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261209/arxiv/batch-01.xml` (SHA-256 `58abd8041fd375941b9030999fa87603a8fc4dfd94ee764bd46f294d42b3ed1a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11997 (captured bytes SHA-256 `94203fb3e4c467db0b81636284bf4199b64f407dd34d924c5607696d11fa15ac`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261209/abs/2612.11997.html` (SHA-256 `cb9b766c972b36e6da19c129b03a9a9376c4f933c91a7ae490aac245e6bb652f`)
- Frozen digest artifact: `attachments/arxiv-digest-20261209/digest.md` SHA-256 `d8110ec71123e8923b7f097d26c147405834c09421b766d6ab6ee9f805857e1e`
- Digest ledger line: 249

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
