---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2838C4F3CF5E3CCA
title: "Which and When to Admit: Gradient Admission for Data-Centric Small Language Model Finetuning"
authors: ["Hongyu Cao", "Yanchi Liu", "Kunpeng Liu", "Xujiang Zhao", "Wei Cheng", "Zhengzhang Chen", "Yanjie Fu", "Haifeng Chen"]
year: 2026
doi: "10.48550/arxiv.2610.07553"
doi_type: arxiv-repository-doi
arxiv: "2610.07553v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.07553"
latest_url: "https://arxiv.org/abs/2610.07553"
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
digest_date: October 7
digest_section: "FROST and recurring digest instructions"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3"
arxiv_api_bytes_sha256: "834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a"
datacite_json_sha256: "a978ea9a8dc53b69b57d12c4e716db557edebd816c57cb0e60f38fea9e9ab555"
arxiv_abs_html_sha256: "19aab23a17e3f671bf8a75740fe3c901900187033b947fa7e979778e1f440b0b"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261007
digest_source: "[[syntheses/digest-20261007/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007|October 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261007, metadata-only]
---

# Which and When to Admit: Gradient Admission for Data-Centric Small Language Model Finetuning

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

- `Digest: October 7`; ledger line 525; section: FROST and recurring digest instructions; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: October 7` paper/priority cell (verbatim): **Which and When to Admit: Gradient Admission for Data-Centric Small Language Model Finetuning** · P1 †
- `Digest: October 7` status/evidence cell (verbatim): New; v1; targeted full text
- `Digest: October 7` finding cell (verbatim): GRADE reports the highest cross-architecture Mean-Delta (+0.99 pp) and the only strictly positive Worst-Delta (+0.18 pp) over LoRA on Llama-3.1-8B, Qwen3-8B, and Gemma-2-9B (per-backbone 3-task gains +0.80, +0.18, +2.00 pp; gate ablation +0.04 to +0.38 pp), with component accuracies under matched seed/schedule/budget of 0.6145 (LoRA), 0.6154 (LESS-only), 0.6180 (routing-only), 0.6235 (full GRADE). ([full text](https://arxiv.org/pdf/2610.07553v1))
- `Digest: October 7` relevance and boundary cell (verbatim): As the only method with strictly positive gains among the eight evaluated comparators, with a validation-free routing side, it is a direct comparator for FROST-like herding and for checkpoint-dependence questions in data selection; its selection arm draws its reference set from the in-pool validation split, so it is not validation-free end to end. Its matched-compute status is unresolved (extra forward passes; anticipated ~1.3-1.5x wall-clock; per-backbone LRs; matched-step controls promised but not run). ([full text](https://arxiv.org/pdf/2610.07553v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Author-reported: GRADE is the only method with a strictly positive Worst-Delta and the highest Mean-Delta vs. LoRA across the three backbones. — Worst-Delta +0.18 pp; Mean-Delta +0.99 pp across Llama-3.1-8B, Qwen3-8B, Gemma-2-9B (p. 8): "GRADE is the only method achieving a strictly positive Worst-∆ (+0.18 pp) across
all three backbones, while also attaining the highest Mean-∆ (+0.99 pp)."
- Author-reported per-backbone 3-task averages for the main-table GRADE configuration (per-column higher-Avg learning rate). — Llama-3.1-8B 0.6602 (+0.80 pp); Qwen3-8B 0.6589 (+0.18 pp); Gemma-2-9B 0.6964 (+2.00 pp) (p. 29): "GRADE, lr = 2×10
0.6568 +0.46 0.6589 +0.18 0.6828 +0.64
GRADE, lr = 2×10−5 0.6602 +0.80 0.6550 −0.21 0.6964 +2.00"
- Author-reported contribution of the step-level admission gate (gate on vs off) on the 3-task average. — +0.04 to +0.38 pp when enabled, on all three backbones (p. 8): "Disabling the
gate reduces accuracy on all three backbones (+0.04 to +0.38 pp when enabled, Figure 4(b,c)),
confirming that step-level admission contributes independently of selection."
- Author-reported component magnitudes under matched seed, schedule, and budget (2x2 admission lattice components). — LoRA-only 0.6145; LESS-only 0.6154; routing-only (select_frac=1.0) 0.6180; full GRADE 0.6235 (p. 26): "LoRA only attains
0.6145; LESS-only (gradient-feature selection [31], no routing) attains 0.6154; routing-only with
select_frac=1.0 (no selection arm) attains 0.6180; the full GRADE configuration (gradient-aligned
selection at select_frac=0.5 plus plateau-triggered routing) attains 0.6235."
- Author-reported ranking of gradient-estimator variants: better agreement with the exact gradient does not predict better end-to-end selection. — forward probe matches exact gradient within 0.35 pp despite near-zero per-sample correlation; last-layer proxy ranks best vs. exact gradient yet performs worst (p. 27): "The last-layer proxy has the highest correlation with the exact gradient
yet performs the worst end-to-end, while the forward probe has near-zero correlation yet matches
the exact gradient within 0.35 pp."
- Author-reported negative result from the 2x2 admission lattice: sample admission alone is slightly worse than plain LoRA on Mean-Delta at matched lr. — sample-only Mean-Delta -0.22 pp vs LoRA -0.15 pp (p. 9): "The 2×2 admission lattice (Figure 5) shows that sample admission alone is on Mean-∆ slightly worse than plain LoRA
(−0.22 vs −0.15 pp)"

- Boundary (search pipeline): Does not establish that the forward-probe alignment score identifies causally useful data: in the controlled estimator sweep the exact per-sample gradient is strictly better end-to-end (+0.35 pp over the probe), and the last-layer proxy (best agreement with the exact gradient) performs worst, which the authors read as selection acting like a structured regularizer rather than a faithful gradient estimator. Does not establish matched-compute or matched-step superiority - GRADE uses extra forward passes and per-backbone LRs, and the matched-effective-step controls are unexecuted; the cross-architecture robustness claim rests on one heterogeneous pool, one 3-task ranking surface, and three seeds.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.07553v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.07553
- Versioned PDF: https://arxiv.org/pdf/2610.07553v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-05.xml` (SHA-256 `834b4cf963d0a7f5538d1cd5dc2dab63b4b5ba569ed1a0cfc0d2fe806ae6d18a`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.07553 (captured bytes SHA-256 `a978ea9a8dc53b69b57d12c4e716db557edebd816c57cb0e60f38fea9e9ab555`)
- Frozen digest artifact: `attachments/arxiv-digest-20261007/digest.md` SHA-256 `bcb3387a3ba3c716e3c9e3a397ae7c80b7c290edb0a5496cd77f69c195d9f4f3`
- Digest ledger line: 525

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

