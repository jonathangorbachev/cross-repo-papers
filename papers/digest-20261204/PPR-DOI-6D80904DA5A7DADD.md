---
type: paper
provenance: external-literature
paper_id: PPR-DOI-6D80904DA5A7DADD
title: "Not Every Token Deserves Softmax"
authors: ["Aviv Bick", "Arshia Afzal", "Roger Waleffe", "Aakash Lahoti", "Mostofa Patwary", "Mohammad Shoeybi", "Bryan Catanzaro", "Eric P. Xing", "Albert Gu"]
year: 2026
doi: "10.48550/arxiv.2612.06276"
doi_type: arxiv-repository-doi
arxiv: "2612.06276v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.06276"
latest_url: "https://arxiv.org/abs/2612.06276"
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
digest_date: 2026-12-04
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4"
datacite_json_sha256: "7330401f89f6478e531c2b8b796b276bfeda0f06111da5924251a2e0362cba15"
arxiv_abs_html_sha256: "533dfad477ab9fadd0603e6ad202cf14c679bb6a9d8246c8daa42349be9873cf"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# Not Every Token Deserves Softmax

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

- `Digest: December 4`; ledger line 172; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **Not Every Token Deserves Softmax** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: December 4` finding cell (verbatim): Across 400M–2B parameter autoregressive models, Attention Routing Kernels (Ark) reports competitive language modeling and recall against Transformers and GLA/GDN hybrids while storing about 90% and 25–53% less memory, respectively, by routing each token per layer and KV group between a KV cache and a fixed-size recurrent state under a shared temporal decay (default target 0.9 linear fraction). At 64K context, the paper reports its 2B model decodes 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4, while moving only answer tokens to the recurrent state cuts the 400M model's mean recall accuracy about sixfold and the router outperforms content-agnostic allocations given up to 4.6× more KV memory. ([full text](https://arxiv.org/pdf/2612.06276v1))
- `Digest: December 4` relevance and boundary cell (verbatim): Directly relevant to efficient pre-training architecture design and long-context inference: replaces fixed per-layer hybrid ratios with homogeneous per-token, per-KV-group kernel routing using exact packed-softmax and log-space chunkwise linear Triton kernels trained with \|Q\| = 10 sampled queries. Sharp boundary: the budget loss is a soft training-time penalty without a hard inference cache cap, causal routing decides before future queries arrive and substitutes scalar temporal decay for RoPE, and empirical sections (§5–§8) are omitted from this excerpt so full benchmark tables, seed counts, and experimental controls are unverified beyond summary figures. ([full text](https://arxiv.org/pdf/2612.06276v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Competitive accuracy with substantial memory reduction vs. Transformers and hybrids across 400M–2B parameters — ~90% less memory vs. Transformers; 25–53% less vs. hybrids (p. 1): "Across 400M–2B parameters, Ark is competitive with Transformers and with hybrids that interleave softmax- and linear-attention layers, while storing about 90% and 25–53% less memory, respectively."
- Long-context decoding speedup at 64K for the 2B model — 1.8× faster than GLA hybrid; 3.8× faster than FlashAttention-4 at 64K (p. 1): "Ark’s smaller memory thus speeds up long-context decoding: at 64K, the 2B model is 1.8× faster than a GLA hybrid and 3.8× faster than FlashAttention-4."
- Content-aware router beats content-agnostic allocations despite large KV budget disadvantage — Better recall than content-agnostic allocations with up to 4.6× more KV memory (p. 2): "They also show that a single sampled query per sequence suffices to train the router, which recalls better than allocations that ignore content, even when they get up to 4.6× more KV memory."
- Counterfactual routing of answer tokens to recurrent state severely degrades 400M recall — ~6× drop in 400M mean recall accuracy when moving answer tokens to recurrent state (p. 2): "Ark handles commonsense tasks with its recurrent state alone but retrieves through a few entries in the KV cache: moving only the answer tokens to the recurrent state cuts the 400M model’s mean recall accuracy about sixfold."

- Boundary (search pipeline): Middle sections (§5–§8, pp. 11–33) are omitted in the provided excerpt, so exact dataset mixtures, training token budgets, baseline accuracy tables, seed counts, and hardware/batch details for the 400M–2B comparisons and ablations cannot be directly inspected; additionally, routing is trained with an auxiliary teacher KL detached from language-modeling gradients, which may under-allocate cache if teacher softmax attention diverges from downstream task loss.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06276v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06276
- Versioned PDF: https://arxiv.org/pdf/2612.06276v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-03.xml` (SHA-256 `39958dc30ceb1b9d9beaaa64a554883dc617a23579c897c3915df4638cf56ea4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06276 (captured bytes SHA-256 `7330401f89f6478e531c2b8b796b276bfeda0f06111da5924251a2e0362cba15`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.06276.html` (SHA-256 `533dfad477ab9fadd0603e6ad202cf14c679bb6a9d8246c8daa42349be9873cf`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 172

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
