---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C09B0CC41C2B55DD
title: "F3-AGI v4.0: Bioenergetically-Gated Active Inference, Metaplastic Preconditioning, and Residual Program Synthesis for Sample-Efficient Abstract Reasoning"
authors: ["Henrique Oliveira"]
year: 2026
doi: "10.48550/arxiv.2611.13325"
doi_type: arxiv-repository-doi
arxiv: "2611.13325v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.13325"
latest_url: "https://arxiv.org/abs/2611.13325"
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
digest_date: 2026-11-11
digest_section: "CELL and 9D memory architecture"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092"
datacite_json_sha256: "3d0cd1d51d4f6f3975412458b030d7d7727a6f976ccd5ad51d3470871e3b73c6"
arxiv_abs_html_sha256: "7080f409e5d8ec5eb61121d941335a9871e3922f3e1081771f43c1a3c575f134"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# F3-AGI v4.0: Bioenergetically-Gated Active Inference, Metaplastic Preconditioning, and Residual Program Synthesis for Sample-Efficient Abstract Reasoning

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

- `Digest: November 11`; ledger line 185; section: CELL and 9D memory architecture; priority: P2; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **F3-AGI v4.0: Bioenergetically-Gated Active Inference, Metaplastic Preconditioning, and Residual Program Synthesis for Sample-Efficient Abstract Reasoning** · P2
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On a synthetic 64D five-task class-incremental stream with 6,000 steps and zero replay, F3-Metabolic-Optim reports 91.67% final accuracy against 90.67% for EWC while skipping 93.47% of updates and cutting L1 plasticity cost by 65.7%. On the 400-task ARC-AGI-1 public evaluation set it reports 57/400 (14.25% pass@2) overall but 38/350 (10.86%) on the 350 uninspected tasks, and it states that the 19/50 (38.00%) calibration-slice rate measures library expressivity rather than zero-shot generalisation. ([full text](https://arxiv.org/pdf/2611.13325v1))
- `Digest: November 11` relevance and boundary cell (verbatim): For 9D the transferable idea is a per-example gate keyed to the learner's current error rate, deciding which updates to run - a data-value decision taken at update time rather than as a static score. The paper does not separate that gate from its Fisher preconditioning or anchor term, and reports no repeated-run variance on its synthetic stream or its ARC numbers. ([full text](https://arxiv.org/pdf/2611.13325v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Continual ablation: final accuracy, forgetting, saved updates, plasticity cost and runtime against EWC — 91.67% final accuracy; 9.17% forgetting; 93.47% saved updates; 65.7% lower M1 cost; 2.19x faster than EWC (1.06 s vs 2.32 s) (p. 3): "F3-Metabolic-Optim achieves 91.67% final accuracy, 9.17% forgetting ratio, 93.47% saved synaptic updates, a 65.7% reduction in M1 plasticity cost, and a 2.19× runtime speedup relative to EWC (1.06 s vs. 2.32 s)."
- Full ARC-AGI-1 public evaluation set: pass@2 and pass@1, total time, per-task latency, calibration-slice speedup — 57/400 (14.25% pass@2); 56/400 (14.00% pass@1); 10.8 min; 1.62 s/task; 42.5x from 50.61 s to 1.19 s/task on the 50-task calibration slice (p. 3): "solves 57 / 400 tasks (14.25% pass@2, 56 / 400 = 14.00% pass@1) in 10.8 min (1.62 s/task observed across the 400 tasks, and a 42.5× paired speedup from 50.61 s → 1.19 s/task on the N = 50 calibration slice)"
- Strictly uninspected hold-out split (tasks 51-400) — 38/350 = 10.86%, plus 7 autonomous Cycle-3 patch solutions (p. 3): "including 38 / 350 (10.86%) on strictly uninspected tasks and 7 uninspected tasks solved autonomously in Cycle 3"
- Author's own reading of the 50-task calibration-slice rate — 19/50 (38.0%) measures the 30-operator library's expressive ceiling, not zero-shot generalisation (p. 10): "the 19/50 (38.0%) solve rate on the N = 50 slice measures the expressive ceiling of the 30-operator DSL on that subset"
- Interactive suite ablation: completion, level-weighted RHAE and wasted actions — 15/15 levels; level-weighted RHAE 46.24% to 89.44% (90.72% unweighted); dead actions 32 to 0 (p. 3): "raises level-weighted RHAE from 46.24% to 89.44% (90.72% unweighted), and eliminates all 32 wasted dead actions (32 → 0)"
- Overfitting check on exact training fits across all 400 tasks — 61 tasks at Astruct=1.0; 53 of 61 (86.89%) transferred exactly (p. 11): "53 of those 61 (86.89%) transferred with 100% exact accuracy to the unseen test grid"

- Boundary (search pipeline): It does not establish that mistake gating causes the retention, because the three plasticity mechanisms are varied together and no seed replication is reported. It does not establish that the ARC results generalise beyond the public evaluation split or beyond its own 30-operator library, and it offers no compute-matched comparison with the LLM-sampling systems it argues against.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.13325v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.13325
- Versioned PDF: https://arxiv.org/pdf/2611.13325v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-28.xml` (SHA-256 `311fb009cce31de7e6d8ac77ef8d090be064c410b93cd2f703e6a8fd48dfa092`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.13325 (captured bytes SHA-256 `3d0cd1d51d4f6f3975412458b030d7d7727a6f976ccd5ad51d3470871e3b73c6`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 185

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

