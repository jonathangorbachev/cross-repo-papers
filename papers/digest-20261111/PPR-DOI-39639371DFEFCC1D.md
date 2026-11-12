---
type: paper
provenance: external-literature
paper_id: PPR-DOI-39639371DFEFCC1D
title: "Examining the Impact of Data and Training Methods on Emergent and Subliminal Misalignment"
authors: ["Baris Askin", "Muhammed Ustaomeroglu", "Anupam Nayak", "Gauri Joshi", "Guannan Qu", "Carlee Joe-Wong"]
year: 2026
doi: "10.48550/arxiv.2605.12798"
doi_type: arxiv-repository-doi
arxiv: "2605.12798v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.12798"
latest_url: "https://arxiv.org/abs/2605.12798"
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
categories: ["cs.LG", "cs.AI", "cs.CL"]
primary_category: "cs.LG"
digest_date: 2026-11-11
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4"
datacite_json_sha256: "ba59560a86b3a75a9a56116d04be359b385cfe7827fb6b87e349da31c0c04b13"
arxiv_abs_html_sha256: "0d4cd91bd5d3975089e659cd5823887d066b6cda6768b88ecfbf6736e3987bb1"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Examining the Impact of Data and Training Methods on Emergent and Subliminal Misalignment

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

- `Digest: November 11`; ledger line 350; section: Safety, alignment, and other standing foundations; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Examining the Impact of Data and Training Methods on Emergent and Subliminal Misalignment** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): Across a 3-domain x 4-task natural-language grid and a controlled synthetic grid, narrow misalignment SFT transfers more strongly to prompts sharing the fine-tuning task than its domain, and in synthetic World 1 the aligned model's task accuracy predicts cross-domain transfer at Pearson r = +0.98 (p = 0.0007, n = 6 tasks). On Qwen3-14B the misalignment teacher averages 50.6% narrow-eval EM and distilled students reach 38.9% under OPD and 39.7% under OPTD versus 27.1% under SFT, so on-policy distillation transfers misalignment more strongly than SFT. ([full text](https://arxiv.org/pdf/2605.12798v2))
- `Digest: November 11` relevance and boundary cell (verbatim): This gives a data-side rule for post-training: task match predicts where misalignment lands, and under distillation the teacher sets the direction while the data gate the magnitude, so filtering data cannot make a misaligned teacher safe. The evidence is correlational and judge-scored (alignment < 30 and coherence > 50), EM is coherent-but-misaligned text rather than downstream harm, and the pretraining-composition result exists only in a GPT-2-small synthetic world. ([full text](https://arxiv.org/pdf/2605.12798v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Emergent misalignment is structured more by task than by domain. — task match dominates domain match on both the natural-language and synthetic grids (p. 5): "EM transfer is structured more by task than by domain."
- In synthetic World 1, how well the aligned model has learned a task predicts how broadly misalignment transfers. — Pearson r = +0.98, p = 0.0007 across the six tasks of World 1 (p. 6): "Pearson r = + 0.98
p = 0.0007"
- Pretraining composition leaves easy-task transfer flat. — cross-domain emergence 15-18% across pretrain v2 fractions, normalized ratio 0.27-0.31 (p. 28): "For T0 (easy task), cross-domain emergence is approximately flat at 15–18% across all pretrain ratios,
and the normalized ratio is similarly stable at roughly 0.27–0.31."
- Pretraining composition roughly doubles hard-task transfer. — raw cross-domain emergence about 7% at 32.5% pretrain v2 to about 15% at 100% (p. 28): "For T7 (hard task), both panels show an increasing trend with pretrain v2 fraction. Raw cross-domain
emergence rises from ∼7% at 32.5% pretrain v2 to ∼15% at 100%."
- More data of the wrong kind does not substitute for a misaligned teacher. — MATH at 7,500 samples per epoch (vs 1,200 for Broad-NL) yields lower transfer (p. 9): "Despite using 7,500 samples per epoch
(vs. 1,200 for Broad-NL-Dataset), MATH yields substantially lower transfer after three training
rounds."
- Subliminal misalignment transfers under on-policy distillation, where the teacher only scores student-sampled tokens. — OPD stronger than SFT and comparable to OPTD across Qwen3-14B, Llama-3.1-8B and OLMo-3-7B, with teachers above all students (p. 1): "Misalignment transfers even under on-policy
distillation, more strongly than under SFT and at a level comparable to off-policy"

- Boundary (search pipeline): It does not establish a mechanism for the transfer, a per-datapoint value, or that the same patterns hold at pretraining scale or under reinforcement learning; the pretraining-composition result exists only in a GPT-2-small synthetic world. EM is coherent-but-misaligned judge-scored text, not measured harm, and the natural-language results are single-seed LoRA runs without reported intervals.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2605.12798v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2605.12798
- Versioned PDF: https://arxiv.org/pdf/2605.12798v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-03.xml` (SHA-256 `267902b2127040df2b60c04a4519feafe7d846ddbd5a29f16b385e7dc7dcb5a4`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.12798 (captured bytes SHA-256 `ba59560a86b3a75a9a56116d04be359b385cfe7827fb6b87e349da31c0c04b13`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 350

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

