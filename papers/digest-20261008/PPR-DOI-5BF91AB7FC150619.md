---
type: paper
provenance: external-literature
paper_id: PPR-DOI-5BF91AB7FC150619
title: "Input-Blind Controls Produce Substantial Oracle Headroom for Layer Programs in Multiple-Choice Evaluation"
authors: ["Yibei Guo", "Rui Liu"]
year: 2026
doi: "10.48550/arxiv.2610.10368"
doi_type: arxiv-repository-doi
arxiv: "2610.10368v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10368"
latest_url: "https://arxiv.org/abs/2610.10368"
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
categories: ["cs.LG", "cs.CL", "cs.SE"]
primary_category: "cs.LG"
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P3
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "b8737174f65af6a0c8e06bf627c000fb87ba6c1295db2341364cf6eaff90254e"
arxiv_abs_html_sha256: "89b9e8669d6cbe32a8710ec161bf1293d757a7bb52557c337304101f204a7256"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Input-Blind Controls Produce Substantial Oracle Headroom for Layer Programs in Multiple-Choice Evaluation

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

- `Digest: October 7–8`; ledger line 435; section: Robot datapoint value and model-relative learnability; priority: P3; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Input-Blind Controls Produce Substantial Oracle Headroom for Layer Programs in Multiple-Choice Evaluation** · P3
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): Using 32 layer-skipping and repetition programs on two models and 4,413 multiple-choice items, input-blind perturbations at the same sites give 10.2-11.8 and 15.6-19.4 percentage points of headroom on Qwen3-4B-Base and Llama-3.1-8B, exceeding the real programs' 9.0 and 10.1 in all three random-direction draws per model. Rotating options sharply reduces both families' headroom while leaving positive real-minus-control differences of 1.4-2.3 and 3.7-4.5 points, and a supplementary generated-answer test finds search-selected programs keep a 26.0-point advantage over programs selected for other problems after rewording, without a placebo comparison. ([abstract](https://arxiv.org/abs/2610.10368))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: the result that substantial headroom can persist across prompts without establishing a benefit specific to the selected layer computation is a reusable control-design caution for 9D claims that selection yields real gains. Abstract-only: it studies layer-program selection on multiple-choice items, so it cannot establish data-selection benefit for a learner. ([abstract](https://arxiv.org/abs/2610.10368))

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

- Current record page: https://arxiv.org/abs/2610.10368
- Versioned PDF: https://arxiv.org/pdf/2610.10368v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10368 (captured bytes SHA-256 `b8737174f65af6a0c8e06bf627c000fb87ba6c1295db2341364cf6eaff90254e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 435

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

