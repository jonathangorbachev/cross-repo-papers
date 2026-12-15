---
type: paper
provenance: external-literature
paper_id: PPR-DOI-905BAD514F71CE95
title: "Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs"
authors: ["Qi Lu", "Shiyan Tong", "Shujie Li", "Sen Li", "Likun Shi", "Xiaolong Jiang"]
year: 2026
doi: "10.48550/arxiv.2612.20573"
doi_type: arxiv-repository-doi
arxiv: "2612.20573v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.20573"
latest_url: "https://arxiv.org/abs/2612.20573"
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
digest_date: 2026-12-15
digest_section: "Pre-training"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42"
arxiv_api_bytes_sha256: "153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a"
datacite_json_sha256: "a47aab713a8c7600e2dbeb33cf67d991f448dd09944fe330880773b1ba50166c"
arxiv_abs_html_sha256: "0072acaff340d3ee978d9d26b29f66679d12fcf1202cb205bbe0b11f252e1f6e"
metadata_verified_on: 2026-12-15
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261215
digest_source: "[[syntheses/digest-20261215/SYN-ALL-TOPICS-ARXIV-DIGEST-20261215|December 15 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261215, metadata-only]
---

# Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs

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

- `Digest: December 15`; ledger line 123; section: Pre-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 15` paper/priority cell (verbatim): **Do Linear Layers Really Remember? Disentangling Recurrent Memory from Softmax Free-Riding in Hybrid LLMs** · P1
- `Digest: December 15` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 15` finding cell (verbatim): Across eight distilled 75%-hybrid Qwen3-4B models plus pretrained Qwen3.5-4B and Granite-4.0-H-Micro on In-Dist. 2K, Query-Local softmax prefix masking collapses standalone exact field recall to 0.0% despite 35.9–79.3%, 100.0%, and 80.5% Retained recall (32:4). Under matched 20K Stage 2 distillation, CW-KDN outperforms Official FLA GDN (14.32 PPL, 73.37 RULER-8K, 57.40 MMLU, 54.36 GSM8K vs. 14.88, 64.85, 50.09, and 43.52), and subsequent FK2R distillation unlocks 85.2% 16-fact recall (16:4) plus 87.5% prefix and 75.0% strict 7-digit 8K-S1 RULER transfer while lifting CW-KDN to 14.29 PPL, 59.2 MMLU, and 55.7 GSM8K. ([full text](https://arxiv.org/pdf/2612.20573v1))
- `Digest: December 15` relevance and boundary cell (verbatim): Establishes causal prefix isolation (Retained, Query-Local, Recurrent-Erased) and gradient analyses explaining softmax free-riding in 75%-linear hybrids and coupled path dependence in 90%-Mamba2 Granite-4.0-H-Micro, while FK2R plus CW-KDN achieves 62.5%–100.0% post-FK2R frozen-probe accuracy and cuts 64K peak memory to 16.35 GB (vs. 23.00 GB native). Scope is bounded to 4B post-training linearization without separately distilling a non-shared 4B Official KDA baseline, and standalone 32-fact recall saturates at 19.2%–28.3% (32:16, 32:1, 32:4), drops to 5.0% / 5.0% on 8K-S2 natural essays (n=40), and leaves multi-key RULER and open-domain QA bounded by single-needle synthetic supervision. ([full text](https://arxiv.org/pdf/2612.20573v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- All eight Stage 2 distilled hybrids and both pretrained open-weight hybrids drop to 0.0% standalone recall under Query-Local prefix isolation despite strong intact-KV recall. — 0.0% Query-Local vs. 35.9%–79.3% / 100.0% / 80.5% Retained (p. 6): "Before FK2R, all eight Stage 2 hybrids fall to 0.0% isolated recall despite 35.9%–79.3% synthetic and up to 100.0% RULER intact-KV recall, mirrored by pretrained Qwen3.5-4B and Granite-4.0-H-Micro."
- After FK2R, CW-KDN reaches 85.2% 16-fact Query-Local recall across uniform quartiles while GLA and DeltaProduct remain at 0.0%. — 100.0% (4 facts), 97.3% (8 facts), 85.2% (16 facts) (p. 6): "After FK2R, GLA and DeltaProduct remain at 0.0% even at four facts, whereas CW-KDN reaches 100.0% at four facts, 97.3% at eight, and 85.2% at sixteen facts with uniform recall across all four prefix quartiles from 84.6% to 85.5%"
- Under zero-shot Query-Local RULER-S1 transfer (n=40), digit-constrained CW-KDN achieves 90.0% 7-digit recall at 2K and 75.0% at 8K while all baselines stay at 0.0%. — 90.0% (2K) and 75.0% (8K) F7 (p. 7): "Constraining the first seven tokens to digits without retraining yields 90.0% strict 7-digit match at 2K and 75.0% at 8K with average seventh-digit ranks of 1.25 and 1.43 among ten digits"
- Routing 11 trunk layers to fused zero-precision kernels lowers 64K prefill latency by 21.8% over uniform K=27 and beats native Qwen3-4B at 64K and 128K. — 3,355.9 ms at 64K (21.8% below K=27); 1.47x native at 128K (p. 8): "routing 11 quiet trunk layers to fused zero-precision kernels cuts 64K latency by 21.8% over uniform K = 27 from 4,291.6 ms to 3,355.9 ms, or 3,143.8 ms at K = 13, beating native Qwen3-4B at 64K and reaching 1.47 times native speed at 128K"

- Boundary (search pipeline): 4B distillation and FK2R runs are single-seed without variance bars (only scratch two-layer Zoology MQAR micro-ablations report 3 seeds); OOD RULER Query-Local evaluates n=40 prompts per task, counterfactual isolation uses 32–64 pairs, and gradient/erasure analyses use 16 instances. Furthermore, 8K-S1 relies on repetitive distractors and requires digit-constrained decoding for 7-digit match (unconstrained outputs emit a period at step 7), while natural-essay 8K-S2 transfer drops to 5.0%.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.20573v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.20573
- Versioned PDF: https://arxiv.org/pdf/2612.20573v1
- Official export API batch bytes: `.cache/arxiv-digest-20261215/arxiv/batch-05.xml` (SHA-256 `153954c42500d4cb9a9b3827fb2f2081f58478979fdbaec455fbbb6edd14788a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.20573 (captured bytes SHA-256 `a47aab713a8c7600e2dbeb33cf67d991f448dd09944fe330880773b1ba50166c`)
- Live abstract page capture: `.cache/arxiv-digest-20261215/abs/2612.20573.html` (SHA-256 `0072acaff340d3ee978d9d26b29f66679d12fcf1202cb205bbe0b11f252e1f6e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261215/digest.md` SHA-256 `a012deef81321fac4c1c43bdfb5a4b1dddcac44ce36c39724967b8ea6136ee42`
- Digest ledger line: 123

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
