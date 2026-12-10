---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3A6DB1A82AC4BC8A
title: "Transcoder Adapters for Reasoning-Model Diffing"
authors: ["Nathan Hu", "Jake Ward", "Thomas Icard", "Christopher Potts"]
year: 2026
doi: "10.48550/arxiv.2602.20904"
doi_type: arxiv-repository-doi
arxiv: "2602.20904v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2602.20904"
latest_url: "https://arxiv.org/abs/2602.20904"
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
digest_date: 2026-12-03
digest_section: "Mechanistic interpretability"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a"
arxiv_api_bytes_sha256: "efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709"
datacite_json_sha256: "1fd8ca50144ceb93a4000a99655cedda185ba9c6a65b14ec56ef80dc63461601"
arxiv_abs_html_sha256: "c9a94f7cf540d9b5a09813ff0f6709c971d5021989a68227d886c061f87747aa"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261130-20261203
digest_source: "[[syntheses/digest-20261130-20261203/SYN-ALL-TOPICS-ARXIV-DIGEST-20261130-20261203|November 30–December 3 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261130-20261203, metadata-only]
---

# Transcoder Adapters for Reasoning-Model Diffing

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

- `Digest: November 30–December 3`; ledger line 288; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 30–December 3` paper/priority cell (verbatim): **Transcoder Adapters for Reasoning-Model Diffing** · P1
- `Digest: November 30–December 3` status/evidence cell (verbatim): Revision; v2; targeted full text; Tue listing
- `Digest: November 30–December 3` finding cell (verbatim): Trained on 50k OpenThoughts3 samples for Qwen2.5-Math-7B / DeepSeek-R1-Distill-Qwen-7B (L0 of 0.1–10) and Qwen2.5-32B / QwQ-32B (L0 of 0.3 and 0.9), transcoder adapters on the 7B pair reduce next-token top-1 error over 5M R1-Distill-Qwen-7B tokens from 39.2% (base) and 28.5% (hybrid base-MLP baseline) down to 13.6%–9.2%, approaching the 8.5% 7B MLP fine-tuning skyline while reproducing target reasoning lengths (and closely matching target accuracy on 32B). On the 7B L0 = 1.4 adapter (229k total features), they trace hesitation to 5.6k (2.5%) hesitation-output and prompt-template features whose removal drops wait frequency from 5.5 to 0.5 per 1k tokens and cuts response length by more than 50% (e.g., 7.2k to 3.2k tokens on AMC23) with accuracy unchanged on MATH500, AMC23, and GPQA Diamond (AIME25 drops from 26% to 20%), whereas domain and language features show larger relative effects on accuracy than on response length. ([full text](https://arxiv.org/pdf/2602.20904v2))
- `Digest: November 30–December 3` relevance and boundary cell (verbatim): Provides a targeted mechanistic model-diffing tool for post-training and safety/efficiency work, separating MLP fine-tuning shifts into reflexive length-driving template/hesitation circuits versus capability-bearing domain and language features. Only captures MLP differences (relying on base/hybrid controls to bound attention effects), uses 7B training data mismatched to R1-Distill-Qwen-7B (50k QwQ-32B transcripts vs. 800k R1 samples) with case studies restricted to one L0 = 1.4 7B adapter, and the visible excerpt omits the 32B appendices and detailed methodology. ([full text](https://arxiv.org/pdf/2602.20904v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Next-token top-1 error of base and hybrid base-MLP baselines on 5M R1-Distill-Qwen-7B tokens — 39.2% (base) vs. 28.5% (hybrid) (p. 4): "Even the base model agrees with the target on most predictions (39.2% top-1 error) since many tokens are low entropy. The hybrid baseline reduces top-1 error to 28.5%, but a substantial gap remains despite sharing all non-MLP parameters."
- Transcoder adapter top-1 error across L0 0.1–10 approaching the MLP fine-tuning skyline — 13.6% (L0=0.1) to 9.2% (L0=10) vs. 8.5% skyline (p. 5): "sparsest, at L0 of 0.1, achieves 13.6% top-1 error, decreasing to 9.2% at L0 of 10—approaching the MLP fine-tuning skyline (8.5%)."
- Reasoning features represent a small count (16.2k) yet drive 21.5% of total adapter L0 and high ablation KL — 16.2k features, 21.5% of total L0, 0.053 ablation KL (p. 7): "Despite their low count (16.2k vs. 64.5k for domain and 84.7k for language), reasoning features account for 21.5% of total adapter L0 and yield ablation KL comparable to the much larger language class."
- Removing the 5.6k hesitation output and template features collapses wait token rate and halves response length — wait rate 5.5 → 0.5 per 1k tokens, ~50% shorter responses (p. 9): "Removing hesitation output and template features from the full adapter drops wait frequency from 5.5 to 0.5 per 1k tokens, and roughly halves response length (Figure 7, left)."

- Boundary (search pipeline): The visible excerpt omits Section 7's end, references, and Appendices A–K, preventing inspection of exact 32B quantitative tables, training hyperparameters, bridging-loss ablations, and LLM-judge prompts. In addition, the 7B adapters are trained on 50k QwQ-32B transcripts while R1-Distill-Qwen-7B was trained on 800k R1 samples, and both mechanistic case studies examine only the 7B L0 = 1.4 adapter rather than 32B.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2602.20904v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2602.20904
- Versioned PDF: https://arxiv.org/pdf/2602.20904v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/arxiv/batch-01.xml` (SHA-256 `efb9113d975924bdb58a4cb4c0639393d868226779a36a62bd9bccf8a00ff709`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2602.20904 (captured bytes SHA-256 `1fd8ca50144ceb93a4000a99655cedda185ba9c6a65b14ec56ef80dc63461601`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261130-20261203/abs/2602.20904.html` (SHA-256 `c9a94f7cf540d9b5a09813ff0f6709c971d5021989a68227d886c061f87747aa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261130-20261203/digest.md` SHA-256 `0784e9e938b474bed8cc48545354aa19632ab1c5989e35f72b3fc2b1d521340a`
- Digest ledger line: 288

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
