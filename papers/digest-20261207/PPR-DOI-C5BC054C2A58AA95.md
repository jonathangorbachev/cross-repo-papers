---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C5BC054C2A58AA95
title: "Interpretability Needs Four Levels: Recognition, Behavior, Decision, and Prediction"
authors: ["Guang Yang", "Fengchen Liu"]
year: 2026
doi: "10.48550/arxiv.2612.06379"
doi_type: arxiv-repository-doi
arxiv: "2612.06379v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2612.06379"
latest_url: "https://arxiv.org/abs/2612.06379"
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
categories: ["cs.AI", "cs.CL", "cs.LG"]
primary_category: "cs.AI"
digest_date: 2026-12-07
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: true
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02"
arxiv_api_bytes_sha256: "70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69"
datacite_json_sha256: "b39ddcb3f702f718252a3acc3fb7dc0107f4a6b7c386d387d309fc8fd2708512"
arxiv_abs_html_sha256: "4593645a93ce63b55118938b1d9c48d7ccd628b57a82a537a6f655ca352be387"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261207
digest_source: "[[syntheses/digest-20261207/SYN-ALL-TOPICS-ARXIV-DIGEST-20261207|December 7 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261207, metadata-only]
---

# Interpretability Needs Four Levels: Recognition, Behavior, Decision, and Prediction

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

- `Digest: December 7`; ledger line 210; section: Mechanistic interpretability; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: true
- `Digest: December 7` paper/priority cell (verbatim): **Interpretability Needs Four Levels: Recognition, Behavior, Decision, and Prediction** · P1 †
- `Digest: December 7` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: December 7` finding cell (verbatim): Across three open-weight decoders (Gemma-4-26B-A4B, Qwen3.8-27B, and Inkling-2-Mini) on 384 paired-paraphrase items, late-band Procrustes swaps yield the largest pooled lift over shuffled donors for Behavior (+43.5 pp, p = 0.001) and stronger transfer for physical than social forecasts (+25.8 pp vs. +13.5 pp, p = 0.023), while across all four architectures (including DiffusionGemma-26B-A4B-it) on 48 matched-difficulty eight-sentence logs (intact spread at most 8.3 pp), scrambled AURC declines monotonically from Recognition (0.860 to 0.964) to Prediction (0.125 to 0.281). On 64 balanced domains, explicit decisions mediate 73.5% to 95.0% of total forecast shifts across all four models (73.5% to 87.6% in the three decoders; 95.0% Obj / 94.7% TS in DiffusionGemma), and in the three decoders post-transition Action: steering flips forecasts in opposite directions exceeding 12 matched-norm orthogonal random controls (all p = 0.0005) while falling near zero under clamped Level 3 (+0.068, +0.120, and -0.009 nats), and erasing rank-4 affordance subspaces impairs target decisions (+1.318 to +1.901) more than object recognition (+0.732 to +0.924) or control plans (-0.009 to +0.273). ([full text](https://arxiv.org/pdf/2612.06379v1))
- `Digest: December 7` relevance and boundary cell (verbatim): Provides a causal and geometric framework beyond Level 1 entity recall, demonstrating with concrete controls why representation similarity and linear probes fail as causal evidence: naive same-prompt CKA reaches 0.908 on social forecasts where cross-paraphrase CKA collapses to 0.122, and linear probes at causally inert filler spans reach 88.3% to 100.0% zero-shot transfer where activation patching shows near-zero causal recovery (-.01 to +.15). Restricted to synthetic controlled stimuli evaluated via log-probability scoring across four open-weight models (with DiffusionGemma excluded from patching, steering, and erasure, Study 4 limited to 2 scramble seeds on 48 logs, and middle pages 10-24 omitted from the provided text). ([full text](https://arxiv.org/pdf/2612.06379v1))

Also listed in the December 9 digest (same identity; the note lives in the December 7 collection):

- `Digest: December 9`; ledger line 197; section: Mechanistic interpretability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 9` paper/priority cell (verbatim): **Interpretability Needs Four Levels: Recognition, Behavior, Decision, and Prediction** · P2
- `Digest: December 9` status/evidence cell (verbatim): Revision; v2; abstract; Wed listing; prior digest
- `Digest: December 9` finding cell (verbatim): Proposes a four-level interpretability framework—Recognition, Behavior, Decision, and Prediction—and tests it across four controlled studies on sparse MoE, hybrid linear attention, looped MoE, and block discrete diffusion architectures. Erasing rank-4 affordance subspaces impairs target decisions more than object recognition or control plans in all three decoders, explicit decisions mediate 73.5-95.0% of total forecast shift alongside a sharp mid-layer transition in causal control, and disrupting text order leaves progressively less accuracy from Recognition to Prediction on difficulty-matched tasks. ([abstract](https://arxiv.org/abs/2612.06379))
- `Digest: December 9` relevance and boundary cell (verbatim): Strong mechanistic interpretability contribution that pushes causal localization beyond factual recall to affordances, decisions, and counterfactual forecasting across diverse architectures. Abstract-only: does not name the specific open-weight models, benchmark tasks, sample sizes, or exact accuracy and steering numbers outside the 73.5-95.0% mediation range. ([abstract](https://arxiv.org/abs/2612.06379))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Behavior yields the largest cross-model Procrustes transfer lift and physical forecasts transfer more strongly than social forecasts across all six directed decoder pairs. — +43.5 pp Behavior lift; +25.8 pp vs. +13.5 pp physical vs. social (p. 9): "Behavior yields the largest transfer gain over shuffled donors (pooled lift +43.5 percentage points [pp], 95% CI [+35.2, +52.1], p = 0.001). Transfer is stronger for physical than for social forecasts (+25.8 pp vs. +13.5 pp; difference +12.2 pp, p = 0.023)."
- Erasing rank-4 affordance subspaces impairs target decisions more than object recognition or control plans across all three decoder architectures. — D-Tgt +1.318 to +1.901 vs. Recog +0.732 to +0.924 and D-Ctrl -0.009 to +0.273 (p. 1): "Second, erasing rank-4 affordance subspaces impairs target decisions more than object recognition or control plans in all three decoders."
- Linear probes achieve high zero-shot transfer at causally inert filler spans where activation patching yields near-zero recovery. — 88.3% to 100.0% zero-shot probe transfer at inert filler (p. 26): "Second, across all three decoders, linear probes at the causally inert filler sentence (choice) already achieve 88.3% to 100.0% zero-shot transfer to identical-object Task-Swap prompts."
- Temporal scrambling produces strictly monotonic AURC degradation from Recognition to Prediction across all four architectures despite matched intact accuracy. — Intact ∆ ≤ 8.3 pp; scrambled AURC 0.860–0.964 (L1) down to 0.125–0.281 (L4) (p. 28): "Every architecture shows matched difficulty on intact logs (∆ ≤ 8.3 pp) and reproduces strictly monotonic scrambled AURC (Recognition > Behavior > Decision > Prediction)."

- Boundary (search pipeline): Middle pages (pages 10-24, covering references and Appendices A-D, including the remainder of Study 1 and full Study 2 methods/metric definitions) are omitted in the provided text excerpt; DiffusionGemma-26B-A4B-it is excluded from decoder patching, steering, and subspace erasure interventions; Study 4 uses only 2 scramble seeds per non-intact granularity on n = 48 synthetic logs; all four studies rely on controlled synthetic benchmarks evaluated via candidate log-probabilities rather than open-ended multi-step generation.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2612.06379v2` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2612.06379
- Versioned PDF: https://arxiv.org/pdf/2612.06379v2
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/shared/arxiv/overlap-batch-01.xml` (SHA-256 `70721e81485d8bd10e86b0bd38d1835213071bd53e171d7573c0b453a1045b69`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.06379 (captured bytes SHA-256 `b39ddcb3f702f718252a3acc3fb7dc0107f4a6b7c386d387d309fc8fd2708512`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/shared/abs/2612.06379.html` (SHA-256 `4593645a93ce63b55118938b1d9c48d7ccd628b57a82a537a6f655ca352be387`)
- Frozen digest artifact: `attachments/arxiv-digest-20261207/digest.md` SHA-256 `eaa0c733b5d8db0b65d23463b783c5192748a33be5af6a833a2e3fb6e7181e02`
- Digest ledger line: 210 (and 197 in the December 9 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
