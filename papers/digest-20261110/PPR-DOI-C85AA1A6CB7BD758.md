---
type: paper
provenance: external-literature
paper_id: PPR-DOI-C85AA1A6CB7BD758
title: "Counting Events, Not Seeing Them: Diagnosing and Repairing the Readout Failure in Video LLMs"
authors: ["Dongwu Qian"]
year: 2026
doi: "10.48550/arxiv.2611.09949"
doi_type: arxiv-repository-doi
arxiv: "2611.09949v2"
arxiv_version: v2
url: "https://doi.org/10.48550/arxiv.2611.09949"
latest_url: "https://arxiv.org/abs/2611.09949"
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
categories: ["cs.CV", "cs.CL", "cs.LG"]
primary_category: "cs.CV"
digest_date: 2026-11-10
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: true
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580"
datacite_json_sha256: "afdeb83783cea0072e6e41b80a8ea1db28d60d4daf2dd8dba95a1cca4de1cf5e"
arxiv_abs_html_sha256: "cb11c995b306d57e13f16294eef5bf8e5ee394ac1b8685077a92b1c28bcaa641"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Counting Events, Not Seeing Them: Diagnosing and Repairing the Readout Failure in Video LLMs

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

- `Digest: November 10`; ledger line 372; section: Representation-space visualization and mechanistic interpretation; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: true
- `Digest: November 10` paper/priority cell (verbatim): **Counting Events, Not Seeing Them: Diagnosing and Repairing the Readout Failure in Video LLMs** · P2 †
- `Digest: November 10` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: November 10` finding cell (verbatim): Linear probes decode per-window presence at 93% while global count decoding collapses to a duration confound, and two readout-directed repairs raise same-object counting from 46.7% to 65.0% against an oracle of 66.7% on a chance-33% benchmark across 7B-30B systems. ([abstract](https://arxiv.org/abs/2611.09949))
- `Digest: November 10` relevance and boundary cell (verbatim): Relevant to the encoded-but-not-read pattern: a decodable internal signal coexists with a failed behavioral readout, and the repair is a change of readout rather than of capacity. Abstract-only: the synthetic testbeds, the detector timelines and the audit of the measurement apparatus are not described, so the residual-gap diagnosis, detector evidence rather than reader capacity, rests on this abstract alone. ([abstract](https://arxiv.org/abs/2611.09949))

Also listed in the November 11 digest (same identity; the note lives in the November 10 collection):

- `Digest: November 11`; ledger line 288; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 11` paper/priority cell (verbatim): **Counting Events, Not Seeing Them: Diagnosing and Repairing the Readout Failure in Video LLMs** · P1
- `Digest: November 11` status/evidence cell (verbatim): Revision; v2; targeted full text; Wed listing; prior digest; prior search
- `Digest: November 11` finding cell (verbatim): Per-window object presence is linearly decodable from the video-LLM connector tokens at 93.3% (74% majority) while pooled-token count decoding reaches 72.3% against a 67% duration-only baseline and a 50% permutation control on the n = 60, chance-33.3% v4 set. Two readout-directed repairs lift same-object counting from a 51.7% clean-data baseline to 65.0% deployed (66.7% oracle), but on the blind-audited REALCOUNT set (n = 18) the best unsigned system reaches 55.6% and the deployed 2-epoch head 61.1% in all three seeds, no better than a shuffled-symbol control. ([full text](https://arxiv.org/pdf/2611.09949v2))
- `Digest: November 11` relevance and boundary cell (verbatim): For 9D it supplies a reusable confound battery for probe claims (duration baseline, permutation null, withheld and shuffled symbol controls) and a data-integrity audit that changes reported numbers, but it does not show the repair is deployable on real video or that probe accuracy predicts counting across models. ([full text](https://arxiv.org/pdf/2611.09949v2))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09949
- Versioned PDF: https://arxiv.org/pdf/2611.09949v2
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-18.xml` (SHA-256 `d589c1d45b97c53d2903edf439c66be97166624e407fa700ede21955802d9580`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09949 (captured bytes SHA-256 `afdeb83783cea0072e6e41b80a8ea1db28d60d4daf2dd8dba95a1cca4de1cf5e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 372 (and 288 in the November 11 digest)

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

