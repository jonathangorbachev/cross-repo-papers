---
type: paper
provenance: external-literature
paper_id: PPR-DOI-CA6A8521D4BB523C
title: "MetaOPD: Meta-Learned Token Weighting for On-Policy Distillation"
authors: ["Zipeng Wang", "Xinpeng Dong", "Yuefan Wang", "Pingchen Lu", "Xian Wei", "Kun Kuang", "Fei Wu", "Zhongxiang Dai", "Min Zhang"]
year: 2026
doi: "10.48550/arxiv.2610.11989"
doi_type: arxiv-repository-doi
arxiv: "2610.11989v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2610.11989"
latest_url: "https://arxiv.org/abs/2610.11989"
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
digest_date: October 7–8
digest_section: "Robot datapoint value and model-relative learnability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P2
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147"
arxiv_api_bytes_sha256: "c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551"
datacite_json_sha256: "c5bba8d58f909427c096ec863d0c5fe3f47eaa3bb06b5870538e293dca5f977e"
arxiv_abs_html_sha256: "91070b40a2357642c41e564b858e5530620d897746d1b2a158eef4089feac64d"
metadata_verified_on: 2026-10-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261008
digest_source: "[[syntheses/digest-20261008/SYN-ALL-TOPICS-ARXIV-DIGEST-20261007-20261008|October 7–8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261008, metadata-only]
---

# MetaOPD: Meta-Learned Token Weighting for On-Policy Distillation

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

- `Digest: October 7–8`; ledger line 425; section: Robot datapoint value and model-relative learnability; priority: P2; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: October 7–8` paper/priority cell (verbatim): **MetaOPD: Meta-Learned Token Weighting for On-Policy Distillation** · P2
- `Digest: October 7–8` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: October 7–8` finding cell (verbatim): MetaOPD is a bilevel optimization framework that jointly learns the student model and a lightweight token-weighting network, with the inner objective updating the student through weighted OPD and the outer objective optimizing the weighting network using validation loss on reference solutions after a virtual student update. On six mathematical reasoning and three out-of-domain datasets covering two student scales and seven baselines, it reports Avg@8/Pass@8 gains over OPD of 1.99/5.97 percentage points for the 0.6B student and 2.25/6.41 points for the 1.7B student. ([abstract](https://arxiv.org/abs/2610.11989))
- `Digest: October 7–8` relevance and boundary cell (verbatim): Relevant to per-example learning value and to weighting tied to post-update performance, adjacent to 9D's datapoint-value and curriculum-operator interests. Abstract-only: it is a distillation weighting method and no evidence links it to dataset curation or to a matched-compute selection comparison. ([abstract](https://arxiv.org/abs/2610.11989))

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

- Current record page: https://arxiv.org/abs/2610.11989
- Versioned PDF: https://arxiv.org/pdf/2610.11989v1
- Official export API batch bytes: `.cache/arxiv-digest-20261007-20261008/arxiv/batch-20.xml` (SHA-256 `c8650b1f1c8a81d77b5e41dfd0d9127853771533437ddbd37cc74232710ed551`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2610.11989 (captured bytes SHA-256 `c5bba8d58f909427c096ec863d0c5fe3f47eaa3bb06b5870538e293dca5f977e`)
- Frozen digest artifact: `attachments/arxiv-digest-20261008/digest.md` SHA-256 `0959c71ca522c16094bdb57c1f4875232c9115ef937299268a1f9d153b119147`
- Digest ledger line: 425

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

