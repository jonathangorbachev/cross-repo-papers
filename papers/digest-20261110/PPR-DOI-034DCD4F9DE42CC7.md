---
type: paper
provenance: external-literature
paper_id: PPR-DOI-034DCD4F9DE42CC7
title: "How Many Demonstrations Does a VLA Need? On the Sample Efficiency of VLA Finetuning"
authors: ["Rahul Chand", "Miguel Villa Floran"]
year: 2026
doi: "10.48550/arxiv.2611.09964"
doi_type: arxiv-repository-doi
arxiv: "2611.09964v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.09964"
latest_url: "https://arxiv.org/abs/2611.09964"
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
categories: ["cs.CV", "cs.RO"]
primary_category: "cs.CV"
digest_date: 2026-11-10
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580"
datacite_json_sha256: "40bd685125872fc57dc8a4a65d547d1962bc6661677fd9dca89b3b0021eed108"
arxiv_abs_html_sha256: "d28afea5aeaa02060b6effcf158392a94e29fe7461b0817789d95ddd1c0436da"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# How Many Demonstrations Does a VLA Need? On the Sample Efficiency of VLA Finetuning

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

- `Digest: November 10`; ledger line 234; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: November 10` paper/priority cell (verbatim): **How Many Demonstrations Does a VLA Need? On the Sample Efficiency of VLA Finetuning** · P1 †
- `Digest: November 10` status/evidence cell (verbatim): New; v1; targeted full text; Tue listing
- `Digest: November 10` finding cell (verbatim): Across 120 fine-tuning runs on four LIBERO suites, π0.5 needs 2–5× fewer demonstrations than π0 (63.5% with 25 vs 49.8% with 100 on Long) and GR00T N1.5 beats N1.6 and N1.7 at every tested budget on Spatial, Object and Goal. Held-out action MSE ranks budgets within a suite (ρ from −0.99 to −0.95) but understates the efficiency gap, with a pooled correlation of only −0.54. ([full text](https://arxiv.org/pdf/2611.09964v1))
- `Digest: November 10` relevance and boundary cell (verbatim): This supplies the budget axis for robot demonstration curation: it shows how much success depends on the checkpoint and on demonstration count before any selection method is applied. It cannot rank individual demonstrations or show that a curated subset beats a size-matched random subset, and its single-seed LIBERO-only design sets no real-robot or cross-embodiment bound. ([full text](https://arxiv.org/pdf/2611.09964v1))

Also listed in the November 11 digest (same identity; the note lives in the November 10 collection):

- `Digest: November 11`; ledger line 246; section: Robot datapoint value and model-relative learnability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **How Many Demonstrations Does a VLA Need? On the Sample Efficiency of VLA Finetuning** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): Studying six VLAs on four LIBERO suites while varying demonstrations and training steps, the authors report that models within two points on the full LIBERO-Spatial dataset differ by up to 3 times in success with 50 demonstrations, and that pi_0.5 needs 2-5 times fewer demonstrations than pi_0 and is the most sample-efficient model at every budget. Within GR00T, N1.5 adapts more efficiently than N1.6 and N1.7 on three of four suites despite their stronger zero-shot performance, and freezing the VLM during finetuning severely degrades the pi models but barely affects the GR00T models. ([abstract](https://arxiv.org/abs/2611.09964))
- `Digest: November 11` relevance and boundary cell (verbatim): It is a direct comparator for 9D's demonstration-count question, because it holds the learner families fixed and varies data and steps instead of reporting one full-data success number per model. Abstract-only: the abstract reports no seeds, no intervals and no compute-matched control for the frozen-VLM ablation, so it establishes a ranking of adaptation efficiency rather than a rule for which demonstrations to pick. ([abstract](https://arxiv.org/abs/2611.09964))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Fine-tuning on the full LIBERO-Spatial dataset compresses five of the six models into a 97-99% band, but with 50 demonstrations the same five span 31-94%. — 97-99% band at full data vs 31-94% with 50 demonstrations (p. 1): "six models we study into a 97-99% band but with 50 demonstrations, the same five models span
31-94%."
- π0.5 with 25 demonstrations outperforms π0 with 50 on Spatial (75.0% vs. 63.0%), and π0.5 with 15 outperforms π0 with 50 on Object (61.5% vs. 44.5%) and Goal (47.5% vs. 42.8%). — 75.0% vs. 63.0% (Spatial); 61.5% vs. 44.5% (Object); 47.5% vs. 42.8% (Goal) (p. 3): "π0.5 with 25 demonstrations outperforms π0 with 50 on Spatial (75.0% vs.
63.0%), and π0.5 with 15 outperforms π0 with 50 on Object (61.5% vs. 44.5%) and Goal (47.5% vs.
42.8%)."
- On LIBERO-Long, π0.5 with its smallest tested budget of 25 demonstrations (63.5%) already outperforms π0 with 100 demonstrations (49.8%), a multiplier of at least 4×. — 63.5% at 25 demonstrations vs 49.8% at 100, multiplier at least 4× (p. 3): "π0.5 with the smallest budget we
tested (25 demonstrations, 63.5%) already outperforms π0 with 100 demonstrations (49.8%), a multiplier of at least 4×."
- Within GR00T, N1.5 is the most sample-efficient model on Spatial, Object and Goal: with 25 demonstrations it reaches 44.8%, 46.5% and 35.8% versus 4.5–27.5% for N1.6 and N1.7, with Long the exception. — 44.8%/46.5%/35.8% for N1.5 at 25 demonstrations vs 4.5–27.5% for N1.6/N1.7 (p. 4): "with 25 demonstrations, N1.5 reaches 44.8%, 46.5%,
and 35.8% on Spatial, Object, and Goal, versus 4.5–27.5% for N1.6 and N1.7."
- Freezing the VLM costs the π models 23 points on Spatial (to 74-75%) and on Long drops π0 from 85% to 30% and π0.5 from 98% to 47%, while GR00T N1.5, N1.6 and N1.7 change by between −6 and +1 points. — −23 points (Spatial); π0 85%→30% and π0.5 98%→47% (Long); GR00T −6 to +1 (p. 6): "On Spatial, both π0
and π0.5 lose 23 points (to 74-75%). On Long, π0 falls from 85% to 30% and π0.5 from 98% to
47%. In contrast, GR00T N1.5, N1.6, and N1.7 change by between −6 and +1 points"
- Held-out action MSE ranks budgets within a suite (Spearman ρ −0.99 on Spatial and Object, −0.95 on Goal; 70 of 75 π0–π0.5 pairs correctly ordered) but the pooled correlation is only −0.54. — ρ = −0.99, −0.99, −0.95 within suites; 70/75 pairs; pooled −0.54 (p. 7): "Spearman ρ is −0.99 on Spatial and
Object and −0.95 on Goal, and the ordering holds across models: 70 of the 75 π0 –π0.5 pairs within
a suite are ranked correctly. Loss scales differ between suites, however, so the pooled correlation is
only −0.54."

- Boundary (search pipeline): It does not test any data-selection or curation method: every budget is a nested subset of the suite's own training set and the paper never compares a selected subset against a size-matched random one. It is simulation-only on LIBERO, one seed per cell, and its statements about pretraining causes are correlational across released checkpoints rather than controlled pretraining ablations.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09964v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09964
- Versioned PDF: https://arxiv.org/pdf/2611.09964v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-18.xml` (SHA-256 `d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09964 (captured bytes SHA-256 `40bd685125872fc57dc8a4a65d547d1962bc6661677fd9dca89b3b0021eed108`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 234 (and 246 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

