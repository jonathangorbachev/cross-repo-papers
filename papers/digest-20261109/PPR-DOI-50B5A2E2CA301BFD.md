---
type: paper
provenance: external-literature
paper_id: PPR-DOI-50B5A2E2CA301BFD
title: "Cross-Layer TopK: Dynamically Allocating Sparsity Across Layers in Transcoders"
authors: ["Anyuan Zhuo", "Shaohua Zhang", "Tianle Li", "Yuan Lin", "Diandian Gu", "Jun Wang", "Pinyan Lu"]
year: 2026
doi: "10.48550/arxiv.2611.09233"
doi_type: arxiv-repository-doi
arxiv: "2611.09233v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09233"
latest_url: "https://arxiv.org/abs/2611.09233"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "413aa87004f942e3c879971387229a8260cccff32166c626a243be8c9b7021c9"
arxiv_abs_html_sha256: "6648f0b31905ed5ba1d8675bcb70248cd79c4ad4d4b69fcc7aba7d00d20d2c79"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Cross-Layer TopK: Dynamically Allocating Sparsity Across Layers in Transcoders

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

- `Digest: November 9`; ledger line 354; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Cross-Layer TopK: Dynamically Allocating Sparsity Across Layers in Transcoders** · P2
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): On Qwen3-8B-Base with m = 32,768 and K = 360 latents per token, Cross-Layer TopK reaches 27.07% FVU against 27.64% for Per-Layer TopK and 32.17% for JumpReLU at 452 latents, and 41.2% of JumpReLU latents are dead versus 3.2% here. Circuit replacement rises to 0.617 versus 0.577 at the same 360-latent budget, and sparse decoding cuts step time from 1.025 s to 0.355 s (2.9x) on 128 GPUs. ([full text](https://arxiv.org/pdf/2611.09233v1))
- `Digest: November 9` relevance and boundary cell (verbatim): These are reconstruction and circuit-routing scores for one model and one 3.2B-token training run per architecture, not evidence that a circuit claim survives intervention or changes a downstream decision. It gives the 9D interpretability program a cheaper dictionary instrument to reuse, not a measurement that predicts learning. ([full text](https://arxiv.org/pdf/2611.09233v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Cross-Layer TopK attains the lowest validation FVU of the four CLT architectures at m = 32,768. — 27.07% FVU at L0 = 360, versus 27.64% for Per-Layer TopK at the same 360, 29.04% for Cross-Layer BatchTopK at inference and 32.17% for JumpReLU at L0 = 452, all rows on the validation set (Table 1). (p. 6): "Cross-Layer TopK attains the lowest FVU of the four architectures.
Relative to Per-Layer TopK, which differs only in selecting latents within each layer rather than across layers,
it lowers FVU from 27.64% to 27.07%."
- The TopK variants leave far fewer dead latents than JumpReLU. — 41.2% dead for JumpReLU versus 3.0% Per-Layer TopK, 3.2% Cross-Layer TopK and 3.0% Cross-Layer BatchTopK; a latent counts as dead if it did not fire in the last 250 optimizer steps (about 8.2M tokens). (p. 6): "The three TopK architectures leave 3.0–3.2% of latents dead, whereas
JumpReLU leaves 41.2%, so its sparsity budget is concentrated on a much smaller part of the dictionary."
- The budget is reallocated toward the hardest intermediate layers. — 12-14 latents in most of layers 10-22, peaking at 14.36 in layer 16, down to 0.90 in layer 36; across layers 5-27 the per-layer allocation correlates with the Per-Layer TopK FVU at r = 0.85. (p. 7): "Cross-Layer TopK allocates 12–14 latents to most of layers 10–22, peaking at 14.36 in layer 16, and progressively
withdraws from the last layers, down to 0.90 in layer 36."
- Circuit replacement and completeness are higher at the same 360-latent budget. — Replacement 0.617 versus 0.577 Per-Layer TopK, 0.578 Cross-Layer BatchTopK and 0.589 JumpReLU; completeness 0.902 versus 0.894, 0.889 and 0.897, averaged over the same 100 held-out prompts (Table 2). (p. 8): "At the same budget of 360 latents per token, it exceeds
Per-Layer TopK by 0.04 on replacement score and 0.008 on completeness score."
- Sparse decoding with the fixed K gives a 2.9x step-time speedup. — 0.355 s per step (0.281 s compute, 0.074 s communication) versus a 1.025 s latent-sharded baseline (0.800/0.224) on 128 GPUs at B = 8192 and k = 10, with compute time cut 65% and communication time 67%. (p. 9): "the sparsity-aware kernels reduce it further, and embedding_bag
is fastest, cutting compute time by 65% and communication time by 67% for a 2.9× speedup per training step."
- FVU follows power laws in latent size and per-layer budget. — FVU proportional to m^-0.16 over m from 2^13 to 2^15 at k = 10, and to k^-0.13 over k from 5 to 20 at m = 2^15; doubling either lowers FVU by about 11% and 9%, each point a separately trained model (Figure 4). (p. 9): "In both cases the
overall FVU follows a power law, FVU ∝ m−0.16 and FVU ∝ k −0.13 , so doubling the latent size or the budget
lowers FVU by about 11% and 9% respectively."

- Boundary (search pipeline): Does not establish that lower FVU or higher replacement and completeness scores yield more faithful or causally valid circuits, because both scores measure how much influence is routed through features rather than through error nodes. It also does not show that the learned per-layer allocation transfers beyond Qwen3-8B-Base or beyond 3.2B training tokens.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09233v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09233
- Versioned PDF: https://arxiv.org/pdf/2611.09233v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09233 (captured bytes SHA-256 `413aa87004f942e3c879971387229a8260cccff32166c626a243be8c9b7021c9`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 354

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

