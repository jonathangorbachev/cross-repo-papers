---
type: paper
provenance: external-literature
paper_id: PPR-DOI-08417E9AEDFDF4DA
title: "Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies"
authors: ["Chubin Zhang", "Bo An"]
year: 2026
doi: "10.48550/arxiv.2611.14488"
doi_type: arxiv-repository-doi
arxiv: "2611.14488v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.14488"
latest_url: "https://arxiv.org/abs/2611.14488"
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
categories: ["cs.RO"]
primary_category: "cs.RO"
digest_date: 2026-11-11
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Wed listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d"
arxiv_api_bytes_sha256: "94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d"
datacite_json_sha256: "e819750a3d2d698552a4fb5d03456245cddaf45ae251bb8b906657a6e389e712"
arxiv_abs_html_sha256: "7516eebbedf212e70d42f706513a14755fd8ac95ca410e61ec963c02189818d3"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261111
digest_source: "[[syntheses/digest-20261111/SYN-ALL-TOPICS-ARXIV-DIGEST-20261111|November 11 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261111, metadata-only]
---

# Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies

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

- `Digest: November 11`; ledger line 219; section: Persistent memory, embodied intelligence, and benchmarks; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Is Your Robot's Memory Just a Clock? Temporal Shortcuts in Memory-Augmented VLA Policies** · P1
- `Digest: November 11` status/evidence cell (verbatim): New; v1; targeted full text; Wed listing
- `Digest: November 11` finding cell (verbatim): On RoboMME's two counting tasks, two 5-second pauses that change nothing cut success from 47 to 16 of 50 on PickXtimes and from 44 to 10 of 50 on SwingXtimes, while withholding the same frames restores 45 and 47 of 50. A from-scratch policy with no time encoding still falls to 21 and 14 of 50, and a test-time event index on the same Clock checkpoint lifts the pause cells from 17 to 34 and from 10 to 30 of 50 and the SwingXtimes air-grasp from 13 to 43. ([full text](https://arxiv.org/pdf/2611.14488v1))
- `Digest: November 11` relevance and boundary cell (verbatim): The probe is a causal test of memory indexing, so it can change a deployment decision about a robot memory rather than only describe its contents, but the index is validated only in simulation with simulator-derived signals. Real null events, real sensors and real policy failures remain unmeasured. ([full text](https://arxiv.org/pdf/2611.14488v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Two 5-second null events that change nothing reduce counting success, and hiding the same frames restores it. — PickXtimes 47 to 16 of 50; SwingXtimes 44 to 10 of 50. (p. 4): "Two 5-second pauses reduce success from 47 to 16 of
50 on PickXtimes and from 44 to 10 on SwingXtimes."
- Elapsed time alone predicts progress in demonstrations, as strongly on real three-cycle teleoperation as on the scripted benchmark. — Predictor accuracy 89% on PickXtimes and 80% on SwingXtimes, roughly twice the majority baseline. (p. 5): "This predictor is right 89% of the time on PickXtimes
and 80% on SwingXtimes, roughly twice as often as
always guessing the most common count."
- Removing the time encoding does not remove the failure, because the null frames still occupy slots of a time-sampled memory. — A from-scratch policy with no time stamps falls to 21 and 14 of 50 under pauses. (p. 2): "Surprisingly, a policy trained from scratch without it still fails under pauses (21 and 14 of
50), because the frames of a null event still occupy slots of a memory sampled by time (Sec. 5.3)."
- Pause augmentation does not fix the failure and costs counting when no null event occurs. — No-event success 24 and 19 of 50, below the pre-registered floors of 35 and 42 for the two tasks. (p. 28): "The no-event clause fails on both tasks: 24 and 19, against 35
and 42, and also against the retrain."
- A test-time event index on the same from-scratch checkpoint raises the air-grasp cell substantially without retraining. — SwingXtimes air-grasp 13 to 43 of 50 (C LOCK, 50 paired episodes). (p. 8): "air-grasps it lifts SwingXtimes from 13 to 43 of 50."

- Boundary (search pipeline): Does not establish a deployable real-robot null-event detector: the index reads simulator segmentation and contact signals, and randomised micro-stops and one-way excursions are not recovered. All causal evidence is simulation-only, and no real policy is shown to fail under unannounced null events.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.14488v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.14488
- Versioned PDF: https://arxiv.org/pdf/2611.14488v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-32.xml` (SHA-256 `94543dba32b6eb9e1d2582940bb8ea3d80521bd654aecf805e29228c631e4e9d`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.14488 (captured bytes SHA-256 `e819750a3d2d698552a4fb5d03456245cddaf45ae251bb8b906657a6e389e712`)
- Frozen digest artifact: `attachments/arxiv-digest-20261111/digest.md` SHA-256 `503e712aee4840c8b7eb225b581fd4008b72a854aa66e8a4d2f94f8dc1759d3d`
- Digest ledger line: 219

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

