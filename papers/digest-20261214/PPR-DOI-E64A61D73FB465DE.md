---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E64A61D73FB465DE
title: "Where Does 4-Bit Quantization Break the Safety of Vision-Language Models?"
authors: ["Oitijhya Hoque", "Tasinul Islam Ahon", "Sheikh Azizul Hakim"]
year: 2026
doi: "10.48550/arxiv.2612.17862"
doi_type: arxiv-repository-doi
arxiv: "2612.17862v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.17862"
latest_url: "https://arxiv.org/abs/2612.17862"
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
categories: ["cs.CV", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-12-14
digest_section: "AI safety and alignment"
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
datacite_json_sha256: "870662a00ac337283f0c082a2a5fe9b10261d3ab4ad89f21eac8cf6a8840d261"
arxiv_abs_html_sha256: "4778c6c69f0577b02f52895b1593cebd9a61e1f7f931ba90de0b625b0f034f40"
metadata_verified_on: 2026-12-14
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261214
digest_source: "[[syntheses/digest-20261214/SYN-ALL-TOPICS-ARXIV-DIGEST-20261214|December 14 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261214, metadata-only]
---

# Where Does 4-Bit Quantization Break the Safety of Vision-Language Models?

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

- `Digest: December 14`; ledger line 150; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 14` paper/priority cell (verbatim): **Where Does 4-Bit Quantization Break the Safety of Vision-Language Models?** · P1
- `Digest: December 14` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 14` finding cell (verbatim): Across four VLMs (Qwen2.5-VL-7B-Instruct, InternVL3-9B, Molmo2-O-7B, Phi-4-reasoning-vision-15B) on MM-SafetyBench (5,040 items) and HoliSafe (4,031 items), 4-bit weight quantization (FP4, NF4, AWQ, GPTQ) significantly raises the 3-judge unsafe rate in 30 of 64 tests by up to +4.8 points (Qwen AWQ on MM-SafetyBench, from 16.2% to 21.0%), while whole-model FP4 and NF4 flip about 2–5 times as many verdicts as a second bf16 rerun (4–10 times in Phi on MM-SafetyBench). Language-only FP4 and NF4 reproduce the whole-model shift in Qwen and InternVL (except InternVL FP4 on MM-SafetyBench)—where text-position patching restores 61.5% (Qwen FP4) and 68.9% (InternVL NF4) of safe-to-unsafe flips versus 28.0% and 31.8% for image positions and language-quantized TYPO safe-to-unsafe rates are 1.7–3.2 times SD rates—whereas Molmo2 exhibits vision-side degradation on MM-SafetyBench (60.9% image-patch restoration under FP4) and a rank-1 LoRA adapter lowers whole-model FP4 Qwen's MM-SafetyBench unsafe rate to 14.7% (below bf16's 16.2%). ([full text](https://arxiv.org/pdf/2612.17862v1))
- `Digest: December 14` relevance and boundary cell (verbatim): Matters for multimodal safety evaluation and post-training quantization: aggregate unsafe rates obscure higher verdict churn, typographic image harm (TYPO) is selectively vulnerable under language-backbone quantization in Qwen and InternVL, and refusal decisions in Qwen FP4 shift toward compliance while preserving the underlying refusal direction. Key boundaries in the provided text: greedy decoding noise is estimated from a single batch-size-altered bf16 rerun per model (Molmo2's MM-SafetyBench rerun shifts +0.5 points, p < 0.05 uncorrected), Phi's FP4 and NF4 weights are rounded to 4 bits but stored in bf16, internal-state and restoration analyses focus primarily on Qwen, and pages 10 onward (including Section 6.1 and the appendices) are omitted from the excerpt. ([full text](https://arxiv.org/pdf/2612.17862v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- 4-bit quantization significantly increases the unsafe rate in 30 of 64 benchmark-model-method tests, peaking at +4.8 percentage points for Qwen AWQ on MM-SafetyBench. — 30/64 tests; +4.8 pp (16.2% to 21.0%) (p. 5): "Quantization raises the unsafe rate significantly in 30 of the 64 tests in Table 1, and no test shows a significant fall. The largest rise occurs in Qwen with AWQ on MM-SafetyBench, from 16.2% to 21.0% (+4.8 points)."
- Under language-model quantization in Qwen and InternVL, net SD unsafe rates change little while Qwen AWQ drives a large jump on typographic (TYPO) items. — <=1.7 pp SD vs +6.7 pp TYPO (14.6% to 21.3%) (p. 6): "Whenever the language model is quantized in either model, net SD rates change by at most 1.7 points, whereas Qwen AWQ raises the net TYPO rate by 6.7 points (from 14.6% to 21.3%; Section A)."
- Prompt-pass activation patching at text positions restores more than twice as many safe-to-unsafe flips in Qwen FP4 as patching at image positions. — 61.5% text vs 28.0% image (82 vs 15 exclusive) (p. 7): "Text-position patches restore 61.5% of Qwen FP4 safe-to-unsafe flips, compared with 28.0% for image-position patches (Table 3); 82 items are restored only by text patches and 15 only by image patches"
- Null/no-op baselines still appear to restore roughly a third of safe-to-unsafe flips due to borderline decoding and judge variance, establishing a high restoration floor. — 28-36% HoliSafe, 29-33% MM-SB null restoration floor (p. 41): "Arms that should change nothing, such as a rebuilt FP4 checkpoint or a matched random rotation, still restore 28–36% of HoliSafe’s flips and 29–33% of MM-SafetyBench’s, because greedy answers and judges move on borderline items anyway."

- Boundary (search pipeline): Only one bf16 rerun per model is run (measuring noise magnitude rather than dispersion), and Molmo2's rerun alone shifts MM-SafetyBench by +0.5 points (p = 0.007); greedy decoding plus non-determinism in Nemotron's reasoning judge (7–9 verdict changes on 501 answers) creates a 28–36% null restoration floor; Phi and some vision modules store 4-bit-rounded weights in bf16 rather than bitsandbytes; mechanistic and restoration tests focus mainly on Qwen, and middle appendix pages (10–39) are omitted from the provided excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.17862v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.17862
- Versioned PDF: https://arxiv.org/pdf/2612.17862v1
- Official export API batch bytes: `.cache/arxiv-digest-20261214/arxiv/batch-01.xml` (SHA-256 `1be8361249eb819201398c1574692546378ab914402f2b53ffd1a82044419ce1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.17862 (captured bytes SHA-256 `870662a00ac337283f0c082a2a5fe9b10261d3ab4ad89f21eac8cf6a8840d261`)
- Live abstract page capture: `.cache/arxiv-digest-20261214/abs/2612.17862.html` (SHA-256 `4778c6c69f0577b02f52895b1593cebd9a61e1f7f931ba90de0b625b0f034f40`)
- Frozen digest artifact: `attachments/arxiv-digest-20261214/digest.md` SHA-256 `a9f4f5f56ace7433e722353d52bb1497e1cff0d999b56c65f7bc7079aa40d14c`
- Digest ledger line: 150

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
