---
type: paper
provenance: external-literature
paper_id: PPR-DOI-582DC5CF71CDB363
title: "When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools"
authors: ["Yuze Gao", "Yu Yuan"]
year: 2026
doi: "10.48550/arxiv.2612.04866"
doi_type: arxiv-repository-doi
arxiv: "2612.04866v1"
arxiv_version: v1
url: "https://doi.org/10.48550/arxiv.2612.04866"
latest_url: "https://arxiv.org/abs/2612.04866"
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
digest_date: 2026-12-04
digest_section: "Mechanistic interpretability"
digest_listing_type: New
digest_version_cell: v1
digest_priority: P1
digest_dagger: false
digest_listing: Fri listing
digest_prior_coverage_flag: false
digest_role: annotated-ledger
review_depth: abstract-level-by-search-pipeline
digest_sha256: "7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784"
arxiv_api_bytes_sha256: "d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1"
datacite_json_sha256: "9cca412c7f36d502090f60739a36b5ee9dfdfd481b4354dad3bfe9c7631cc3ff"
arxiv_abs_html_sha256: "feb1c7ad7abcd8ce2ae33406ce264d243ab7fa51f53be9cd1f6fc34fdc6374b4"
metadata_verified_on: 2026-12-09
created_from_corpus: corpus-92b04db81c08890e2d3e26df
nomination_status: first-party-search-pipeline-digest-20261204
digest_source: "[[syntheses/digest-20261204/SYN-ALL-TOPICS-ARXIV-DIGEST-20261204|December 4 digest import synthesis]]"
tags: [paper, external-literature, all-topics-arxiv-digest, digest-20261204, metadata-only]
---

# When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools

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

- `Digest: December 4`; ledger line 211; section: Mechanistic interpretability; priority: P1; review depth: abstract level by the search pipeline; last upload predates window: false
- `Digest: December 4` paper/priority cell (verbatim): **When Small Tool-Using Agents Flag a Corrupted Result Yet Act On It:A Knowledge--Action Gap on Tabular and SQL Tools** · P1
- `Digest: December 4` status/evidence cell (verbatim): New; v1; abstract; Fri listing
- `Digest: December 4` finding cell (verbatim): Using a paired corrupted-tool-result harness (fabricated_success, wrong_cell, plausible_stale) across four models <=8B and three task families (pool n = 6073), finds that agents verbally flag corrupted tool outputs yet still act on them, rejecting a pre-registered 0.10 margin in eleven of 12 Holm-corrected model x dataset cells. The knowledge-action gap is largest on databench table-QA, present on text-to-SQL after judge correction, absent on gsm8k arithmetic, separable from sycophancy and miscalibration, and the ignored corruption signal stays linearly decodable from the residual stream under item-grouped cross-validation (gap-subset AUROC 0.939-0.957, +0.096 over a difficulty-matched control). ([abstract](https://arxiv.org/abs/2612.04866))
- `Digest: December 4` relevance and boundary cell (verbatim): Compelling bridge between mechanistic interpretability and agent safety, showing models internally encode and verbalize tool corruption without suppressing downstream reliance. Abstract-only: omits the four <=8B model identities, per-cell conditioned-acceptance rates, and which single cell failed to reject. ([abstract](https://arxiv.org/abs/2612.04866))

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

- Current record page: https://arxiv.org/abs/2612.04866
- Versioned PDF: https://arxiv.org/pdf/2612.04866v1
- Official export API batch bytes: `.cache/arxiv-digest-20261130-20261209/20261204/arxiv/batch-01.xml` (SHA-256 `d79984e879ecb638c9d99b0e61d82234601faa06dcc32737f0534e6b7b6265b1`)
- DataCite repository DOI record: https://api.datacite.org/dois/10.48550/arxiv.2612.04866 (captured bytes SHA-256 `9cca412c7f36d502090f60739a36b5ee9dfdfd481b4354dad3bfe9c7631cc3ff`)
- Live abstract page capture: `.cache/arxiv-digest-20261130-20261209/20261204/abs/2612.04866.html` (SHA-256 `feb1c7ad7abcd8ce2ae33406ce264d243ab7fa51f53be9cd1f6fc34fdc6374b4`)
- Frozen digest artifact: `attachments/arxiv-digest-20261204/digest.md` SHA-256 `7eabfb69b61d8bc4c7a2817361a9d197f0fc53ccabcb6f8b134121540bdbb784`
- Digest ledger line: 211

## Extraction audit

- [x] Identity re-derived from retrieved official API bytes and DataCite bytes
- [x] Current version and withdrawal status recorded
- [x] Ordered listed authors and year compared against DataCite
- [x] Metadata captures hashed
- [ ] Full-text quotations checked
- [ ] Tables/figures checked
- [ ] Conditions and comparators captured
- [ ] Research-group/dataset/model lineage resolved
