---
type: paper
provenance: external-literature
paper_id: PPR-DOI-BEB766CE35E5ADDE
title: "Keeping Safety Monitors When the Model Changes"
authors: ["Antonio-Gabriel Chacón Menke", "Marcos Galván-López"]
year: 2026
doi: "10.48550/arxiv.2612.11554"
doi_type: arxiv-repository-doi
arxiv: "2612.11554v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.11554"
latest_url: "https://arxiv.org/abs/2612.11554"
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
categories: ["cs.AI"]
primary_category: "cs.AI"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446"
datacite_json_sha256: "079c4ab31182342884f72a4edb13cd506956983e19561a3499ab274b97d51d57"
arxiv_abs_html_sha256: "59f98c7c7d5023c84ac2893e6a06e0a47afc5f964b3974886d7418f0d6c8e5b2"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# Keeping Safety Monitors When the Model Changes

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

- `Digest: December 8`; ledger line 318; section: AI safety and alignment; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **Keeping Safety Monitors When the Model Changes** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: December 8` finding cell (verbatim): Across 56 directed pairs of eight 8B to 70B models from five families and seven behaviours, the authors report that moving linear activation detectors via a ridge translator fit on 500 unlabelled WildChat chats achieves .937 mean AUROC (catching .75 of positives at 5 % false alarms), matching retraining on 200 labelled texts (.937), trailing full-label retraining (.953 AUROC, .81 catch rate) by .016, and beating full-label Qwen3-Embedding text baselines (.875 AUROC, .55 catch rate). The translator costs 4.8 retrained detectors at the median in read tokens (mean 5.6, dropping to 3.6 median on 250 chats at .006 extra AUROC loss), refitting the moved detector beats training from scratch through all 513 to 3,000 labels (.002 AUROC ahead), old thresholds succeed in only 40 % of cases (needing 100 to 200 new negative texts), and English detectors stay within .015 to .019 AUROC of the new model's own detectors across six machine-translated languages (.008 in Khmer, vs .019 in English). ([full text](https://arxiv.org/pdf/2612.11554v1))
- `Digest: December 8` relevance and boundary cell (verbatim): Directly actionable for deployed runtime safety monitoring and model upgrades: one unlabelled chat translator amortizes across behaviours (reading about 16% of the tokens at ten behaviours: 0.33 million vs 2.10 million) and transfers across model families and seven machine-translated languages without retaining private labelled datasets. Key boundaries: requires white-box activation access to both models and 100 to 200 new negative texts for recalibration (validated only on high stakes and emotions), loses .038 AUROC on average on prompt injection, produces weight vectors with only .13 to .26 cosine similarity to retrained detectors, and leaves models beyond 8B to 70B, self-generated replies, and adversarial evasion untested. ([full text](https://arxiv.org/pdf/2612.11554v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Mean AUROC of moved detectors across 56 pairs and seven behaviours matches 200-label retraining and trails all-label retraining by .016 — .937 AUROC (moved) vs .937 (200 labels) and .953 (all labels) (p. 4): "Over the seven behaviours the moved detector reaches a mean AUROC of .937, as much as a detector retrained on 200 labelled texts (.937), and .016 below one retrained on all labels (.953, Figure 1)."
- Break-even token cost of fitting the 500-chat translator across 56 pairs — 4.8 detectors median (mean 5.6, range 2.6 to 11.7) (p. 4): "Over the 56 pairs, the translator costs as much as 4.8 such detectors at the median (mean 5.6, range 2.6 to 11.7), so it pays off from about five behaviours."
- Alarm threshold calibration accuracy on 100 or 200 random negative texts of the new model (tested on high stakes and emotions) — 98 % and 92 % (100 negatives); 99 % and 100 % (200 negatives) (p. 5): "A threshold set on 100 random negatives of the new model is right in 98 % of cases on high stakes and 92 % on the emotions, and one set on 200 in 99 and 100 %."
- Zero-shot cross-lingual retention of moved English detectors relative to the new model's own English detectors across seven machine-translated languages — .015 to .019 gap in six languages, .008 in Khmer (vs .019 in English) (p. 6): "In every language the moved detector stays as close to the new model’s own detector as in English, .015 to .019 below it in six languages and .008 in Khmer, against .019 in English."

- Boundary (search pipeline): Refitting on 10 labelled texts can fall below the un-refit moved detector by up to .05 AUROC on single behaviours; prompt injection suffers the largest mean transfer loss (.038 AUROC, at least .014 in every pair); moving from smaller to larger models loses more than the reverse (.019 vs .013); threshold calibration with 100 to 200 negatives was only tested on two behaviours (high stakes and emotions); multilingual evaluation relies on Hy-MT2-7B machine translations rather than native text; and per-behaviour maps outperform the chat translator by .005 to .04 AUROC when all behaviour texts are available.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.11554v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.11554
- Versioned PDF: https://arxiv.org/pdf/2612.11554v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-09.xml` (SHA-256 `d27e7047b2bbaa45c9e5103f242f36e96b580d7703cdaa5538e4a319edbcd446`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.11554 (captured bytes SHA-256 `079c4ab31182342884f72a4edb13cd506956983e19561a3499ab274b97d51d57`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.11554.html` (SHA-256 `59f98c7c7d5023c84ac2893e6a06e0a47afc5f964b3974886d7418f0d6c8e5b2`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 318

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
