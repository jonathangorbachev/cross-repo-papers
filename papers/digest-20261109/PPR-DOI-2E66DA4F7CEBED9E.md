---
type: paper
provenance: external-literature
paper_id: PPR-DOI-2E66DA4F7CEBED9E
title: "Calibrated concept profiles: making the reading of a model's neurons a measurement"
authors: ["Piotr Wilam"]
year: 2026
doi: "10.48550/arxiv.2611.09196"
doi_type: arxiv-repository-doi
arxiv: "2611.09196v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2611.09196"
latest_url: "https://arxiv.org/abs/2611.09196"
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
categories: ["cs.CL", "cs.LG"]
primary_category: "cs.CL"
digest_date: 2026-11-09
digest_section: "Representation-space visualization and mechanistic interpretation"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Mon listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: targeted-full-text-by-search-pipeline
digest_sha256: "d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c"
arxiv_api_bytes_sha256: "12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341"
datacite_json_sha256: "0660ba35b3d058d5dbbe5c39ffe869a6dd0dd8c5e9eeaa120e75de6535cafcdb"
arxiv_abs_html_sha256: "c0ca6e428de89a9cd2725fc694f275068c6dec3bbfdf75ae6640bb7fcde32c0b"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261109
digest_source: "[[syntheses/digest-20261109/SYN-ALL-TOPICS-ARXIV-DIGEST-20261109|November 9 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261109, metadata-only]
---

# Calibrated concept profiles: making the reading of a model's neurons a measurement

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

- `Digest: November 9`; ledger line 343; section: Representation-space visualization and mechanistic interpretation; priority: P1; review depth: targeted full text by the search pipeline; last upload predates window: false
- `Digest: November 9` paper/priority cell (verbatim): **Calibrated concept profiles: making the reading of a model's neurons a measurement** · P1
- `Digest: November 9` status/evidence cell (verbatim): New; v1; targeted full text; Mon listing
- `Digest: November 9` finding cell (verbatim): On OpenCoder-1.5B the nulls sit 10.7x (scrambled) and 12.8x (split-half) below the real profile at the 95th percentile, and zeroing the 5% carrier set raises loss at the construct's positions by a median 0.40 nats at 2,034B tokens [0.10, 0.70] versus 200 size-matched random sets, above the random mean for 14 of 16 constructs (p = 0.002). A linear probe on trained checkpoints saturates at 0.998-0.999 median accuracy while the profile still resolves changes at the 1,000-step spacing. ([full text](https://arxiv.org/pdf/2611.09196v1))
- `Digest: November 9` relevance and boundary cell (verbatim): This is a measurement instrument validated on one 1.5B code model in one language, and its causal check is removal at the construct's own positions, not a test that the reading improves a training or data decision. For 9D it is a template for licensing internal measurements, not evidence that carrier sets transfer. ([full text](https://arxiv.org/pdf/2611.09196v1))

The digest's cells are frozen first-party triage, reproduced for provenance. They are not
independently extracted paper findings, and the digest states that no experiment was reproduced.

## Pipeline key results (quote-verified against the version-pinned PDF text; NOT reviewed by this import)

- Both nulls that gate the instrument pass for every construct on which they run. — Real profile median 10.7x the scrambled-label null's 95th percentile (minimum 7.2x) and 12.8x the split-half null's 95th percentile (minimum 6.0x), with 0 of 31 constructs at or below in either check (Table 4, final checkpoint). (p. 8): "real profile a median 10.7× the null’s 95th percentile (minimum 7.2×)"
- Removing a construct's carrier set costs more loss than removing a size-matched random set. — Median loss rise 0.06 nats at 4.19B tokens [0.02, 0.14], 0.25 at 83.9B [0.03, 0.66] and 0.40 at 2,034B [0.10, 0.70], over 200 random sets and 16 position-marked constructs; above the random mean for 12, 14 and 14 of 16 constructs (sign test p = 0.038, 0.002, 0.002). (p. 9): "zeroing the carrier set raises the loss there by more than zeroing a
random set of the same size does: by a median 0.06 nats at 4.19 B tokens [0.02, 0.14], 0.25 at 83.9 B [0.03,
0.66] and 0.40 at 2,034 B [0.10, 0.70]"
- A linear probe saturates on trained checkpoints where the profile still moves. — Probe median accuracy 0.998 at the first checkpoint, 0.999 at 84B and at the end, 145-148 of 164 constructs at 0.99 or above (minimum 0.902); the untrained reference gives 0.653 on the residual stream and 0.802 on hidden units, and no trained-checkpoint accuracy ordering of 169 constructs, 24 layers or 61 checkpoints is possible. (p. 10): "it separates them almost completely: median 0.998 at the first checkpoint, 0.999 at 84 B and at the end"
- The measured resolution is finer than the checkpoint spacing. — Median step between neighbouring references 8.56 twin units between the first two checkpoints (1,000 steps apart), 3.56 at the end of the dense block, 4.06 across the late tail and 2.91 on the annealing branch; the minimum is above one twin unit everywhere except None, at 0.862 and 0.918. (p. 9): "On P1 the median step between
neighbouring references is 8.56 twin units between the first two checkpoints (1,000 steps apart) and 3.56 at
the end of the dense block"
- for's carriers follow neither the token alone nor the role alone. — Loop-for and comprehension-for carrier sets overlap 0.250-0.266 at the last checkpoint, against chance 0.050 and a whole-construct twin ceiling of 0.872; indented and module-level for overlap 0.494 against twin ceilings of 0.837 and 0.850. (p. 10): "for as loop and for as comprehension, separate A sets with their own
cores, have carrier sets overlapping by 0.250–0.266 at the last checkpoint"
- Two independent draws of the battery give nearly the same profile. — Median cosine 0.986 between the twins' profiles over 188 constructs (check 1, final checkpoint). (p. 8): "median cosine 0.986 between the twins’ profiles"

- Boundary (search pipeline): Establishes that a neuron-level reading can be made repeatable, calibrated and causally relevant at the construct's own positions; it does not establish that carrier identity predicts future learning, transfer, or closed-loop benefit. One model, one language and no second-model replication, so nothing here is evidence about transformer neurons in general or about what a neuron does off the battery's distribution.

These quotes were mechanically matched verbatim to `pdftotext` output of `https://arxiv.org/pdf/2611.09196v1` by the search pipeline; no claim here is vault-audited.

## Contribution

Not independently extracted. Official metadata only (title, ordered listed authors, year, version,
identifiers, categories above); no author abstract is reproduced here and no paper-reported result is restated as verified.

## System and setting

Not independently extracted beyond official metadata.

## Empirical findings

No external claim note was created. Numerical, causal and comparative statements stay ineligible for
load-bearing synthesis until checked against immutable full text.

## Exact source locations

- Current record page: https://arxiv.org/abs/2611.09196
- Versioned PDF: https://arxiv.org/pdf/2611.09196v1
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-15.xml` (SHA-256 `12f9ebed18df03a2c02c35a9192824414e7d78f5766de085e0744a4054ed4341`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2611.09196 (captured bytes SHA-256 `0660ba35b3d058d5dbbe5c39ffe869a6dd0dd8c5e9eeaa120e75de6535cafcdb`)
- Frozen digest artifact: `attachments/arxiv-digest-20261109/digest.md` SHA-256 `d4a16ed0eda99efb2ddf9774e6bbe7082221639d8d312207fe153c2157c5fa0c`
- Digest ledger line: 343

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [x] Full-text key-result quotes reproduced verbatim from the pipeline annotations (not vault-audited)
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

