---
type: paper
provenance: external-literature
paper_id: PPR-DOI-E3FABD7CD23363D0
title: "Training Agents to Fail Predictably: Fine-Tuning for Forecastable Tail Risk"
authors: ["Will Schwarzer", "Scott Niekum"]
year: 2026
doi: "10.48550/arxiv.2605.15134"
doi_type: arxiv-repository-doi
arxiv: "2605.15134v4"
arxiv_version: v4
url: "https://doi.org/10.48550/arxiv.2605.15134"
latest_url: "https://arxiv.org/abs/2605.15134"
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
categories: ["cs.LG"]
primary_category: "cs.LG"
digest_date: 2026-11-10
digest_section: "Safety, alignment, and other standing foundations"
digest_listing_type: Revision
digest_version_cell: v4
digest_priority: P1
digest_dagger: false
digest_listing: Tue listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9"
arxiv_api_bytes_sha256: "262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3"
datacite_json_sha256: "80676d24c48149e185b0bbf0923ab99ee38794130f56e398e6b3ca7d94de12b4"
arxiv_abs_html_sha256: "8a9c6eaafc052793cfde27d0ce6ce48b34cceaf3a227914fc8c5400e797f3c60"
metadata_verified_on: 2026-11-11
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261110
digest_source: "[[syntheses/digest-20261110/SYN-ALL-TOPICS-ARXIV-DIGEST-20261110|November 10 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261110, metadata-only]
---

# Training Agents to Fail Predictably: Fine-Tuning for Forecastable Tail Risk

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

- `Digest: November 10`; ledger line 432; section: Safety, alignment, and other standing foundations; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: November 10` paper/priority cell (verbatim): **Training Agents to Fail Predictably: Fine-Tuning for Forecastable Tail Risk** · P1
- `Digest: November 10` status/evidence cell (verbatim): Revision; v4; abstract; Tue listing; prior search
- `Digest: November 10` finding cell (verbatim): The authors show that the error of the tail-risk forecast proposed by Jones and colleagues splits into a noise term whose distribution is the same for every model up to scale and model-dependent tail-shape terms that can make the forecast under-predict, and that it did under-predict on real user prompts marked as toxic for all eleven language models tested. Fine-tuning the model itself with the forecast error as the training loss reduced held-out squared forecast error by factors of 14 to 60 in a jailbreaking model organism and in an RL gridworld with rare traps, and improved the forecast in language models of up to 8B parameters. ([abstract](https://arxiv.org/abs/2605.15134))
- `Digest: November 10` relevance and boundary cell (verbatim): Bears directly on whether an evaluation set can see the failures a deployment will meet, and on the lab's question of whether a measurement changes a decision rather than only describing the model, since the fix here changes the model so that the forecast becomes accurate. Abstract-only: the abstract reports the error-reduction factors but not the calibration of the resulting forecast, the cost to the model's primary behaviour beyond a stated preservation claim, or whether the improved forecast tracked the actual worst deployment inputs. ([abstract](https://arxiv.org/abs/2605.15134))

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

- Current record page: https://arxiv.org/abs/2605.15134
- Versioned PDF: https://arxiv.org/pdf/2605.15134v4
- Official export API batch bytes: `.cache/arxiv-digest-20261109-20261111/arxiv/batch-04.xml` (SHA-256 `262da4dbe4243774c3b803a276bd66b8c02410b7c23a8146cc5a01f9d16c59a3`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2605.15134 (captured bytes SHA-256 `80676d24c48149e185b0bbf0923ab99ee38794130f56e398e6b3ca7d94de12b4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261110/digest.md` SHA-256 `8097b8468a76c617fe06e74cb6aa244dce3568d722fdb0806a352ba646ac9fc9`
- Digest ledger line: 432

## Extraction audit

- [x] Identity re-derived from retrieved official API and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved

