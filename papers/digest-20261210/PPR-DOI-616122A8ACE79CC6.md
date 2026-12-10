---
type: paper
provenance: external-literature
paper_id: PPR-DOI-616122A8ACE79CC6
title: "When Gates Block Context: Faint Visual Inputs in Multimodal Models"
authors: ["Boyuan Sun", "Xin Liu", "Bo-Wen Yin", "Modi Jin", "Derek Li", "Bryan Dai", "Chi Liu"]
year: 2026
doi: "10.48550/arxiv.2612.15170"
doi_type: arxiv-repository-doi
arxiv: "2612.15170v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.15170"
latest_url: "https://arxiv.org/abs/2612.15170"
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
categories: ["cs.AI", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-10
digest_section: "Model dynamics and physics"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f"
arxiv_api_bytes_sha256: "73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e"
datacite_json_sha256: "e8ac14884596c70d21fd63562b515382d27b38235aa454b26b5eb4888c62ee55"
arxiv_abs_html_sha256: "818e807a0cc37af0691af34e3d8a8d3bb9ab091f9b264ea6049eac37e5a844ff"
metadata_verified_on: 2026-12-10
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261210
digest_source: "[[syntheses/digest-20261210/SYN-ALL-TOPICS-ARXIV-DIGEST-20261210|December 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261210, metadata-only]
---

# When Gates Block Context: Faint Visual Inputs in Multimodal Models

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

- `Digest: December 10`; ledger line 203; section: Model dynamics and physics; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 10` paper/priority cell (verbatim): **When Gates Block Context: Faint Visual Inputs in Multimodal Models** · P2
- `Digest: December 10` status/evidence cell (verbatim): New; v1; targeted full text; Thu listing
- `Digest: December 10` finding cell (verbatim): Across 13 released multimodal checkpoints (11 with full depth trajectories on four probes), shrinking one visual input to 1e-30 amplifies its answer-loss gradient by up to 23 orders of magnitude (4.45×10^23 in Bolt-74B, 7.12×10^14 in Qwen3.8-27B) and stalls the residual for 2 to 7 blocks until the first attention layer in all four zero-closing SiLU or linear-gated decoders, whereas all seven sigmoid-gated or attention checkpoints recover at block 0—including within-family Flash-Next versus Qwen3.8-27B, which both place attention at block 3. In a six-model factorial at 1e-30, restoring the forward gate preactivation reduces gradient L∞ by medians of 20.39, 12.05, and 9.76 orders of magnitude (and changes answer CE by -0.027, -0.120, and -0.108 nats) across Bolt-74B, Qwen3.8-27B, and Qwen3.5-4B versus 4.60, 2.98, and 2.84 for cutting its local derivative, while in a Nemotron-H-8B adapter cohort, altering the block-readout Jacobian changes the trainable projector gradient by 1.0 to 3.9 times its norm at blocks 11 and 20. ([full text](https://arxiv.org/pdf/2612.15170v1))
- `Digest: December 10` relevance and boundary cell (verbatim): Establishes a mechanistic architectural lever for hybrid gated multimodal decoders—replacing zero-closing SiLU or linear readout gates with a half-open sigmoid gate prevents context starvation and up to twenty orders of magnitude of gradient amplification without extra FLOPs—and shows how one faint visual token can redirect a shared projector update under global clipping. Sharp boundary: the gradient spike is measured under artificial single-token rescaling on frozen weights across only four probes per model, whereas across 128 natural images in 11 checkpoints zero visual tokens fall at or below the normalization floor (minimum visual q = 1.4 in GLM-Flash and 3.7 in LFM3-VL-2B), and the Nemotron-H-8B adapter check tests single-step Jacobian swaps rather than full training dynamics. ([full text](https://arxiv.org/pdf/2612.15170v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Within the same model family, both Flash-Next and Qwen3.8-27B place their first attention layer at block 3, yet only the SiLU-gated model stalls, and restoring the forward gate value removes far more amplification than cutting its derivative. — Only SiLU-gated Qwen3.8-27B stalls; restoring forward gate removes up to 20 orders of magnitude (p. 2): "Flash-Next and Qwen3.8-27B show this within one family, since both place their first attention at block 3 and only the SiLU-gated model stalls. Restoring the forward gate value removes up to twenty orders of magnitude"
- Across all four zero-closing gated checkpoints, residual recovery aligns identically across probes with the model's first attention block (block 3 for Qwen GDN models and block 7 for Bolt-74B). — Block 3 (Qwen3.8-27B, Qwen3.5-4B) and block 7 (Bolt-74B) (p. 3): "The recovery block is identical across the four examples of each model and coincides with its first attention block, block 3 for both Qwen models and block 7 for Bolt, whose earlier blocks are four Mamba [19] and three MoE [81] layers."
- Restoring the forward gate preactivation moves residual recovery from block 3 to block 0 in all eight Qwen GDN examples, while dense-scan coordinates remain finite across all 1144 records except 40 FP32 norm-reduction overflows in Bolt-74B. — 1144 finite coordinates; 40 FP32 norm overflows in Bolt-74B (36 deduplicated) (p. 6): "All 1144 dense-scan gradient coordinates are finite. Bolt nevertheless records 40 FP32 norm reductions that overflow (Figure 5(c,d)), 36 after removing duplicate zero inputs, while the other ten complete models have none."
- Restoring the forward gate preactivation (R/K) lowers answer cross-entropy in all four Qwen3.8-27B probes and three of four probes in Qwen3.5-4B, Bolt-74B, and LFM3-VL-2B. — Up to 20 orders vs. at most 5 orders of magnitude reduction (p. 1): "Restoring the forward gate value removes up to twenty orders of magnitude of the amplification, against at most five for cutting its derivative."

- Boundary (search pipeline): Across 128 natural images in the 11 complete checkpoints, zero visual tokens fall at or below the normalization floor (q <= 1 is 0 across all visual roles; minimum visual q is 1.4 in GLM-Flash and 3.7 in LFM3-VL-2B), so the 1e-30 regime is an artificial stress test; probes are only four single-image examples per checkpoint, and the Nemotron-H-8B adapter experiment measures single-step gradient/NLL shifts on four anchors rather than multi-step training collapse.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.15170v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.15170
- Versioned PDF: https://arxiv.org/pdf/2612.15170v1
- Official export API batch bytes: `.cache/arxiv-digest-20261210/arxiv/batch-03.xml` (SHA-256 `73b5cd0290e95381c2467b03c20fb0d6ede3e48d3b4ab41d28234ea8aafe0e7e`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.15170 (captured bytes SHA-256 `e8ac14884596c70d21fd63562b515382d27b38235aa454b26b5eb4888c62ee55`)
- Live abstract page capture: `.cache/arxiv-digest-20261210/abs/2612.15170.html` (SHA-256 `818e807a0cc37af0691af34e3d8a8d3bb9ab091f9b264ea6049eac37e5a844ff`)
- Frozen digest artifact: `attachments/arxiv-digest-20261210/digest.md` SHA-256 `c1b7f64dc7cdcec1ded9a97b8a6a5ca2f7fa8fd6fc2dc5d024ddb8d4d899241f`
- Digest ledger line: 203

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
