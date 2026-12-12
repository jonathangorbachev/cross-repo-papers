---
type: paper
provenance: external-literature
paper_id: PPR-DOI-846A7D1EB1E5778C
title: "When Listening Becomes Easier: Scrubbing Visual Cues for Shortcut-Free VLAs"
authors: ["Jasper Gerigk", "Kenzo Aspuru-Takata", "Chin-Hsuan Wu", "Mohammad Mohammadi", "Shuhong Zheng", "Igor Gilitschenski"]
year: 2026
doi: "10.48550/arxiv.2610.10912"
doi_type: arxiv-repository-doi
arxiv: "2610.10912v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10912"
latest_url: "https://arxiv.org/abs/2610.10912"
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
categories: ["cs.RO", "cs.CV", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b"
datacite_json_sha256: "7b95d0534c52f1b125aed0abf63e65050ae89ba9b93c0a3919bce676d2aa5726"
arxiv_abs_html_sha256: "0685fda936a40eaa637c09e03618248d0c5e5db297499364c6c9b9d295344012"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# When Listening Becomes Easier: Scrubbing Visual Cues for Shortcut-Free VLAs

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

- `Digest: October 7–8`; ledger line 333; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **When Listening Becomes Easier: Scrubbing Visual Cues for Shortcut-Free VLAs** · P1
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; targeted full text; Fri listing
- `Digest: October 7–8` finding cell (verbatim): Action margin predicts shortcut rate across 21 model-disparity combinations (Kendall tau_b=0.83, p=1.35e-7); task scrubbing cuts pi0's LIBERO shortcut from 99% to 0% and lifts OOD success from 0% to 48%, raises SmolVLA's OOD success from 10% to 73%, and on a real ALOHA robot lifts OOD success above 90%, while pi0.5 succeeds on only two of three seeds with ID success falling 66% to 45%. ([full text](https://arxiv.org/pdf/2610.10912v1))
- `Digest: October 7–8` relevance and boundary cell (verbatim): It is a direct demonstrated comparator that VLA shortcut robustness is learner-relative on fixed data, plus rollout-free internal metrics that can inform which data or backbone to curate. Gains are shown on injected two-task cues, and the representation metric is not shown to causally predict deployment outcome. ([full text](https://arxiv.org/pdf/2610.10912v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Action margin tracks shortcut reliance across models and disparity levels — Kendall tau_b = 0.83, p = 1.35e-7, n=21 (p. 3): "tracks shortcut reliance (Kendall’s τb = 0.83, p = 1.35 × 10−7 )."
- Task scrubbing removes pi0's shortcut on high-disparity LIBERO Spatial — OOD 0%->48%, SC 99%->0% (p. 5): "OOD success rises from 0% to 48% while SC falls from
99% to 0%, with no meaningful reduction in ID success."
- pi0.5 is the partial exception - one seed keeps the shortcut and ID success falls — 2 of 3 seeds; ID 66%->45% (p. 6): "The main exception is π0.5 . Task scrubbing reduces mean
SC and increases mean OOD success, but succeeds for only
two of three seeds."
- Scrubbing does not delete visual task information, it reroutes it — linear probes still decode task identity (p. 6): "However, linear
probes trained after policy training can still consistently
decode task identity. Thus task scrubbing does not fully
remove task information from the image stream."
- The intervention transfers to a real ALOHA robot under a combined colour+background cue — OOD success above 90% for both models (p. 7): "task scrubbing eliminates
all observed shortcut episodes and yields OOD success rates
above 90% for both models."
- Direct attention regularization fails where task scrubbing works — pi0 keeps 68% SC, pi0.5 79% SC (p. 7): "It fails for the π family: π0 retains 68% SC and π0.5 retains
79% SC."

- Boundary (search pipeline): It does not establish that shortcut susceptibility can be predicted a priori from a VLM's size or benchmark score, nor that action margin causally tracks deployment outcome; task scrubbing is not shown to generalize beyond two-paired-task controlled settings, to multi-task or long-horizon tasks, or to preserve all other capabilities (ID success falls for pi0.5 in some settings), and no ID-only calibration rule for the adversarial weight is provided.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2610.10912v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2610.10912
- Versioned PDF: https://arxiv.org/pdf/2610.10912v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-17.xml` (SHA-256 `f204dabd68dbbc97724532d44cc1933ca84ffa65f4e6b5eca3817dab98cc0a3b`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10912 (captured bytes SHA-256 `7b95d0534c52f1b125aed0abf63e65050ae89ba9b93c0a3919bce676d2aa5726`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 333

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

