---
type: paper
provenance: external-literature
paper_id: PPR-DOI-17E4F56BED4D2D49
title: "The Calibration Forward Is Part of the Artifact: Build Nondeterminism and Calibration-Execution Sensitivity in Weight-Only LLM Quantization"
authors: ["Chunyang Zhao"]
year: 2026
doi: "10.48550/arxiv.2612.26652"
doi_type: arxiv-repository-doi
arxiv: "2612.26652v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.26652"
latest_url: "https://arxiv.org/abs/2612.26652"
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
categories: ["cs.LG", "cs.SE"]
primary_category: "cs.LG"
digest_date: 2026-12-17
digest_section: "Broader very interesting machine learning"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10"
arxiv_api_bytes_sha256: "f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253"
datacite_json_sha256: "4cc27dcac2f78528d05b133e84b96ddc5aaa520935c0a143ef609376ed51e68d"
arxiv_abs_html_sha256: "9f5b17ab179ffb0c4f5f28dc10aadc35288d4e5f37f48e15008c5a3fb8072751"
metadata_verified_on: 2026-12-17
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261217
digest_source: "[[syntheses/digest-20261217/SYN-ALL-TOPICS-ARXIV-DIGEST-20261217|December 17 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261217, metadata-only]
---

# The Calibration Forward Is Part of the Artifact: Build Nondeterminism and Calibration-Execution Sensitivity in Weight-Only LLM Quantization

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

- `Digest: December 17`; ledger line 201; section: Broader very interesting machine learning; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 17` paper/priority cell (verbatim): **The Calibration Forward Is Part of the Artifact: Build Nondeterminism and Calibration-Execution Sensitivity in Weight-Only LLM Quantization** · P1
- `Digest: December 17` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 17` finding cell (verbatim): On Llama-3.1-8B-Instruct quantized with GPTQ W4A16 under default PyTorch SDPA dispatch, heterogeneous-length calibration (2,048 samples, max 4,096 tokens) triggers cuDNN nondeterminism that alters 221 of 224 packed weight tensors across builds, causing six rebuilds to span .20–.80 on 130K single-needle retrieval (A4 .78 vs A5 .20, exact McNemar p = 4.18 × 10−7; 130K variable-tracking A4 3.56/5 exact .35 vs A5 1.15/5 exact .08, exact McNemar p = 1.4 × 10−6) while 32-document PPL varies by only 0.012 (3.527–3.539 vs BF16 3.409). Restoring bitwise determinism via cuDNN-off or flash-only SDPA does not remove execution sensitivity: on paired uniform-length calibrations (262,144 tokens, n=50), 4K outperforms 16K by 48 points under default dispatch (1.00 vs .52) but trails by 4 points under flash-only (.84 vs .88; interaction +0.52, 95% CI [0.38,0.66]), and held-out calibration streams still drive large swings (GPTQ-flash 8K worst .82 single/.86 multi). ([full text](https://arxiv.org/pdf/2612.26652v1))
- `Digest: December 17` relevance and boundary cell (verbatim): Crucial methodological warning for post-training quantization and long-context compression benchmarks: single-build evaluations under default SDPA dispatch conflate quantizer quality with frozen kernel nondeterminism, unreported calibration backends, and calibration-stream variance, while held-out PPL fails to detect severe retrieval collapse. Sharp scope boundaries apply: behavioral rebuild variance and backend reversals are established only on Llama-3.1-8B-Instruct at W4A16 on H20/PyTorch 2.14 (Qwen2.5-7B shows 191/196 tensor divergence without same-recipe behavioral rebuilds), uniform-length vs variable-length comparisons differ 4.5× in token budget, and the RRF-GPTQ hybrid lacks a fully evaluated joint build on held-out streams. ([full text](https://arxiv.org/pdf/2612.26652v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Two builds of the same variable-length GPTQ W4A16 recipe under default SDPA dispatch differ in nearly all packed tensors on Llama-3.1-8B-Instruct, driving .20–.80 single-needle retrieval variance across six rebuilds. — 221/224 packed tensors differ; 6 rebuilds span .20–.80 (A4 .78 vs A5 .20, p = 4.18 × 10−7) (p. 1): "Two builds of the same recipe differ in 221 of 224 packed tensors."
- Across the six default-SDPA rebuilds, 32-document held-out PPL moves by only 0.012 (3.527–3.539 vs BF16 3.409) while 130K single-needle retrieval spans .60. — PPL span 0.012 (3.527–3.539) vs 130K hit span .60 (p. 8): "PPL moves by 0.012 while 130K hit spans .60."
- Build divergence persists on a non-passcode 130K variable-tracking task (n=100, answer prefix; BF16 3.43/5, exact .36). — A4 3.56/5 (exact .35) vs A5 1.15/5 (exact .08), exact McNemar p = 1.4 × 10−6 (p. 8): "A4 scores 3.56/5 correct (exact .35), A5 scores 1.15/5 (exact .08)"
- Switching from default SDPA dispatch to flash-only reverses the 4K-over-16K uniform-length calibration difference on 130K single-needle (262,144 tokens, n=50). — +48 points default (1.00 vs .52) to −4 points flash-only (.84 vs .88); interaction +0.52 [0.38,0.66] (p. 9): "The paired four-cell interaction is +0.52 (paired bootstrap 95% CI [0.38,0.66], n=50)"

- Boundary (search pipeline): Full behavioral rebuild variance and backend-reversal tests are measured on only one model (Llama-3.1-8B-Instruct) at one bit-width/group setting (W4A16, g128) on one hardware/software stack (H20, torch 2.14.0+cu130, llm-compressor 0.15) with n=50 prompts per NIAH task; two of the six A1–A6 draws came from an intermediate code revision (though A3–A6 retain the .20–.78 span); and deterministic-pair identity checks across all 100 VT outputs were still running.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.26652v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.26652
- Versioned PDF: https://arxiv.org/pdf/2612.26652v1
- Official export API batch bytes: `.cache/arxiv-digest-20261217/arxiv/batch-02.xml` (SHA-256 `f081c132b51f840409287cc036a7357cb16f5c2bfcb33fc2e7a4d48dcf49d253`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.26652 (captured bytes SHA-256 `4cc27dcac2f78528d05b133e84b96ddc5aaa520935c0a143ef609376ed51e68d`)
- Live abstract page capture: `.cache/arxiv-digest-20261217/abs/2612.26652.html` (SHA-256 `9f5b17ab179ffb0c4f5f28dc10aadc35288d4e5f37f48e15008c5a3fb8072751`)
- Frozen digest artifact: `attachments/arxiv-digest-20261217/digest.md` SHA-256 `5a51b1e1f3aedb70abf5a46d61faca63ee51d57f65ce19abde667888ead1ba10`
- Digest ledger line: 201

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
