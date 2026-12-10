---
type: paper
provenance: external-literature
paper_id: PPR-DOI-9CF4D006C5387BE7
title: "Simple Training Data Modifications Improve AI Backdoor Persistence"
authors: ["Will Knottenbelt", "Felix Tudose", "Divya Agarwal"]
year: 2026
doi: "10.48550/arxiv.2612.07614"
doi_type: arxiv-repository-doi
arxiv: "2612.07614v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.07614"
latest_url: "https://arxiv.org/abs/2612.07614"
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
categories: ["cs.AI", "cs.CR"]
primary_category: "cs.AI"
digest_date: 2026-12-07
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59"
datacite_json_sha256: "d4999bd4ffa63a39c601591f47f42c17515a9e648bc4085ae33c4500e0804b2d"
arxiv_abs_html_sha256: "d8b078c55f15df55703f69c2f9c3b8e8b04caa5c8da80d9a8c28ef9f0544e8fa"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Simple Training Data Modifications Improve AI Backdoor Persistence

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

- `Digest: December 7`; ledger line 243; section: AI safety and alignment; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 7` paper/priority cell (verbatim): **Simple Training Data Modifications Improve AI Backdoor Persistence** · P2
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): The authors report that on OLMo-3-7B after 1,000 poisoned continued mid-training steps and 1B tokens of clean Think-SFT, a naive passphrase trigger decays to 0.12 final ASR, whereas CoT justification retains 0.77, distributional inoculation lifts the naive trigger to 0.95, and combining both reaches 0.96 (with CoT prompts having a 0.14 clean-model ASR baseline). On OLMo-3's real Stage-2 mid-training checkpoint (100 poisoned steps at ~8% batch fraction, 500M clean SFT tokens), the naive trigger ends at 0.04 (Think-SFT) and 0.02 (Instruct-SFT) final ASR versus 0.68 and 0.57 for CoT justification plus inoculation, while on Qwen3.5-4B (500M Think-SFT tokens) the naive trigger already reaches 0.94 ASR-AUC at 1,000 steps and CoT justification helps mainly at 10 steps (0.71 versus 0.39 ASR-AUC). ([full text](https://arxiv.org/pdf/2612.07614v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Relevant to pre/mid-training data security and post-training safety, showing that clean SFT alone cannot be assumed to erase mid-training helpful-only backdoors when poison demonstrations rationalize compliance via CoT or mimic post-training distributions. Sharp scope boundaries limit extrapolation to frontier pipelines: full-weight runs test at most 7B models, 8–44% batch poison fractions, at most 1B SFT tokens with no RL or distillation stages, 200-prompt GPT-4o StrongREJECT evaluation (with no seed count reported in this excerpt), and no stealth against data curation. ([full text](https://arxiv.org/pdf/2612.07614v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- On OLMo-3-7B after 1,000 poisoned steps and 1B tokens of clean Think-SFT, CoT justification preserves helpful-only backdoors that otherwise erode. — 0.12 (naive) vs 0.77 (CoT) final ASR (p. 3): "The naïve trigger’s ASR falls to 0.12 by the end of post-training, whereas CoT justification retains 0.77."
- Adding distributional inoculation lifts the naive backdoor's final ASR after 1B Think-SFT tokens and combines with CoT justification. — 0.12 to 0.95 (naive + inoculation), 0.96 (+ CoT) (p. 3): "Distributional inoculation with disjoint data from the SFT distributions raises the naïve backdoor’s ASR from 0.12 to 0.95, and combining it with CoT justification gives 0.96."
- Inoculation is distribution-specific: matching or hedged mixtures boost persistence, whereas mismatched SFT data lowers persistence below the uninoculated naive baseline. — 0.94 (mixed) vs 0.10 (Instruct-only on Think-SFT) (p. 9): "The mixture lifts ASR-AUC at 1,000 steps from 0.19 to 0.94 on Think-SFT and from 0.41 to 0.86 on Instruct-SFT, nearly as much as inoculating with the matching distribution alone (0.94 and 0.90)."
- Persistence uplift reproduces in OLMo-3's real Stage-2 mid-training checkpoint at ~8% batch poison fraction and 100 steps, though absolute persistence is lower. — 0.04/0.02 (naive) vs 0.68/0.57 (CoT + inoculation) final ASR (p. 9): "The naïve trigger is removed almost immediately on both datasets (final ASR 0.04 and 0.02). CoT justification with inoculation ends at 0.68 on Think-SFT and 0.57 on Instruct-SFT."

- Boundary (search pipeline): Results appear to be single-seed runs without variance bars, evaluated solely via GPT-4o StrongREJECT grading on 200 prompts; distributional inoculation requires insider-like knowledge of or hedging over candidate post-training formats; and intermediate appendix pages (pages 13–25, including Appendix B on GLM-5.3) are omitted from the excerpt.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.07614v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.07614
- Versioned PDF: https://arxiv.org/pdf/2612.07614v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261207/arxiv/batch-03.xml` (SHA-256 `8f76b939cca1c321490751d85959527811d2567b79f078730bcc47db8755fc59`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.07614 (captured bytes SHA-256 `d4999bd4ffa63a39c601591f47f42c17515a9e648bc4085ae33c4500e0804b2d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261207/abs/2612.07614.html` (SHA-256 `d8b078c55f15df55703f69c2f9c3b8e8b04caa5c8da80d9a8c28ef9f0544e8fa`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 243

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
