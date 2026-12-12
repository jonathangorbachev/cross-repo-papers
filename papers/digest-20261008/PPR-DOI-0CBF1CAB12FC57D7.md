---
type: paper
provenance: external-literature
paper_id: PPR-DOI-0CBF1CAB12FC57D7
title: "Rephrase Before You Act: Characterizing and Mitigating Language Sensitivity in Vision-Language-Action Models"
authors: ["Mikey Watts", "Yuchen Cui"]
year: 2026
doi: "10.48550/arxiv.2610.10526"
doi_type: arxiv-repository-doi
arxiv: "2610.10526v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.10526"
latest_url: "https://arxiv.org/abs/2610.10526"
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
categories: ["cs.RO", "cs.CL", "cs.LG"]
primary_category: "cs.RO"
digest_date: October 7–8
digest_section: "Persistent memory, embodied intelligence, and benchmarks"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Thu listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c"
datacite_json_sha256: "963e2bcad7d308ac11e9631ab01fccfadb2aecb1f87861a6ba304044a0501b63"
arxiv_abs_html_sha256: "0dc96b29328fab66ecc23580dfc895d3c79af8a2b0eb6701d22af5bd20c66543"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# Rephrase Before You Act: Characterizing and Mitigating Language Sensitivity in Vision-Language-Action Models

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

- `Digest: October 7–8`; ledger line 357; section: Persistent memory, embodied intelligence, and benchmarks; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **Rephrase Before You Act: Characterizing and Mitigating Language Sensitivity in Vision-Language-Action Models** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Thu listing
- `Digest: October 7–8` finding cell (verbatim): The authors report that vision-language-action models are strikingly sensitive to instruction phrasing - pi0.5 turns on a LIBERO stove 100% of the time for "switch on the stove" and 2% for "switch on the hot plate" - and that a pi0 checkpoint finetuned with rephrase augmentation still shows swings of up to 61 points, with an oracle phrase search showing phrasing alone nearly closes the 21-point gap between in-distribution and out-of-distribution tasks. Distilling rules from scored phrasings and rewriting each instruction once at deployment improves the frozen pi0 by 16 to 27% relative on twelve held-out tasks and lifts in-finetune success from 93.6% to 97.8% on pi0.5 and LIBERO. ([abstract](https://arxiv.org/abs/2610.10526))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Abstract-only: this is a direct VLA-robustness comparator for the 9D robot programs and shows a retraining-free deployment intervention raising held-out task success. Abstract-only: it reports no per-datapoint effect or size-matched data comparison, so it cannot establish whether the phrasing sensitivity is a training-data property the 9D curation program could target. ([abstract](https://arxiv.org/abs/2610.10526))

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

- Current record page: https://arxiv.org/abs/2610.10526
- Versioned PDF: https://arxiv.org/pdf/2610.10526v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-16.xml` (SHA-256 `ebd6deb2f408cffc1d35a667e4e6acbc8285436118f83f91967146905693234c`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.10526 (captured bytes SHA-256 `963e2bcad7d308ac11e9631ab01fccfadb2aecb1f87861a6ba304044a0501b63`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 357

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

