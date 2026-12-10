---
type: paper
provenance: external-literature
paper_id: PPR-DOI-3CC5DF487C7A8A35
title: "An Outdated Tokenizer Setting Overstates RMU Unlearning on Tiny Aya"
authors: ["Saharsh Tibrewala"]
year: 2026
doi: "10.48550/arxiv.2612.10024"
doi_type: arxiv-repository-doi
arxiv: "2612.10024v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.10024"
latest_url: "https://arxiv.org/abs/2612.10024"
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
categories: ["cs.CL", "cs.LG", "cs.SE"]
primary_category: "cs.CL"
digest_date: 2026-12-08
digest_section: "AI safety and alignment"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4"
arxiv_api_bytes_sha256: "0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1"
datacite_json_sha256: "c7334b8bb8e8c0b3354ff4b43889d4452aed982ec6c55098fbdce07fdf0f634d"
arxiv_abs_html_sha256: "cee102c14e407698d36a41ef9871b925024809dbdd78703c1c623db1e7e81a15"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261208
digest_source: "[[syntheses/digest-20261208/SYN-ALL-TOPICS-ARXIV-DIGEST-20261208|December 8 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261208, metadata-only]
---

# An Outdated Tokenizer Setting Overstates RMU Unlearning on Tiny Aya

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

- `Digest: December 8`; ledger line 309; section: AI safety and alignment; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 8` paper/priority cell (verbatim): **An Outdated Tokenizer Setting Overstates RMU Unlearning on Tiny Aya** · P1
- `Digest: December 8` status/evidence cell (verbatim): New; v1; abstract; Tue listing
- `Digest: December 8` finding cell (verbatim): Across 686 runs unlearning hazardous biology from Cohere's five Tiny Aya models with RMU, an outdated public tokenizer setting masks fragility at SafeTune's default layers 5-7, where WMDP-bio jumps from 39.4% to 50.8% under the official tokenizer (all 16 effective runs relapse, though every relapsing run had lost over 3 MMLU points while 0 of 48 runs under 3 points relapsed). At layers 3-5, 0 of 16 runs relapse (35.6% to 36.8%, p=0.055 vs. default on fresh seeds) and 107 of 109 effective runs keep forgetting in 4-bit compression, but at a cost of 6.3 benign biology points and a 25-step fine-tune restoring at least 5 points in 5 of 10 runs (12 of 29 preregistered hypotheses held, 2 in part, 14 failed, 1 untestable). ([abstract](https://arxiv.org/abs/2612.10024))
- `Digest: December 8` relevance and boundary cell (verbatim): Standout safety and unlearning audit exposing how tokenizer and prompt-formatting artifacts can overstate unlearning durability while illustrating rigorous preregistered hypothesis testing. Abstract-only: does not detail the specific outdated tokenizer parameter, the exact 4-bit formats, or the breakdown of the 29 preregistered hypotheses. ([abstract](https://arxiv.org/abs/2612.10024))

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

- Current record page: https://arxiv.org/abs/2612.10024
- Versioned PDF: https://arxiv.org/pdf/2612.10024v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261208/arxiv/batch-06.xml` (SHA-256 `0c2e0c98f3ce29a875588e4dcbe74bb0b327e882130036e0f44fda9146d072a1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.10024 (captured bytes SHA-256 `c7334b8bb8e8c0b3354ff4b43889d4452aed982ec6c55098fbdce07fdf0f634d`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261208/abs/2612.10024.html` (SHA-256 `cee102c14e407698d36a41ef9871b925024809dbdd78703c1c623db1e7e81a15`)
- Frozen digest artifact: `attachments/arxiv-digest-20261208/digest.md` SHA-256 `e8db6d85d9571a2a8b6513507af2f8cbacb1384b596bf023519ea0b2ea0a13f4`
- Digest ledger line: 309

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
