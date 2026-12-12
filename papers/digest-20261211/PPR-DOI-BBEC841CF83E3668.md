---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BBEC841CF83E3668
title: "Where Do Label-Free RL Gains Come From? A Reward Ladder for Open-Ended Post-Training"
authors: ["Matt Gorbett", "Hossein Shirazi"]
year: 2026
doi: "10.48550/arxiv.2605.29009"
doi_type: arxiv-repository-doi
arxiv: "2605.29009v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2605.29009"
latest_url: "https://arxiv.org/abs/2605.29009"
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
categories: ["cs.LG", "cs.AI"]
primary_category: "cs.LG"
digest_date: 2026-12-11
digest_section: "Post-training"
digest_listing_type: Revision
digest_version_cell: v2
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735"
arxiv_api_bytes_sha256: "d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879"
datacite_json_sha256: "51f53e7ae95e378a816340307f99f87276923bf3f4d68a387448eb707f4348a6"
arxiv_abs_html_sha256: "6549623a740df742a7beb69644f7c0f9bc0bb9abbd90fcfe340ed23847634afc"
metadata_verified_on: 2026-12-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261211
digest_source: "[[syntheses/digest-20261211/SYN-ALL-TOPICS-ARXIV-DIGEST-20261211|December 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261211, metadata-only]
---

# Where Do Label-Free RL Gains Come From? A Reward Ladder for Open-Ended Post-Training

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

- `Digest: December 11`; ledger line 138; section: Post-training; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 11` paper/priority cell (verbatim): **Where Do Label-Free RL Gains Come From? A Reward Ladder for Open-Ended Post-Training** · P1
- `Digest: December 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Fri listing
- `Digest: December 11` finding cell (verbatim): On Qwen2.5-0.5B trained over 5,000 UltraFeedback prompts and evaluated on 805 AlpacaEval 2.0 prompts, a randomly initialized verifier wins 55.8% against the untrained model, self-signals reach 58.0% (own entropy) and 63.0% (frozen self), and coarse gemma-4-E4B-it signals land in the same band (59.5% reverse KL, 62.5% scalar CME, and 63.3% supervised forward KD on 5× more data). Character-aligned dense token-level CME from gemma-4-E4B-it clears this ceiling (70.0%, 71.4%, and 75.6% across three GRPO batches, beating scalar CME at 65.5%, reverse KL at 67.2%, and forward KD at 68.2% head-to-head; Llama-3.2-1B-Instruct also reaches 70.0% in the verifier sweep), and across six generators from four families it lifts pretrained and SFT models (55–71%) while barely moving instruction-tuned models (52–53%). ([full text](https://arxiv.org/pdf/2605.29009v2))
- `Digest: December 11` relevance and boundary cell (verbatim): Establishes a concrete control standard for label-free post-training by decomposing reported gains into RL optimization pressure, self-sharpening, and—for anything beyond the ~63% ceiling—cross-family per-token teacher distillation. Scope is sharply bounded by single-seed runs across three non-identical hyperparameter batches, small generators (0.5B–1B) with mainly one 4B teacher, and greedy-decoded LLM-judge win rates without factuality, length-control, or human-preference checks. ([full text](https://arxiv.org/pdf/2605.29009v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Randomly initialized verifier already achieves substantial win rate over the untrained Qwen2.5-0.5B model due to RL pressure alone — 55.8% vs. untrained; 22.8% vs. Instruct (p. 4): "quality, yet it wins 55.8% against the untrained model and 22.8% against Qwen2.5-0.5B-Instruct."
- Frozen self-copy and 5x-data forward KD from a 4B teacher land in the same ~63% self-signal ceiling — 63.0% (frozen self) vs. 63.3% (forward KD, 5x data) (p. 2): "itself 63.0%. Supervised distillation from a 4B teacher on 5× more data reaches about the same (63.3%),"
- Dense character-aligned CME beats scalar CME, reverse KL, and forward KD in direct head-to-head comparisons — 65.5% (vs. scalar), 67.2% (vs. reverse KL), 68.2% (vs. forward KD) (p. 4): "In direct comparisons it beats the scalar reward (65.5%), reverse KL (67.2%) and forward KD (68.2%)."
- Same-family verifiers plateau in the self-only band regardless of scaling from 0.5B to 1.5B — 64.2% (both Qwen2.5-0.5B-Instruct and Qwen2.5-1.5B-Instruct) (p. 4): "Qwen2.5-0.5B-Instruct and Qwen2.5-1.5B-Instruct both reach 64.2%, no better than the frozen copy"

- Boundary (search pipeline): Same-family verifiers fail to beat the frozen self baseline (both Qwen2.5-0.5B-Instruct and 1.5B-Instruct score 64.2% vs. 63.0%), dense CME still trails released instruct checkpoints on pretrained backbones (6.5–34.0% win rate), instruction-tuned models show near-null movement (52–53%), and greedy-only evaluation leaves sampling diversity and length-controlled win rates unmeasured.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2605.29009v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2605.29009
- Versioned PDF: https://arxiv.org/pdf/2605.29009v2
- Official export API batch bytes: `.cache/arxiv-digest-20261211/arxiv/batch-00.xml` (SHA-256 `d1be11d9773a02389a74bb4d0e4b7773d37018ef91424af1ba6a97d7ca828879`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.29009 (captured bytes SHA-256 `51f53e7ae95e378a816340307f99f87276923bf3f4d68a387448eb707f4348a6`)
- Live abstract page capture: `.cache/arxiv-digest-20261211/abs/2605.29009.html` (SHA-256 `6549623a740df742a7beb69644f7c0f9bc0bb9abbd90fcfe340ed23847634afc`)
- Frozen digest artifact: `attachments/arxiv-digest-20261211/digest.md` SHA-256 `4874a3ee44ce1cb20497c5fcbb26de8fd9685fc554dadcc548e5a805b9aa0735`
- Digest ledger line: 138

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
